#!/usr/bin/env python3
"""RFC subject tagger: a model reads an RFC with the taxonomy and says which tags it should carry and why.

rfc-tags.json is the record of every assignment and changes only by reviewed commits. This program
adds to it when RFCs are published: refresh rfcs.json (make_corpus_from_index.py), run tagger.py,
which tags only the RFCs rfc-tags.json has no result for, and commit both files in a PR. Existing
tags are changed by recorded reviews (review.py), not by tagging again.

Usage:  python3 tagger.py                 tag every RFC in rfcs.json that rfc-tags.json has no result for
        python3 tagger.py --no-model      call no model: rebuild the derived fields of rfc-tags.json
        python3 tagger.py --check         as --no-model but write nothing; exit 1 if rfc-tags.json is not current,
                                          a candidate gap has no recorded verdict, or a review change it records
                                          is not what applying that review in reviews/ gives (review.audit)
        python3 tagger.py --judge-gaps    tag nothing: judge the candidate gaps (naming an existing tag) that have no verdict (recovery)
        python3 tagger.py --judge-gaps --rejudge keep   also judge again those whose verdict is keep (after an instructions change)
        python3 tagger.py --no-model --recheck   also look for every stored quote in the corpus text again
Recovery only, when something has gone badly wrong (a new result replaces the old one, changes
from recorded reviews included):
        python3 tagger.py --retag RFC9000 RFC9001     tag these again
        python3 tagger.py --all           tag the whole corpus again

Reads   taxonomy.yaml, assignments.yaml, tagging_instructions.md, rfcs.json, rfc-tags.json (if present)
        and the text of each RFC to be tagged from a local copy of the RFC corpus (--corpus).
Writes  rfc-tags.json: for every RFC its tags, the reasoning for each, the tags considered and
        rejected, subjects the taxonomy lacks, full paths and technology/topic coordinates.
        gap-tidy/<date>.json: after a model run, the tidy step's verdict on each new gap that names an
        existing tag (instructions in gap_tidy_instructions.md): a "Name (ACRONYM)" gap naming a tag
        the RFC carries (build() drops those judged duplicates), and a gap naming a tag the RFC does
        not carry (build() moves those judged the same subject to the RFC's review notes).

The model is reached through the `claude` command-line program (Claude Code), which each user
installs and signs in to themselves, or runs with ANTHROPIC_API_KEY set. Nothing else is needed.

Each entry keeps the model's result, which is not asked for again unless --retag or --all says so.
Everything else in an entry (hand assignments, paths, the two axes, review notes) is derived from
that result, taxonomy.yaml, assignments.yaml and rfcs.json. --no-model brings the file up to date
after a change to any of those without calling the model; --check, which CI runs, confirms that
the committed file is up to date and that its review changes are those reviews/ records.
"""
import argparse, collections, concurrent.futures, datetime, hashlib, json, os, pathlib, re, subprocess, sys, threading, time
import engine

MODEL = 'claude-sonnet-5-5'     # the model the instructions were validated with
EFFORT = 'medium'
MAX_CHARS = 300_000             # longer texts are cut here and the entry says so
CACHE = pathlib.Path('.tagger-cache')   # results not yet merged into rfc-tags.json; lets an interrupted run resume
HUMOR = 'humor'                 # R16: a humorous RFC carries this tag and nothing else
MODEL_FIELDS = ('role', 'why', 'quote', 'section')
REVIEW_FIELD = 'review'         # on a tag a recorded review added: that review's id (see review.py)
UNTAGGED = 'not tagged by the model: awaiting a tagger run, or no text in the corpus'

SCHEMA = {'type': 'object', 'additionalProperties': False, 'required': ['summary', 'tags', 'rejected', 'gaps'], 'properties': {
    'summary': {'type': 'string'},
    'tags': {'type': 'array', 'items': {'type': 'object', 'additionalProperties': False,
             'required': ['id', 'role', 'quote', 'section', 'why'],
             'properties': {'id': {'type': 'string'}, 'role': {'type': 'string', 'enum': ['primary', 'secondary']},
                            'quote': {'type': 'string'}, 'section': {'type': 'string'}, 'why': {'type': 'string'}}}},
    'rejected': {'type': 'array', 'items': {'type': 'object', 'additionalProperties': False, 'required': ['id', 'why'],
                 'properties': {'id': {'type': 'string'}, 'why': {'type': 'string'}}}},
    'gaps': {'type': 'array', 'items': {'type': 'object', 'additionalProperties': False, 'required': ['name', 'why'],
             'properties': {'name': {'type': 'string'}, 'why': {'type': 'string'}}}}}}

# ---- what the model is given ------------------------------------------------
def system_prompt(tax, instructions='tagging_instructions.md'):
    """The instructions followed by the taxonomy as an indented tree."""
    return open(instructions).read() + '\n\n# Taxonomy\n\n' + taxonomy_tree(tax)

def taxonomy_tree(tax):
    """The taxonomy as an indented tree: id, kind and description only. Uuids, slugs and statistics
    are left out."""
    kids = collections.defaultdict(list)
    for t in tax.tags: kids[t.get('parent')].append(t)
    lines = []
    def walk(parent, depth):
        for t in kids[parent]:
            lines.append(f"{'  ' * depth}- {t['id']} [{'topic' if t['kind'] == 'topic' else 'tech'}]: {t.get('desc', '')}")
            walk(t['id'], depth + 1)
    walk(None, 0)
    return '\n'.join(lines) + '\n'

