#!/usr/bin/env python3
"""RFC subject tagger: a model reads an RFC with the taxonomy and says which tags it should carry and why.

rfc-tags.json is the record of every assignment and changes only by reviewed commits. This program
adds to it when RFCs are published: refresh rfcs.json (make_corpus_from_index.py), run tagger.py,
which tags only the RFCs rfc-tags.json has no result for, and commit both files in a PR. Existing
tags are changed by recorded reviews (review.py), not by tagging again.

Usage:  python3 tagger.py                 tag every RFC in rfcs.json that rfc-tags.json has no result for
        python3 tagger.py --no-model      call no model: rebuild the derived fields of rfc-tags.json
        python3 tagger.py --check         as --no-model but write nothing; exit 1 if rfc-tags.json is not current
                                          or a candidate gap has no recorded verdict
        python3 tagger.py --judge-gaps    tag nothing: judge the candidate gaps that have no verdict (recovery)
        python3 tagger.py --no-model --recheck   also look for every stored quote in the corpus text again
Recovery only, when something has gone badly wrong (a new result replaces the old one, changes
from recorded reviews included):
        python3 tagger.py --retag RFC9000 RFC9001     tag these again
        python3 tagger.py --all           tag the whole corpus again

Reads   taxonomy.yaml, assignments.yaml, tagging_instructions.md, rfcs.json, rfc-tags.json (if present)
        and the text of each RFC to be tagged from a local copy of the RFC corpus (--corpus).
Writes  rfc-tags.json: for every RFC its tags, the reasoning for each, the tags considered and
        rejected, subjects the taxonomy lacks, full paths and technology/topic coordinates.
        gap-reviews/<date>-auto-named-tags/: after a model run, the model's verdict on each new
        "Name (ACRONYM)" gap that names a tag the RFC carries (see JUDGE_SOURCE below); build()
        drops those judged duplicates.

The model is reached through the `claude` command-line program (Claude Code), which each user
installs and signs in to themselves, or runs with ANTHROPIC_API_KEY set. Nothing else is needed.

Each entry keeps the model's result, which is not asked for again unless --retag or --all says so.
Everything else in an entry (hand assignments, paths, the two axes, review notes) is derived from
that result, taxonomy.yaml, assignments.yaml and rfcs.json. --no-model brings the file up to date
after a change to any of those without calling the model; --check, which CI runs, confirms that
the committed file is up to date.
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
            'meta': {k: m[k] for k in ('model', 'date', 'prompt', 'notes', 'reviews') if k in m}}

def fields(t):
    """The parts of a tag's reasoning that belong to the model result: the model's fields and, for a
    tag a recorded review added, the review's id."""
    return {k: t[k] for k in MODEL_FIELDS + (REVIEW_FIELD,) if k in t}

# A gap is a subject the model found no tag for, but the model sometimes lists a tag it has already
# chosen. build() drops a gap whose whole name is the id of a tag the RFC carries (under
# engine.id_key), so gaps lists only subjects the RFC has no tag for. A name of the form
# "Name (ACRONYM)" / "ACRONYM (Name)" where one part names a carried tag is not dropped: the text
# alone does not show the gap means that tag, so those are left for judgement (paren_tags finds them):
# a gap review in gap-reviews/ records the judgement, and build() drops the gaps it records as duplicates.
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

GAP_REVIEWS = pathlib.Path('gap-reviews')

def gap_duplicates(root=GAP_REVIEWS):
    """{(rfc, gap name)} that a gap review (gap-reviews/<id>/results.json, see code.md) records with
    the final verdict "duplicate": a "Name (ACRONYM)" gap judged to repeat only a tag the RFC
    carries. Every results file is read, in name order; matching is on the RFC and the exact name."""
    return {(c['rfc'], c['gap']['name']) for f in sorted(root.glob('*/results.json'))
            for c in json.load(open(f)) if c['verdict'] == 'duplicate'}

def keep_gap(tax, rid, g, tags, dups):
    """Whether build() keeps gap g of RFC rid carrying tags: not if its whole name is a carried tag's
    id, nor if a gap review recorded it as a duplicate and the RFC still carries a tag it names."""
    if tax.lookup(g['name']) in tags: return False
    return not ((rid, g['name']) in dups and any(t in tags for t in paren_tags(tax, g['name'])))