def rfc_text(corpus, rid):
    """The RFC's plain text from the local corpus, lightly cleaned; (None, False) if there is none."""
    p = pathlib.Path(corpus) / f'rfc{rid[3:]}.txt'
    if not p.exists(): return None, False
    txt = re.sub(r'\n{4,}', '\n\n\n', p.read_text(errors='replace').replace('\f', ''))
    if len(txt) > MAX_CHARS: return txt[:MAX_CHARS] + '\n[... text truncated for length ...]', True
    return txt, False

def message(rfc, text):
    return (f"Document: {rfc['id']}\nTitle: {rfc.get('title')}\nPublished: {rfc.get('year')}\nStream: {rfc.get('stream')}\n"
            f"Working group: {rfc.get('wg')}\nStatus: {rfc.get('status')}\n\n===== FULL TEXT =====\n{text}")

# ---- calling the model --------------------------------------------------------
class ModelError(Exception): pass

def ask(prompt_file, msg, model, timeout=900, schema=SCHEMA, effort=EFFORT):
    """One RFC in one fresh context. Returns (structured output, model id, cost). review.py uses it
    with its own schema."""
    cmd = ['claude', '-p', '--model', model, '--effort', effort, '--tools', '', '--strict-mcp-config',
           '--setting-sources', '', '--no-session-persistence', '--system-prompt-file', str(prompt_file),
           '--output-format', 'json', '--json-schema', json.dumps(schema)]
    try:
        p = subprocess.run(cmd, input=msg, capture_output=True, text=True, timeout=timeout)
    except FileNotFoundError:
        raise SystemExit('tagger: the `claude` command was not found. Install Claude Code and sign in (see code.md).')
    except subprocess.TimeoutExpired:
        raise ModelError('timed out')
    try: d = json.loads(p.stdout)
    except ValueError: raise ModelError((p.stderr or p.stdout or 'no output').strip()[:300])
    out = d.get('structured_output')
    if d.get('is_error') or not isinstance(out, dict): raise ModelError(str(d.get('result'))[:300])
    return out, next(iter(d.get('modelUsage') or {}), model), d.get('total_cost_usd') or 0

def squash(s):
    """Letters and digits only, lower case: a quote is looked for without regard to line breaks,
    spacing, hyphenation or punctuation, which the model tidies when it copies a passage."""
    return re.sub(r'[^a-z0-9]+', '', s.lower())

CITATION = re.compile(r'\[[A-Za-z0-9.\-]{1,20}(?:,\s*[A-Za-z0-9.\-]{1,20})*\]')   # [1], [RFC4741], [I-D.foo], [MPLS-ARCH, MPLS-BGP]
BULLET = re.compile(r'(?m)^[ \t]*(?:o|\*|-|\d+\.|\([a-z0-9]\))[ \t]+')  # o, *, -, 1., (a) opening a line

def unmark(s):
    """Without citation markers and list bullets, which the model drops when it copies a passage."""
    return BULLET.sub(' ', CITATION.sub(' ', s))

def quotable(text):
    """The text as a quote is looked for in it: without the running header and footer of each
    page, which otherwise interrupt any passage that crosses a page break."""
    keep = [l for l in text.split('\n') if not re.search(r'\[Page \d+\]\s*$', l) and not PAGE_HEADER.match(l)]
    return squash(unmark('\n'.join(keep)))

# A running page header: "RFC 5087  TDMoIP  December 2007", or in older RFCs "RFC 896  ...  1/6/84"
PAGE_HEADER = re.compile(r'^RFC \d+ .{10,} (?:\w+ \d{4}|\d{1,2}/\d{1,2}/\d{2,4})\s*$')
QUOTE_NOTE = 'possible quote error'
OLD_QUOTE_NOTES = ('quote not found', QUOTE_NOTE)     # notes the quote check writes, under either name

QUOTE_MATCH = 0.90   # share of a quote's letters and digits that must line up with the text where it fits best

def near_match(part, body):
    """The share of `part` that lines up with `body` at the place it fits best: the longest run the
    two share, widened to the quote's length either side. Catches a word the model shortened or
    left out (`the Extensible Markup Language (XML)` copied as `XML`)."""
    import difflib
    m = difflib.SequenceMatcher(None, part, body, autojunk=False).find_longest_match(0, len(part), 0, len(body))
    if m.size < 12: return m.size / len(part)
    start = max(0, m.b - m.a - 10)
    window = body[start:start + len(part) + 30]
    return sum(b.size for b in difflib.SequenceMatcher(None, part, window, autojunk=False).get_matching_blocks()) / len(part)

def quote_found(quote, body):
    """True when every piece of the quote is in the text, exactly or as a near match (QUOTE_MATCH)."""
    parts = [squash(unmark(x)) for x in re.split(r'\.\.\.|…', quote or '') if squash(unmark(x))]   # an elided quote is checked piece by piece
    return bool(parts) and all(x in body or near_match(x, body) >= QUOTE_MATCH for x in parts)

def recheck(store, corpus):
    """Look again for every stored quote in the corpus text, replacing the quote notes. Calls no model."""
    n = 0
    for rid, rec in store.items():
        text, _ = rfc_text(corpus, rid)
        if text is None: continue
        body = quotable(text)
        notes = [x for x in rec['meta']['notes'] if not any(o in x for o in OLD_QUOTE_NOTES)]
        notes += [f"{t['id']}: {QUOTE_NOTE}" for t in rec['tags'] if not quote_found(t['quote'], body)]
        n += notes != rec['meta']['notes']; rec['meta']['notes'] = notes
    return n

def tag_one(tax, rfc, corpus, prompt_file, prompt_hash, model, tries=3):
    """Ask the model about one RFC and check what comes back. Returns a store record, or None if the
    corpus has no text for it."""
    text, truncated = rfc_text(corpus, rfc['id'])
    if text is None: return None
    err = None
    for attempt in range(tries):
        try:
            out, used, cost = ask(prompt_file, message(rfc, text), model); break
        except ModelError as e:
            err = e; time.sleep(20 * (attempt + 1))
    else:
        raise err
    notes = ['text truncated at %d characters' % MAX_CHARS] if truncated else []
    body = quotable(text); tags = []
    for t in out['tags']:
        tid = t['id'] if t['id'] in tax.by_id else tax.lookup(t['id'])
        if not tid: notes.append(f"model chose {t['id']!r}, which is not a tag"); continue
        if any(x['id'] == tid for x in tags): continue
        if not quote_found(t.get('quote'), body):
            notes.append(f'{tid}: {QUOTE_NOTE}')
        tags.append({'id': tid, 'role': t['role'], 'why': t['why'], 'quote': t.get('quote', ''), 'section': t.get('section', '')})
    return {'summary': out['summary'], 'tags': tags, 'rejected': out.get('rejected', []), 'gaps': out.get('gaps', []),
            'meta': {'model': used, 'date': datetime.date.today().isoformat(), 'prompt': prompt_hash, 'notes': notes}, 'cost': cost}

# The model fills in a tag's id before its quote and reasoning and cannot take the id back. So a
# tag it cannot support is sometimes left in with "placeholder" where the reasoning belongs, or
# with reasoning that argues against the tag ("this id is invalid and must be dropped"), often
# wrongly claiming the tag is not in the taxonomy. Such a tag is kept but flagged.
EMPTY_FIELD = re.compile(r'^\s*(placeholder|tbd|todo|x|n/?a|-+|\.+)?\s*$', re.I)
SELF_REJECT = re.compile(r'\b(?:placeholder|(?:this|the) (?:id|tag|entry) is (?:invalid|not valid)|not a valid (?:id|tag)'
                         r'|must be (?:dropped|rejected|removed)|should be (?:disregarded|dropped|removed)'
                         r'|replaced below|choose \S+(?: \S+)? instead)', re.I)

def unfinished(why):
    """The review note for a tag whose reasoning the model did not finish or argued against, or None."""
    w = why.get('why') or ''
    if EMPTY_FIELD.match(w) or EMPTY_FIELD.match(why.get('quote') or ''): return 'the model gave no reasoning (placeholder)'
    if SELF_REJECT.search(w) and not re.search(r'placeholder (record|notice|value|field)', w, re.I):
        return "the model's reasoning argues against this tag"
    return None

# ---- the store: model results, kept in rfc-tags.json ----------------------------
def from_entry(e):
    """The model's result as recorded in an rfc-tags.json entry, or None if the entry has none."""
    m = e.get('tagged')
    if not m: return None
    why = lambda t: m['removed'][t] if t in m['removed'] else e['reasons'][t]
    return {'summary': e.get('summary', ''), 'rejected': e.get('rejected', []), 'gaps': e.get('gaps', []),
            'tags': [dict(id=t, **fields(why(t))) for t in m['tags']],
            'meta': {**{k: m[k] for k in ('model', 'date', 'prompt', 'notes', 'reviews') if k in m},
                     **({'uses': e['uses']} if e.get('uses') else {})}}

def fields(t):
    """The parts of a tag's reasoning that belong to the model result: the model's fields and, for a
    tag a recorded review added, the review's id."""
    return {k: t[k] for k in MODEL_FIELDS + (REVIEW_FIELD,) if k in t}

# A gap is a subject the model found no tag for, but the model sometimes lists a tag that exists.
# build() drops a gap whose whole name is the id of a tag the RFC carries (under engine.id_key).
# Any other gap whose name names an existing tag (named_tags) is left for judgement, because the
# text alone does not show the gap means that tag: a "Name (ACRONYM)" / "ACRONYM (Name)" gap where
# one part names a carried tag (class duplicate-check), and a gap naming a tag the RFC does not carry
# (class unassigned). The tidy step records a verdict in gap-tidy/; build() drops the gaps judged
# duplicates and moves those judged the same as an uncarried tag to the RFC's review notes.
NAME_PARENS = re.compile(r'([^()]+?)\s*\(([^()]+)\)\s*')

def paren_tags(tax, name):
    """For a gap name of the form "X (Y)" (one trailing parenthesised group), the tags whose id is X
    or Y under engine.id_key; [] otherwise. Used to select gaps for judgement and to label
    suggestions on the page, never on its own to drop a gap: an acronym may mean something else in an old RFC
    (TIP, PCP, DSR), and "Name (ACRONYM)" may name a narrower subject than the tag."""
    m = NAME_PARENS.fullmatch(name)
    return list(dict.fromkeys(t for t in (tax.lookup(m[1]), tax.lookup(m[2])) if t)) if m else []