# ---- judging "Name (ACRONYM)" gaps ----------------------------------------------
# A candidate is a gap that paren_tags() ties to a tag the RFC carries and that the exact-name rule
# does not already drop. Every candidate needs a verdict recorded in gap-reviews/: after a model run
# tagger.py asks the model for one per unjudged candidate (one case per fresh context) and records it
# in gap-reviews/<date>-auto-named-tags/; --judge-gaps does only that; --check fails while any
# candidate has none. A verdict only ever removes a suggestion, never a tag, and the record keeps
# each gap's name and why verbatim. The judge's instructions are those of the first gap review,
# read from its review.yaml, so the hand record and the automatic judge cannot drift apart.
JUDGE_SOURCE = GAP_REVIEWS / '2026-12-04-named-tags' / 'review.yaml'   # instructions and consistency_rule
JUDGE_MODEL = 'claude-opus-5-5'     # the model of the gap review the instructions come from
JUDGE_SLUG = 'auto-named-tags'
JUDGE_SCHEMA = {'type': 'object', 'additionalProperties': False, 'required': ['verdict', 'reason'], 'properties': {
    'verdict': {'type': 'string', 'enum': ['duplicate', 'keep']}, 'reason': {'type': 'string'}}}
JUDGE_FRAME = """

# Consistency rule

{rule}

# This run

This is an automatic run of the review above, one case per request. It replaces the batches, the
output file and the two passes described above: there is one pass, and the consistency rule's test
applies directly to your verdict. The suggestion is kept with its name AND its why, so judge the why
on its own as well as the name:

- **keep** if the why raises a broader or different subject as missing (for example "there is no
  printing tag"), even when the name is a plain expansion of the tag and the why is also confused
  about the tag's id;
- **keep** if the why argues the tag is placed or described wrongly or too narrowly (for example it
  sits under congestion control but not QoS; its description covers only part of the protocol),
  even when the why also wrongly believes the tag is missing;
- **duplicate** only when the why's whole content is doubt about the tag's id, a statement that
  there is no gap, or a restatement of what the tag covers. A remark that depends only on the tag's
  id being wrong does not make it a keep;
- when in doubt, **keep**.

The RFC text is not available; decide from the material in the message. Answer with the structured
output: `verdict` (duplicate or keep) and `reason` (one sentence, as described under Output).
"""

def judge_prompt(source=JUDGE_SOURCE):
    """The judge's system prompt: the instructions and consistency rule recorded in `source`, and how
    this run differs from the hand run that recorded them."""
    import yaml
    r = yaml.safe_load(open(source))
    return r['instructions'].rstrip() + JUDGE_FRAME.format(rule=r['consistency_rule'].strip())

def gap_verdicts(root=GAP_REVIEWS):
    """{(rfc, gap name)} with any verdict recorded in gap-reviews/<id>/results.json."""
    return {(c['rfc'], c['gap']['name']) for f in sorted(root.glob('*/results.json')) for c in json.load(open(f))}

def gap_candidates(tax, rfcs, store, out):
    """[(rfc, gap index, gap, matched tags)]: every gap needing a verdict, judged or not, in RFC order."""
    res = []
    for r in rfcs:
        rid = r['id']; rec = store.get(rid)
        if not rec: continue
        tags = out[rid]['tags']
        for i, g in enumerate(rec['gaps']):
            if tax.lookup(g['name']) in tags: continue          # dropped by the exact-name rule
            m = [t for t in paren_tags(tax, g['name']) if t in tags]
            if m: res.append((rid, i, g, m))
    return res

def unjudged(tax, rfcs, store, out, root=GAP_REVIEWS):
    have = gap_verdicts(root)
    return [c for c in gap_candidates(tax, rfcs, store, out) if (c[0], c[2]['name']) not in have]

def judge_message(tax, rfc, e, case):
    """One case, with what the hand run gave its judges: the RFC's title, abstract and tags with
    paths; the gap; each matched tag's id, kind, path, description and children, and the RFC's
    reasoning for it."""
    rid, i, g, matched = case
    kind = lambda t: 'topic' if tax.kind[t] == 'topic' else 'technology'
    lines = [f'Case: {rid}#{i}', f'RFC: {rid}', f"Title: {rfc.get('title')}", f"Published: {rfc.get('year')}", '',
             'Abstract:', (rfc.get('abstract') or '(none in rfcs.json)').strip(), '', 'Tags the RFC carries (id [kind]: path):']
    lines += [f"- {t} [{kind(t)}]: {' > '.join(tax.path[t])}" for t in e['tags']]
    lines += ['', 'Gap (suggested new tag):', f"name: {g['name']}", f"why: {g['why']}"]
    for t in matched:
        kids = [x['id'] for x in tax.tags if x.get('parent') == t]
        lines += ['', f'Matched tag: {t}', f'kind: {kind(t)}', f"path: {' > '.join(tax.path[t])}",
                  f"description: {tax.desc[t]}", f"children: {', '.join(kids) or 'none'}",
                  "the RFC's reasoning for this tag: " + json.dumps(e['reasons'].get(t, {}), ensure_ascii=False)]
    return '\n'.join(lines) + '\n'