def named_tags(tax, name):
    """The tags a gap's name names, for display: the tag whose id is the whole name under
    engine.id_key, then paren_tags. Ids cannot contain parentheses, so the two never overlap."""
    return list(dict.fromkeys(t for t in [tax.lookup(name)] + paren_tags(tax, name) if t))

GAP_TIDY = pathlib.Path('gap-tidy')
DUP, UNA = 'duplicate-check', 'unassigned'      # the two classes of candidate (see code.md, Tidying suggested tags)
UNASSIGNED_NOTE = 'existing tag suggested but not assigned'

def unassigned_note(v):
    """The review note for a gap judged the same subject as an existing tag the RFC does not carry:
    '<tags>: existing tag suggested but not assigned, as “<name>”. Why: <why> Tidy step: <reason>'.
    Ids contain no ':' or ',' (engine.ID_RE), so the page can take the note apart."""
    return (f"{', '.join(v['matched_tags'])}: {UNASSIGNED_NOTE}, as \u201c{v['gap']['name']}\u201d. "
            f"Why: {v['gap']['why']} Tidy step: {v['reason']}")

def tidy_verdicts(root=GAP_TIDY):
    """The verdict in force for each (rfc, gap name, class) recorded in gap-tidy/<date>.json (see
    code.md): the most recent, by file date and then run, so judging a case again (--rejudge)
    replaces its earlier verdict without rewriting it. In file, run and record order."""
    latest = {}
    for f in sorted(root.glob('*.json')):
        for v in sorted(json.load(open(f))['verdicts'], key=lambda v: v['run']):   # stable: record order within a run
            k = (v['rfc'], v['gap']['name'], v['class']); latest.pop(k, None); latest[k] = v
    return list(latest.values())

def gap_duplicates(verdicts):
    """{(rfc, gap name)} that the tidy step judged "duplicate": a "Name (ACRONYM)" gap that repeats
    only a tag the RFC carries. Matching is on the RFC and the exact name."""
    return {(v['rfc'], v['gap']['name']) for v in verdicts if v['class'] == DUP and v['verdict'] == 'duplicate'}

def gap_same(verdicts):
    """{rfc: [verdict]} for the gaps the tidy step judged "same": the subject of an existing tag the
    RFC does not carry."""
    res = collections.defaultdict(list)
    for v in verdicts:
        if v['class'] == UNA and v['verdict'] == 'same': res[v['rfc']].append(v)
    return res

def moved(tax, v, tags):
    """Whether a "same" verdict v applies to an RFC carrying tags: every tag it names is still in the
    taxonomy and the RFC carries none of them."""
    return all(t in tax.by_id for t in v['matched_tags']) and not any(t in tags for t in v['matched_tags'])

def keep_gap(tax, rid, g, tags, dups, same):
    """Whether build() keeps gap g of RFC rid carrying tags in `gaps`: not if its whole name is a
    carried tag's id, nor if the tidy step judged it a duplicate and the RFC still carries a tag it
    names, nor if it judged it the same as a tag the RFC does not carry (moved to `review`)."""
    if tax.lookup(g['name']) in tags: return False
    if (rid, g['name']) in dups and any(t in tags for t in paren_tags(tax, g['name'])): return False
    return not any(v['gap']['name'] == g['name'] and moved(tax, v, tags) for v in same.get(rid, []))

# ---- tidying gaps that name existing tags ------------------------------------------
# A candidate is a gap that the exact-name rule does not already drop and whose name names an
# existing tag: class duplicate-check when paren_tags() ties it to a tag the RFC carries, class
# unassigned when named_tags() ties it only to tags the RFC does not carry. Every candidate needs a
# verdict of its class in gap-tidy/: after a model run tagger.py asks the model for one per unjudged
# candidate (one case per fresh context) and records it in gap-tidy/<date>.json; --judge-gaps does
# only that; --check fails while any candidate has none. A verdict only ever removes a suggestion or
# moves it to the review notes, never changes a tag, and the record keeps each gap's name and why
# verbatim.
JUDGE_INSTRUCTIONS = 'gap_tidy_instructions.md'
JUDGE_MODEL = 'claude-opus-5-5'     # the model the first verdicts (2026-12-04) were made with
VERDICTS = {DUP: ['duplicate', 'keep'], UNA: ['same', 'different', 'unclear']}
JUDGE_SCHEMAS = {c: {'type': 'object', 'additionalProperties': False, 'required': ['verdict', 'reason'], 'properties': {
    'verdict': {'type': 'string', 'enum': vs}, 'reason': {'type': 'string'}}} for c, vs in VERDICTS.items()}

def judge_prompt(instructions=JUDGE_INSTRUCTIONS):
    """The judge's system prompt: gap_tidy_instructions.md."""
    return open(instructions).read()

def gap_verdicts(root=GAP_TIDY):
    """{(rfc, gap name, class)} with any verdict recorded in gap-tidy/."""
    return {(v['rfc'], v['gap']['name'], v['class']) for v in tidy_verdicts(root)}