class GapRecord:
    """gap-reviews/<date>-auto-named-tags/: review.yaml and results.json, rewritten after each verdict
    so an interrupted run keeps what it paid for. A record already there for the date (an earlier
    run that day) is added to: results stay sorted by RFC number and gap index, and each run is
    listed in the order it ran."""
    def __init__(self, model, effort, prompt_hash, date=None, root=GAP_REVIEWS):
        self.date = date or datetime.date.today().isoformat(); self.id = f'{self.date}-{JUDGE_SLUG}'
        self.dir = root / self.id; rp = self.dir / 'results.json'; yp = self.dir / 'review.yaml'
        import yaml; self.yaml = yaml
        self.results = json.load(open(rp)) if rp.exists() else []
        self.meta = yaml.safe_load(open(yp)) if yp.exists() else None
        self.run = {'model': model, 'effort': effort, 'prompt_hash': prompt_hash, 'cases': 0, 'cost': 0.0, 'rfcs': []}
        self.lock = threading.Lock()

    def add(self, case, verdict, reason, cost):
        rid, i, g, matched = case
        with self.lock:
            self.results.append({'rfc': rid, 'gap_index': i, 'gap': {'name': g['name'], 'why': g['why']},
                                 'matched_tags': matched, 'verdict': verdict, 'reason': reason})
            self.results.sort(key=lambda c: (int(c['rfc'][3:]), c['gap_index'], c['gap']['name']))
            self.run['cases'] += 1; self.run['cost'] = round(self.run['cost'] + cost, 4)
            self.run['rfcs'] = sorted(set(self.run['rfcs']) | {rid}, key=lambda k: int(k[3:]))
            self.write()

    def write(self):
        m = self.meta or {}
        runs = list(m.get('runs') or []) + [self.run]
        scope = sorted({c['rfc'] for c in self.results}, key=lambda k: int(k[3:]))
        n = collections.Counter(c['verdict'] for c in self.results)
        doc = {'id': self.id,
               'title': 'Suggested tags that only repeat a carried tag, written as Name (ACRONYM): judged automatically after tagging',
               'opened': self.date, 'by': 'tagger.py (automatic)',
               'method': 'automatic: tagger.py asks the model about each unjudged candidate gap, one case per fresh context '
                         '(the claude program, as for tagging); verdicts apply without an approval step and can only remove suggestions',
               'model': ', '.join(dict.fromkeys(r['model'] for r in runs)),
               'instructions': f'{JUDGE_SOURCE.as_posix()} (instructions and consistency_rule), with the framing in tagger.py JUDGE_FRAME',
               'scope': scope,
               'outcome': f"{n['duplicate']} duplicate (dropped), {n['keep']} keep",
               'cost': round(sum(r['cost'] for r in runs), 2),
               'runs': runs}
        self.dir.mkdir(parents=True, exist_ok=True)
        (self.dir / 'results.json').write_text(json.dumps(self.results, indent=1, ensure_ascii=False) + '\n')
        (self.dir / 'review.yaml').write_text(
            '# A gap review written by tagger.py (see code.md): verdicts on "Name (ACRONYM)" suggested tags.\n'
            + self.yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=100))

def judge_gaps(tax, rfcs, store, out, model=JUDGE_MODEL, effort=EFFORT, jobs=6, tries=3):
    """Ask the model for a verdict on every unjudged candidate gap and record each as it arrives.
    Returns the number still unjudged (failures)."""
    todo = unjudged(tax, rfcs, store, out)
    if not todo: print('tagger: no unjudged candidate gaps', flush=True); return 0
    prompt = judge_prompt(); phash = hashlib.sha256(prompt.encode()).hexdigest()[:12]
    CACHE.mkdir(exist_ok=True); pf = CACHE / f'gap-judge-prompt-{phash}.txt'; pf.write_text(prompt)
    by = {r['id']: r for r in rfcs}; rec = GapRecord(model, effort, phash)
    print(f'tagger: judging {len(todo)} candidate gaps with {model}, {jobs} at a time; prompt {phash}; record {rec.dir}', flush=True)
    def work(case):
        err = None
        for attempt in range(tries):
            try: return case, ask(pf, judge_message(tax, by[case[0]], out[case[0]], case), model, schema=JUDGE_SCHEMA, effort=effort)
            except ModelError as e: err = e; time.sleep(20 * (attempt + 1))
        return case, err
    failed = 0
    with concurrent.futures.ThreadPoolExecutor(jobs) as ex:
        for case, res in ex.map(work, todo):
            if isinstance(res, ModelError): failed += 1; print(f'  {case[0]} {case[2]["name"]!r}: failed: {res}', flush=True); continue
            o, used, cost = res; rec.add(case, o['verdict'], o['reason'], cost)
            print(f"  {case[0]} {case[2]['name']!r}: {o['verdict']}", flush=True)
    print(f"tagger: judged {rec.run['cases']}, failed {failed}, reported cost ${rec.run['cost']:.2f}"
          + ('; run tagger.py --judge-gaps to judge the rest' if failed else ''), flush=True)
    return failed