def gap_candidates(tax, rfcs, store, out):
    """[(rfc, gap index, gap, matched tags, class)]: every gap needing a verdict, judged or not, in RFC
    order. The gaps are the model's as rfc-tags.json holds them, so a gap already dropped or moved is
    not listed again."""
    res = []
    for r in rfcs:
        rid = r['id']; rec = store.get(rid)
        if not rec: continue
        tags = out[rid]['tags']
        for i, g in enumerate(rec['gaps']):
            if tax.lookup(g['name']) in tags: continue          # dropped by the exact-name rule
            m = [t for t in paren_tags(tax, g['name']) if t in tags]
            if m: res.append((rid, i, g, m, DUP)); continue
            m = [t for t in named_tags(tax, g['name']) if t not in tags]
            if m: res.append((rid, i, g, m, UNA))
    return res

def unjudged(tax, rfcs, store, out, root=GAP_TIDY, again=()):
    """The candidates with no verdict of their class, and those whose verdict in force is one of
    `again` (--rejudge: to judge them again after a change to the instructions)."""
    have = {(v['rfc'], v['gap']['name'], v['class']): v['verdict'] for v in tidy_verdicts(root)}
    return [c for c in gap_candidates(tax, rfcs, store, out) if have.get((c[0], c[2]['name'], c[4]), None) in (None,) + tuple(again)]

def judge_message(tax, rfc, e, case):
    """One case, with what the hand run gave its judges: the question (the case's class); the RFC's
    title, abstract and tags with paths; the gap; each matched tag's id, kind, path, description and
    children, and the RFC's reasoning for it (duplicate-check) or the tagger's reasoning for rejecting
    it, if it did (unassigned)."""
    rid, i, g, matched, cls = case
    kind = lambda t: 'topic' if tax.kind[t] == 'topic' else 'technology'
    rejected = {x['id']: x.get('why', '') for x in e.get('rejected') or []}
    lines = [f'Question: {cls}', f'Case: {rid}#{i}', f'RFC: {rid}', f"Title: {rfc.get('title')}", f"Published: {rfc.get('year')}", '',
             'Abstract:', (rfc.get('abstract') or '(none in rfcs.json)').strip(), '', 'Tags the RFC carries (id [kind]: path):']
    lines += [f"- {t} [{kind(t)}]: {' > '.join(tax.path[t])}" for t in e['tags']]
    lines += ['', 'Gap (suggested new tag):', f"name: {g['name']}", f"why: {g['why']}"]
    for t in matched:
        kids = [x['id'] for x in tax.tags if x.get('parent') == t]
        lines += ['', f'Matched tag: {t}', f'kind: {kind(t)}', f"path: {' > '.join(tax.path[t])}",
                  f"description: {tax.desc[t]}", f"children: {', '.join(kids) or 'none'}"]
        if cls == DUP: lines.append("the RFC's reasoning for this tag: " + json.dumps(e['reasons'].get(t, {}), ensure_ascii=False))
        else: lines.append('the RFC does not carry this tag; the tagger ' + (f'considered and rejected it: {rejected[t]}' if t in rejected
                           else 'recorded no reasoning about it'))
    return '\n'.join(lines) + '\n'

class TidyLog:
    """gap-tidy/<date>.json: a header for each run of the tidy step that day (`runs`) and every
    verdict (`verdicts`, each naming its run), rewritten after each verdict so an interrupted run
    keeps what it paid for. A later run on the same day is added to the file: verdicts stay sorted
    by RFC number and gap index, and runs are listed in the order they ran. A run's header counts
    each verdict value of the classes it judged."""
    def __init__(self, model, effort, prompt_hash, classes=(DUP,), date=None, root=GAP_TIDY):
        self.date = date or datetime.date.today().isoformat(); self.path = root / f'{self.date}.json'
        doc = json.load(open(self.path)) if self.path.exists() else {'date': self.date, 'runs': [], 'verdicts': []}
        self.runs = doc['runs']; self.verdicts = doc['verdicts']
        self.run = {'run': len(self.runs) + 1, 'produced_by': 'tagger.py, automatically after tagging (or --judge-gaps): '
                    'one request per candidate in a fresh context, through the claude program as for tagging',
                    'model': model, 'effort': effort, 'instructions': JUDGE_INSTRUCTIONS, 'prompt_hash': prompt_hash,
                    'cost': 0.0, 'cases': 0, **{x: 0 for c in VERDICTS if c in classes for x in VERDICTS[c]}, 'rfcs': []}
        self.runs.append(self.run)
        self.lock = threading.Lock()

    def add(self, case, verdict, reason, cost):
        rid, i, g, matched, cls = case
        with self.lock:
            self.verdicts.append({'rfc': rid, 'gap_index': i, 'gap': {'name': g['name'], 'why': g['why']},
                                  'matched_tags': matched, 'class': cls, 'verdict': verdict, 'reason': reason, 'run': self.run['run']})
            self.verdicts.sort(key=lambda v: (int(v['rfc'][3:]), v['gap_index'], v['gap']['name']))
            self.run['cases'] += 1; self.run[verdict] += 1; self.run['cost'] = round(self.run['cost'] + cost, 4)
            self.run['rfcs'] = sorted(set(self.run['rfcs']) | {rid}, key=lambda k: int(k[3:]))
            write_tidy(self.path, self.date, self.runs, self.verdicts)

def write_tidy(path, date, runs, verdicts):
    """gap-tidy/<date>.json as TidyLog writes it."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({'date': date, 'runs': runs, 'verdicts': verdicts}, indent=1, ensure_ascii=False) + '\n')

def judge_gaps(tax, rfcs, store, out, model=JUDGE_MODEL, effort=EFFORT, jobs=6, tries=3, again=()):
    """Ask the model for a verdict on every unjudged candidate gap (and on those whose verdict in
    force is one of `again`) and record each as it arrives. Returns the number of failures."""
    todo = unjudged(tax, rfcs, store, out, again=again)
    if not todo: print('tagger: no unjudged candidate gaps', flush=True); return 0
    prompt = judge_prompt(); phash = hashlib.sha256(prompt.encode()).hexdigest()[:12]
    CACHE.mkdir(exist_ok=True); pf = CACHE / f'gap-judge-prompt-{phash}.txt'; pf.write_text(prompt)
    by = {r['id']: r for r in rfcs}; rec = TidyLog(model, effort, phash, classes={c[4] for c in todo})
    print(f'tagger: judging {len(todo)} candidate gaps with {model}, {jobs} at a time; prompt {phash}; record {rec.path}', flush=True)
    def work(case):
        err = None
        for attempt in range(tries):
            try: return case, ask(pf, judge_message(tax, by[case[0]], out[case[0]], case), model, schema=JUDGE_SCHEMAS[case[4]], effort=effort)
            except ModelError as e: err = e; time.sleep(20 * (attempt + 1))
        return case, err
    failed = 0
    with concurrent.futures.ThreadPoolExecutor(jobs) as ex:
        for case, res in ex.map(work, todo):
            if isinstance(res, ModelError): failed += 1; print(f'  {case[0]} {case[2]["name"]!r}: failed: {res}', flush=True); continue
            o, used, cost = res; rec.add(case, o['verdict'], o['reason'], cost)
            print(f"  {case[0]} {case[2]['name']!r} ({case[4]}): {o['verdict']}: {o['reason']}", flush=True)
    print(f"tagger: judged {rec.run['cases']}, failed {failed}, reported cost ${rec.run['cost']:.2f}"
          + ('; run tagger.py --judge-gaps to judge the rest' if failed else ''), flush=True)
    return failed

def unjudged_message(cands):
    lines = [f'tagger: {len(cands)} candidate gap{"s" if len(cands) != 1 else ""} (naming an existing tag) '
             'with no verdict in gap-tidy/; run tagger.py --judge-gaps and commit gap-tidy/ with rfc-tags.json:']
    lines += [f"  {rid}: {g['name']!r} ({cls}: names {', '.join(m)})" for rid, i, g, m, cls in cands[:20]]
    if len(cands) > 20: lines.append(f'  ... and {len(cands) - 20} more')
    return '\n'.join(lines)

def audit_message(probs):
    """review.audit's problems, by review: what is wrong and the first few RFCs it is wrong for."""
    by = collections.defaultdict(list)
    for rid, k, what in probs: by[rid].append((k, what))
    lines = [f'tagger: the review changes in rfc-tags.json do not match reviews/ for {len(by)} review{"s" if len(by) != 1 else ""}; '
             'tags change only by applying a recorded review (review.py apply):']
    for rid, xs in by.items():
        ks = [x for x in xs if x[0]]; n = len({k for k, _ in ks})
        lines += [f'  {rid}: {what}' for k, what in xs if not k]
        if ks: lines.append(f'  {rid}: {n} RFC{"s" if n != 1 else ""}: ' + '; '.join(f'{k} {what}' for k, what in ks[:5]) + (' ...' if len(ks) > 5 else ''))
    return '\n'.join(lines)

def build(tax, rfcs, store):
    """rfc-tags.json from the model results, the hand assignments and the taxonomy. Calls no model."""
    verdicts = tidy_verdicts(); out = {}; dups = gap_duplicates(verdicts); same = gap_same(verdicts); twice = []
    for r in rfcs:
        rid = r['id']; rec = store.get(rid); ov = tax.overrides.get(rid, {})
        tags = []; reasons = {}; review = []; removed = {}   # removed: the model's reasoning for tags the entry does not carry
        if rec:
            if (d := [t for t, n in collections.Counter(t['id'] for t in rec['tags']).items() if n > 1]): twice.append(f"{rid} ({', '.join(d)})")
            review += rec['meta']['notes']
            for t in rec['tags']:
                why = fields(t)
                if t['id'] not in tax.by_id:
                    review.append(f"{t['id']}: no longer in the taxonomy; tag this RFC again"); removed[t['id']] = why; continue
                tags.append(t['id']); reasons[t['id']] = why
                if (note := unfinished(why)): review.append(f"{t['id']}: {note}")
        else:
            review.append(UNTAGGED)
        hand = {'why': ov.get('reason'), 'by': str(ov.get('by', '')), 'date': str(ov.get('date', ''))}
        for t in ov.get('remove', []) or []:
            if t in tags: tags.remove(t); removed[t] = reasons.pop(t)
        for t in ov.get('add', []) or []:
            if t in tags: reasons[t]['hand'] = hand                      # the model chose it too: keep both accounts
            else: tags.append(t); reasons[t] = dict(role='hand', **hand)
        tech, topic = tax.two_axis(tags)
        if HUMOR in tags and len(tags) > 1: review.append(f'{HUMOR} beside other tags (R16)')
        if rec and not tags: review.append('no tags (R7)')
        if tags and not topic: review.append('no topic (R8)')
        if rec and not ov: review += [unassigned_note(v) for v in same.get(rid, []) if moved(tax, v, tags)]
        e = {'title': r.get('title'), 'year': r.get('year'), 'summary': rec['summary'] if rec else None, 'tags': tags, 'reasons': reasons,
             'rejected': rec['rejected'] if rec else [],
             'gaps': [g for g in rec['gaps'] if keep_gap(tax, rid, g, tags, dups, {} if ov else same)] if rec else [],
             **({'uses': rec['meta']['uses']} if rec and rec['meta'].get('uses') else {}),
             'review': [] if ov else review, 'reviewed': bool(ov),
             'paths': [list(p) for p in sorted({tax.path[t][:i] for t in tags for i in range(1, len(tax.path[t]) + 1)})],
             'technology': tech, 'topic': topic, 'tagged': None}
        if rec:
            e['tagged'] = dict({k: v for k, v in rec['meta'].items() if k != 'uses'}, tags=[t['id'] for t in rec['tags']], removed=removed)
        out[rid] = e
    if twice: sys.exit(f'tagger: the same tag listed twice in {len(twice)} RFCs, which no review or tagging should do: {"; ".join(twice[:20])}')
    # a document and the one that obsoletes it are almost always about the same thing: no tag in
    # common, counting ancestors, means one of the two assignments is probably wrong
    closed = {k: {t for p in v['paths'] for t in p} for k, v in out.items()}
    for r in rfcs:
        for o in r.get('obsoleted_by') or []:
            if o in out and closed[r['id']] and closed[o] and not (closed[r['id']] & closed[o]):
                if not out[r['id']]['reviewed']: out[r['id']]['review'].append(f'no tag in common with {o}, which obsoletes it')
                if not out[o]['reviewed']: out[o]['review'].append(f'no tag in common with {r["id"]}, which it obsoletes')
    return out