def unjudged_message(cands):
    lines = [f'tagger: {len(cands)} candidate gap{"s" if len(cands) != 1 else ""} ("Name (ACRONYM)" naming a carried tag) '
             'with no verdict in gap-reviews/; run tagger.py --judge-gaps and commit the record with rfc-tags.json:']
    lines += [f"  {rid}: {g['name']!r} (names {', '.join(m)})" for rid, i, g, m in cands[:20]]
    if len(cands) > 20: lines.append(f'  ... and {len(cands) - 20} more')
    return '\n'.join(lines)

def build(tax, rfcs, store):
    """rfc-tags.json from the model results, the hand assignments and the taxonomy. Calls no model."""
    out = {}; dups = gap_duplicates()
    for r in rfcs:
        rid = r['id']; rec = store.get(rid); ov = tax.overrides.get(rid, {})
        tags = []; reasons = {}; review = []; removed = {}   # removed: the model's reasoning for tags the entry does not carry
        if rec:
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
        e = {'title': r.get('title'), 'year': r.get('year'), 'summary': rec['summary'] if rec else None, 'tags': tags, 'reasons': reasons,
             'rejected': rec['rejected'] if rec else [],
             'gaps': [g for g in rec['gaps'] if keep_gap(tax, rid, g, tags, dups)] if rec else [],
             'review': [] if ov else review, 'reviewed': bool(ov),
             'paths': [list(p) for p in sorted({tax.path[t][:i] for t in tags for i in range(1, len(tax.path[t]) + 1)})],
             'technology': tech, 'topic': topic, 'tagged': None}
        if rec:
            e['tagged'] = dict(rec['meta'], tags=[t['id'] for t in rec['tags']], removed=removed)
        out[rid] = e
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
                    'exit 1, naming the RFCs that differ, if the result differs from rfc-tags.json')
    ap.add_argument('--recheck', action='store_true', help='look for every stored quote in the corpus text again (after a change to the check); calls no model')
    ap.add_argument('--retag', nargs='+', metavar='RFCn', default=[], help='recovery only: tag these RFCs again, replacing their results and any review changes')
    ap.add_argument('--all', action='store_true', help='recovery only: tag every RFC again, replacing every result and all review changes')
    ap.add_argument('--limit', type=int, help='tag at most this many RFCs in this run (lowest numbers first)')
    ap.add_argument('--jobs', type=int, default=6, help='RFCs in flight at once (default 6)')
    ap.add_argument('--model', default=MODEL, help=f'model to ask (default {MODEL})')
    ap.add_argument('--judge-gaps', action='store_true', help='tag nothing: ask the model for a verdict on each "Name (ACRONYM)" '
                    'candidate gap that has none (done automatically after tagging), record it in gap-reviews/ and rebuild')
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
        check(out, old)
        if cands: sys.exit(1)
        return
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
        judge_gaps(tax, rfcs, store, out, a.judge_model, jobs=a.jobs); out = build(tax, rfcs, store)
    write(out)
    if not a.no_model and (left := unjudged(tax, rfcs, store, out)): print(unjudged_message(left), flush=True)
    carried = collections.Counter(t for v in out.values() for p in v['paths'] for t in p)
    print(f"{len(tax.by_id)} tags; {len(out)} RFCs; not tagged by the model {sum(1 for v in out.values() if not v['tagged'])}; "
          f"untagged {sum(1 for v in out.values() if not v['tags'])}; zero-topic {sum(1 for v in out.values() if v['tags'] and not v['topic'])}; "
          f"unused {len([t for t in tax.by_id if t not in carried])}; needing review {sum(1 for v in out.values() if v['review'])}; "
          f"hand-assigned {sum(1 for v in out.values() if v['reviewed'])}")

if __name__ == '__main__':
    main()