def write(out, path='rfc-tags.json'):
    tmp = path + '.tmp'
    with open(tmp, 'w') as f: f.write(dumps(out))
    os.replace(tmp, path)

def dumps(out):
    """rfc-tags.json as write() writes it."""
    return json.dumps(out, indent=1, ensure_ascii=False) + '\n'

def check(out, old, path='rfc-tags.json'):
    """Exit 0 if `out` is exactly what `path` holds, else 1, naming the RFCs that differ."""
    if dumps(out) == open(path).read():
        print(f'tagger: {path} is current ({len(out)} RFCs)'); return
    diff = sorted({k for k in set(out) | set(old) if out.get(k) != old.get(k)}, key=lambda k: int(k[3:]))
    print(f'tagger: {path} is not current: {len(diff)} RFCs differ from a rebuild'
          + (f': {" ".join(diff)}' if diff else ' (layout only)')
          + '. Run python3 tagger.py' + ('' if set(out) - set(old) else ' --no-model') + ' and commit the result.')
    for k in diff[:20]:
        if k not in old: print(f'  {k}: no entry in {path}')
        elif k not in out: print(f'  {k}: not in rfcs.json')
        else: print(f"  {k}: differs in {', '.join(f for f in dict.fromkeys(list(out[k]) + list(old[k])) if out[k].get(f) != old[k].get(f))}")
    sys.exit(1)

def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--no-model', action='store_true', help='rebuild rfc-tags.json without calling the model')
    ap.add_argument('--check', action='store_true', help='rebuild in memory without calling the model and write nothing; '
                    'exit 1, naming the RFCs that differ, if the result differs from rfc-tags.json '
                    'or a review change it records is not what applying that review in reviews/ gives')
    ap.add_argument('--recheck', action='store_true', help='look for every stored quote in the corpus text again (after a change to the check); calls no model')
    ap.add_argument('--retag', nargs='+', metavar='RFCn', default=[], help='recovery only: tag these RFCs again, replacing their results and any review changes')
    ap.add_argument('--all', action='store_true', help='recovery only: tag every RFC again, replacing every result and all review changes')
    ap.add_argument('--limit', type=int, help='tag at most this many RFCs in this run (lowest numbers first)')
    ap.add_argument('--jobs', type=int, default=6, help='RFCs in flight at once (default 6)')
    ap.add_argument('--model', default=MODEL, help=f'model to ask (default {MODEL})')
    ap.add_argument('--judge-gaps', action='store_true', help='tag nothing: ask the model for a verdict on each candidate gap '
                    '(naming an existing tag) that has none (done automatically after tagging), record it in gap-tidy/ and rebuild')
    ap.add_argument('--rejudge', nargs='+', metavar='VERDICT', default=[], choices=sorted({x for vs in VERDICTS.values() for x in vs}),
                    help='with --judge-gaps: also judge again the candidates whose verdict in force is one of these (after a change to '
                    'gap_tidy_instructions.md); the new verdict is added to gap-tidy/ and takes precedence over the earlier one')
    ap.add_argument('--judge-model', default=JUDGE_MODEL, help=f'model to judge candidate gaps with (default {JUDGE_MODEL})')
    ap.add_argument('--corpus', default=os.environ.get('RFC_CORPUS', os.path.expanduser('~/Data/RFCs')),
                    help='directory holding rfcNNNN.txt (default $RFC_CORPUS or ~/Data/RFCs)')
    a = ap.parse_args()
    tax = engine.Taxonomy('taxonomy.yaml'); tax.load_overrides('assignments.yaml')
    rfcs = engine.load_rfcs('rfcs.json'); known = {r['id'] for r in rfcs}
    try: old = json.load(open('rfc-tags.json'))
    except FileNotFoundError: old = {}
    store = {k: s for k, v in old.items() if (s := from_entry(v))}
    bad = [x for x in a.retag if x not in known]
    if bad: sys.exit(f'tagger: not in rfcs.json: {bad}')
    lost = sorted(set(old) - known, key=lambda k: int(k[3:]))
    if lost: sys.exit(f'tagger: rfc-tags.json has {len(lost)} RFCs that rfcs.json lacks ({" ".join(lost[:10])}'
                      f'{" ..." if len(lost) > 10 else ""}); refresh rfcs.json with make_corpus_from_index.py')
    if a.check:
        if a.retag or a.all or a.recheck or a.judge_gaps: sys.exit('tagger: --check calls no model and reads no corpus; use it alone')
        out = build(tax, rfcs, store); cands = unjudged(tax, rfcs, store, out)
        if cands: print(unjudged_message(cands))
        import review                                          # here: review.py imports this module
        probs = review.audit(tax, old)
        if probs: print(audit_message(probs))
        check(out, old)
        if cands or probs: sys.exit(1)
        return
    if a.rejudge and not a.judge_gaps: sys.exit('tagger: --rejudge works only with --judge-gaps')
    if a.judge_gaps and (a.no_model or a.retag or a.all): sys.exit('tagger: --judge-gaps tags nothing and calls the model; use it without --no-model, --retag and --all')

    if not a.no_model and not a.judge_gaps:
        prompt = system_prompt(tax); prompt_hash = hashlib.sha256(prompt.encode()).hexdigest()[:12]
        CACHE.mkdir(exist_ok=True); pf = CACHE / f'system-prompt-{prompt_hash}.txt'; pf.write_text(prompt)
        again = known if a.all else set(a.retag)
        todo = sorted((r for r in rfcs if (r['id'] in again if again else r['id'] not in store)), key=lambda r: int(r['id'][3:]))
        for r in list(todo):                                   # results an interrupted run already paid for
            c = CACHE / f"{r['id']}.json"
            if c.exists() and r['id'] not in again:
                rec = json.loads(c.read_text())
                if rec['meta']['prompt'] == prompt_hash: store[r['id']] = rec; todo.remove(r)
        if a.limit: todo = todo[:a.limit]
        amended = [r['id'] for r in todo if store.get(r['id'], {}).get('meta', {}).get('reviews')]
        if amended:
            print(f'tagger: {len(amended)} of these carry changes from recorded reviews, which a new result replaces; '
                  f'run those reviews again if they still apply: {" ".join(amended)}', flush=True)
        print(f'tagger: {len(todo)} RFCs to tag with {a.model}, {a.jobs} at a time; prompt {prompt_hash}', flush=True)
        done = failed = 0; cost = 0.0; notext = []; streak = 0; stop = threading.Event(); lock = threading.Lock()
        def work(r):
            if stop.is_set(): return r, 'skipped'
            try: return r, tag_one(tax, r, a.corpus, pf, prompt_hash, a.model)
            except ModelError as e: return r, e
        with concurrent.futures.ThreadPoolExecutor(a.jobs) as ex:
            for r, rec in ex.map(work, todo):
                if rec == 'skipped': continue
                if rec is None: notext.append(r['id']); continue
                if isinstance(rec, ModelError):
                    failed += 1; streak += 1; print(f"  {r['id']}: failed: {rec}", flush=True)
                    if streak >= 5 and not stop.is_set():
                        stop.set(); print('tagger: five failures in a row; stopping. Results so far are kept; run again to resume.', flush=True)
                    continue
                streak = 0; done += 1; cost += rec.pop('cost', 0)
                (CACHE / f"{r['id']}.json").write_text(json.dumps(rec)); store[r['id']] = rec
                if done % 100 == 0: print(f'  {done} tagged, {failed} failed, ${cost:.2f} so far', flush=True)
        print(f'tagger: tagged {done}, failed {failed}, reported cost ${cost:.2f}', flush=True)
        if notext: print(f'tagger: no text in {a.corpus} for {len(notext)}: {" ".join(notext)}', flush=True)

    if a.recheck: print(f'tagger: quote notes changed for {recheck(store, a.corpus)} RFCs', flush=True)
    out = build(tax, rfcs, store)
    if not a.no_model:                                         # after tagging, or --judge-gaps: judge new candidate gaps
        judge_gaps(tax, rfcs, store, out, a.judge_model, jobs=a.jobs, again=a.rejudge); out = build(tax, rfcs, store)
    write(out)
    if not a.no_model and (left := unjudged(tax, rfcs, store, out)): print(unjudged_message(left), flush=True)
    carried = collections.Counter(t for v in out.values() for p in v['paths'] for t in p)
    print(f"{len(tax.by_id)} tags; {len(out)} RFCs; not tagged by the model {sum(1 for v in out.values() if not v['tagged'])}; "
          f"untagged {sum(1 for v in out.values() if not v['tags'])}; zero-topic {sum(1 for v in out.values() if v['tags'] and not v['topic'])}; "
          f"unused {len([t for t in tax.by_id if t not in carried])}; needing review {sum(1 for v in out.values() if v['review'])}; "
          f"hand-assigned {sum(1 for v in out.values() if v['reviewed'])}")

if __name__ == '__main__':
    main()
