#!/usr/bin/env python3
"""Recorded reviews: a model re-reads a set of tagged RFCs against one concern and proposes changes;
a person decides whether to apply them to rfc-tags.json.

Usage:  python3 review.py new SLUG --by NAME [--rule | --relations]   start reviews/<date>-SLUG/review.yaml to fill in
        python3 review.py scope REVIEW            list the RFCs in scope and the tags they carry now
        python3 review.py run REVIEW [--limit N]  ask the model about each RFC in scope (or apply the rule);
                                                  write results.json and report.md
        python3 review.py verify REVIEW [--limit N]   a relations review: a second opinion on each proposed removal
        python3 review.py report REVIEW           write report.md again from results.json
        python3 review.py apply REVIEW --by NAME [--relations R ...] [--only RFCn ...] [--except RFCn ...] [--note TEXT]
        python3 review.py decline REVIEW --by NAME --note TEXT
        python3 review.py revert REVIEW --by NAME --note TEXT

A review is a directory under reviews/ that holds the whole record:
  review.yaml    the concern: feedback, instructions, scope, model (written by a person)
  results.json   what the model proposed for each RFC, with the instructions and prompt it saw
  report.md      the same for reading, and the decision once made (a relations review: a summary)
  changes.md     a relations review only: every proposed change, one RFC to a paragraph
  decision.yaml  who decided what and when: applied, declined, reverted
  verify.json    a relations review only: the second opinion on each proposed removal (review.py verify)
  results-<hash>.json   results of an earlier run whose instructions were since amended

REVIEW is the directory or its name. Each RFC is reviewed in its own fresh model context (a
sub-agent: the `claude` program, as tagger.py uses it) given the review's instructions, the
taxonomy, the RFC's current tags with their reasoning, and its full text.

Each answer is saved in .tagger-cache/review-<id>/ as it arrives, so a run that stops (a usage
limit, five failures in a row, --limit reached) loses nothing: the next run asks only about the RFCs
not yet answered under the same prompt, and results.json is rebuilt from what has been answered.

A relations review (method: relations) asks the model to give every tag the RFC carries and every
tag the tagger rejected one relation: about, uses, mentions, wrong-meaning or implied. A carried tag
judged uses, mentions or wrong-meaning is removed; a rejected tag judged about is added. The model
also lists further technologies the document uses. Its scope may be the whole corpus (all: true).

A rule review (method: rule in review.yaml) uses no model: run applies a deterministic rule to each
RFC in scope (rule: keep_only: [tags] removes every other tag; remove: [tags] removes these). A rule
never adds a tag. Everything else (results, report, apply, decline, revert) is the same, and the
rule is part of the instructions hash, so amending it means running the review again.

Reviews are how tags change: a person opens one, runs it once, reads report.md and applies all,
some or none of it; it can be reverted, amended and run again. Reviews are run by a person, never by CI.

Applying a review changes the model results stored in rfc-tags.json: removed tags are taken out
(their reasoning is kept under tagged.reviews), added tags carry the review's id. Only the entries
the review changes are rewritten, with the review notes of the RFCs they obsolete or are obsoleted
by. apply and revert refuse to run unless rfcs.json and rfc-tags.json cover the same RFCs and
rfc-tags.json is current (what tagger.py would build); revert also refuses while a review applied
after it has changed one of the same RFCs. tagger.py --check also replays every applied review
against the entries (audit). assignments.yaml is not touched. Retagging an
RFC with tagger.py --retag replaces its result, review changes included.
"""
import argparse, collections, concurrent.futures, datetime, hashlib, json, pathlib, sys, textwrap, threading, time
import yaml
import engine, tagger

ROOT = pathlib.Path('reviews')
GENERIC = 'review_instructions.md'
SCHEMA = {'type': 'object', 'additionalProperties': False, 'required': ['verdict', 'why', 'remove', 'add'], 'properties': {
    'verdict': {'type': 'string', 'enum': ['keep', 'change']},
    'why': {'type': 'string'},
    'remove': {'type': 'array', 'items': {'type': 'object', 'additionalProperties': False, 'required': ['id', 'why'],
               'properties': {'id': {'type': 'string'}, 'why': {'type': 'string'}}}},
    'add': {'type': 'array', 'items': {'type': 'object', 'additionalProperties': False,
            'required': ['id', 'role', 'quote', 'section', 'why'],
            'properties': {'id': {'type': 'string'}, 'role': {'type': 'string', 'enum': ['primary', 'secondary']},
                           'quote': {'type': 'string'}, 'section': {'type': 'string'}, 'why': {'type': 'string'}}}}}}
TEMPLATE = """\
# A recorded review. Fill in title, feedback, instructions and scope, then: python3 review.py run {id}
id: {id}
title: ''          # one line: the concern
opened: {date}
by: {by}           # who opened the review
feedback: |
  What was reported, by whom (or where), and about which RFC. Quote it where you can.
instructions: |
  What the reviewer is to check in each RFC in scope, and what to do in each case. Say which tags
  it may remove or add, and that it changes nothing else.
scope:             # the union of these; drop the ones not used
  tags: []         # RFCs carrying any of these tags directly
  rfcs: []         # these RFCs
  reviews: []      # the RFCs an earlier review covered
# model: claude-sonnet-5-5   # default: the tagger's model
# effort: medium
"""
RULE_TEMPLATE = """\
# A recorded rule review: no model. Fill in title, feedback, instructions, rule and scope, then: python3 review.py run {id}
id: {id}
title: ''          # one line: the concern
opened: {date}
by: {by}           # who opened the review
method: rule
feedback: |
  What was reported, by whom (or where), and about which RFC. Quote it where you can.
instructions: |
  The rule in words and why (cite requirements, e.g. R16). Recorded and shown in the report;
  not sent to any model.
rule:              # one or both; a rule never adds a tag
  keep_only: []    # remove every tag except these
  remove: []       # remove these tags
scope:             # the union of these; drop the ones not used
  tags: []         # RFCs carrying any of these tags directly
  rfcs: []         # these RFCs
  reviews: []      # the RFCs an earlier review covered
"""
RULE_KEYS = ('keep_only', 'remove')
METHODS = ('model', 'rule', 'relations')

# A relations review: one relation for each carried and each rejected tag (see review_relations.md).
GENERIC_RELATIONS = 'review_relations.md'
RELATIONS = ('about', 'uses', 'mentions', 'wrong-meaning', 'implied')
DROP = ('uses', 'mentions', 'wrong-meaning')     # a carried tag with one of these relations is removed
USES_ALSO_MAX = 8
USES_LEFT_OUT = ('IANA',)   # used by nearly every RFC (IANA Considerations); not recorded in the uses field
APPLY_RELATIONS = ('about', 'uses', 'mentions', 'wrong-meaning')   # apply --relations: about adds tags, the others remove them
GENERIC_VERIFY = 'review_verify.md'   # a second opinion on a relations review's removals (review.py verify)
SCHEMA_VERIFY = {'type': 'object', 'additionalProperties': False, 'required': ['decisions'], 'properties': {
    'decisions': {'type': 'array', 'items': {'type': 'object', 'additionalProperties': False, 'required': ['id', 'decision', 'why'],
                  'properties': {'id': {'type': 'string'}, 'decision': {'type': 'string', 'enum': ['remove', 'keep']},
                                 'why': {'type': 'string'}}}}}}
_quoted = {'quote': {'type': 'string'}, 'section': {'type': 'string'}}
SCHEMA_RELATIONS = {'type': 'object', 'additionalProperties': False, 'required': ['verdict', 'why', 'judgements', 'uses_also'], 'properties': {
    'verdict': {'type': 'string', 'enum': ['keep', 'change']},
    'why': {'type': 'string'},
    'judgements': {'type': 'array', 'items': {'type': 'object', 'additionalProperties': False,
                   'required': ['id', 'was', 'relation', 'why', 'role', 'quote', 'section'],
                   'properties': {'id': {'type': 'string'}, 'was': {'type': 'string', 'enum': ['carried', 'rejected']},
                                  'relation': {'type': 'string', 'enum': list(RELATIONS)}, 'why': {'type': 'string'},
                                  'role': {'type': 'string', 'enum': ['primary', 'secondary', '']}, **_quoted}}},
    'uses_also': {'type': 'array', 'items': {'type': 'object', 'additionalProperties': False, 'required': ['id', 'why', 'quote', 'section'],
                  'properties': {'id': {'type': 'string'}, 'why': {'type': 'string'}, **_quoted}}}}}
RELATIONS_TEMPLATE = """\
# A recorded relations review. Fill in title, feedback, instructions and scope, then: python3 review.py run {id}
id: {id}
title: ''          # one line: the concern
opened: {date}
by: {by}           # who opened the review
method: relations
feedback: |
  What was reported, by whom (or where), and about which RFCs. Quote it where you can.
instructions: |
  The test that decides between about and the other relations for this review, with examples.
scope:
  all: true        # every RFC the model has tagged; or tags / rfcs / reviews as for a model review
  exclude_tags: [] # leave out RFCs carrying any of these tags
# model: claude-sonnet-5-5   # default: the tagger's model
# effort: medium
"""

# ---- loading ------------------------------------------------------------------
def locate(name):
    d = pathlib.Path(name)
    if not d.is_dir(): d = ROOT / name
    if not (d / 'review.yaml').exists(): sys.exit(f'review: no review.yaml in {d}')
    return d

def load(d):
    r = yaml.safe_load(open(d / 'review.yaml'))
    for k in ('id', 'title', 'feedback', 'instructions', 'scope'):
        if not r.get(k): sys.exit(f'review: {d}/review.yaml needs {k}')
    if r['id'] != d.name: sys.exit(f'review: id {r["id"]!r} does not match its directory {d.name!r}')
    m = r.get('method') or 'model'
    if m not in METHODS: sys.exit(f'review: {d}/review.yaml: method must be one of {", ".join(METHODS)}, not {m!r}')
    if m == 'rule':
        given = [k for k in ('model', 'effort') if k in r]
        if given: sys.exit(f'review: {d}/review.yaml: {" and ".join(given)} given with method: rule, which uses no model; remove {"them" if len(given) > 1 else "it"}')
        rule = r.get('rule')
        if not isinstance(rule, dict): sys.exit(f'review: {d}/review.yaml: method: rule needs a rule (keep_only and/or remove)')
        extra = sorted(set(rule) - set(RULE_KEYS))
        if extra: sys.exit(f'review: {d}/review.yaml: unknown rule key(s) {extra}; a rule has only {" and ".join(RULE_KEYS)}')
        for k in RULE_KEYS:
            if k in rule and not (isinstance(rule[k], list) and all(isinstance(t, str) for t in rule[k])):
                sys.exit(f'review: {d}/review.yaml: rule {k} must be a list of tag ids')
        if not any(rule.get(k) for k in RULE_KEYS): sys.exit(f'review: {d}/review.yaml: the rule needs keep_only or remove (a non-empty list)')
    elif 'rule' in r: sys.exit(f'review: {d}/review.yaml: a rule is given but method is not rule')
    for prior in r.get('supersedes') or []:
        if m != 'relations' or not (ROOT / prior / 'review.yaml').exists():
            sys.exit(f'review: {d}/review.yaml: supersedes {prior!r}: a relations review can supersede only an existing review')
    return r

def is_rule(r):
    return r.get('method') == 'rule'

def is_relations(r):
    return r.get('method') == 'relations'

def rule_of(r):
    """The rule as recorded: only the keys given with a non-empty list, in a fixed order."""
    return {k: list(r['rule'][k]) for k in RULE_KEYS if r['rule'].get(k)}

def rule_text(rule):
    return '; '.join(f"{k} [{', '.join(v)}]" for k, v in rule.items())

def instructions_hash(r):
    """What the review asks, hashed: amending it means running the review again. For a model review,
    the feedback and instructions; for a rule review, those and the rule."""
    s = r['feedback'] + r['instructions']
    if is_rule(r): s += json.dumps(rule_of(r), sort_keys=True, ensure_ascii=False, separators=(',', ':'))
    return hashlib.sha256(s.encode()).hexdigest()[:12]

def check_rule_tags(r, tax):
    bad = [t for k, v in rule_of(r).items() for t in v if t not in tax.by_id]
    if bad: sys.exit(f'review: the rule names unknown tag(s) {bad}')

def by_rule(rule, e, tax):
    """A rule applied to one rfc-tags.json entry: the result in the shape check() returns."""
    before = list(e['tags']); text = rule_text(rule); remove = []
    for t in before:
        if 'keep_only' in rule and t not in rule['keep_only']:
            remove.append({'id': t, 'why': f"Rule {text}: {t} is not among the tags kept."})
        elif t in rule.get('remove', []):
            remove.append({'id': t, 'why': f"Rule {text}: {t} is among the tags removed."})
    gone = [x['id'] for x in remove]; after = [t for t in before if t not in gone]
    notes = [f"{t} is a hand assignment (assignments.yaml); apply cannot remove it"
             for t in gone if e['reasons'].get(t, {}).get('role') == 'hand' or 'hand' in e['reasons'].get(t, {})]
    if before and not after: notes.append('no tags would remain')
    elif after and not tax.two_axis(after)[1]: notes.append('no topic would remain (R8)')
    why = f"Rule {text}: " + (f"removes {', '.join(gone)}." if gone else 'removes nothing; the RFC carries no tag the rule removes.')
    return {'verdict': 'change' if gone else 'keep', 'why': why, 'before': before, 'after': after,
            'remove': remove, 'add': [], 'notes': notes}

def decision(d):
    p = d / 'decision.yaml'
    return (yaml.safe_load(open(p)) or {}).get('events', []) if p.exists() else []

def state(d):
    """'open', 'applied', 'declined' or 'reverted': the last decision taken."""
    ev = decision(d)
    return ev[-1]['action'] if ev else 'open'

def record(d, event):
    ev = decision(d) + [event]
    (d / 'decision.yaml').write_text(yaml.safe_dump({'events': ev}, sort_keys=False, allow_unicode=True, width=100))

def context():
    tax = engine.Taxonomy('taxonomy.yaml'); tax.load_overrides('assignments.yaml')
    rfcs = {r['id']: r for r in engine.load_rfcs('rfcs.json')}
    out = json.load(open('rfc-tags.json'))
    return tax, rfcs, out

def store_of(tax, rfcs, out):
    """The model results held in rfc-tags.json, after checking that a review can change them safely:
    rfcs.json and rfc-tags.json cover the same RFCs, and rfc-tags.json is what tagger.py would build
    from its inputs, so that rebuilding changes nothing a review did not."""
    have, want = set(out), set(rfcs)
    if have != want:
        n = lambda x: sorted(x, key=lambda k: int(k[3:]))
        extra, lost = n(want - have), n(have - want)
        sys.exit('review: rfcs.json and rfc-tags.json do not cover the same RFCs'
                 + (f'; {len(extra)} in rfcs.json only ({" ".join(extra[:10])}{" ..." if len(extra) > 10 else ""}): tag them with tagger.py' if extra else '')
                 + (f'; {len(lost)} in rfc-tags.json only ({" ".join(lost[:10])}{" ..." if len(lost) > 10 else ""}): refresh rfcs.json' if lost else '')
                 + '. Commit that first; nothing changed.')
    store = {k: s for k, v in out.items() if (s := tagger.from_entry(v))}
    if tagger.build(tax, list(rfcs.values()), store) != out:
        sys.exit('review: rfc-tags.json is not current with taxonomy.yaml, assignments.yaml and rfcs.json '
                 '(python3 tagger.py --check says which RFCs differ). Run tagger.py --no-model and commit that first; nothing changed.')
    return store

def save(tax, rfcs, out, store, changed):
    """Rebuild and write rfc-tags.json, taking from the rebuild only the entries of `changed` and of
    the RFCs they obsolete or are obsoleted by (whose review notes depend on them). Returns those
    neighbours whose entries changed."""
    new = tagger.build(tax, list(rfcs.values()), store)
    near = {o for k in changed for o in (rfcs[k].get('obsoletes') or []) + (rfcs[k].get('obsoleted_by') or []) if o in out}
    take = set(changed) | near
    stray = sorted(k for k in new if k not in take and new[k] != out[k])
    if stray: sys.exit(f'review: internal error: a rebuild would also change {stray}; nothing written')
    tagger.write({k: new[k] if k in take else out[k] for k in out})
    return sorted((k for k in near - set(changed) if new[k] != out[k]), key=lambda k: int(k[3:]))

def in_scope(r, tax, out):
    """The RFCs in scope: the union of all (every RFC the model has tagged), tags, rfcs and reviews,
    less any carrying one of exclude_tags."""
    s = r['scope']; ids = set()
    for t in (s.get('tags') or []) + (s.get('exclude_tags') or []):
        if t not in tax.by_id: sys.exit(f'review: scope names unknown tag {t!r}')
    if s.get('all'): ids |= {k for k, v in out.items() if v['tagged']}
    for t in s.get('tags') or []:
        ids |= {k for k, v in out.items() if t in v['tags']}
    ids |= set(s.get('rfcs') or [])
    for prior in s.get('reviews') or []:
        ids |= set(json.load(open(locate(prior) / 'results.json'))['rfcs'])
    missing = sorted(ids - set(out))
    if missing: sys.exit(f'review: not in rfc-tags.json: {missing}')
    ex = set(s.get('exclude_tags') or [])
    ids = {k for k in ids if not ex & set(out[k]['tags'])}
    return sorted(ids, key=lambda k: int(k[3:]))

# ---- what the reviewer is given -----------------------------------------------
def prompt(r, tax):
    return (open(GENERIC_RELATIONS if is_relations(r) else GENERIC).read() + f"\n\n# This review: {r['title']}\n\n## Feedback that raised it\n\n{r['feedback'].strip()}\n\n"
            f"## Instructions\n\n{r['instructions'].strip()}\n\n# Taxonomy\n\n" + tagger.taxonomy_tree(tax))

def rejected_of(e, tax):
    """The tags the tagger rejected for an entry, as (tag id, the tagger's reason): each a tag in the
    taxonomy, once, and not one the RFC carries."""
    seen = {}
    for x in e.get('rejected') or []:
        t = x['id'] if x['id'] in tax.by_id else tax.lookup(x['id'])
        if t and t not in e['tags'] and t not in seen: seen[t] = x.get('why', '')
    return list(seen.items())

def message(rid, rfc, e, tax, text, rejected=False):
    """What the reviewer is given about one RFC. With rejected, the tags the tagger rejected too."""
    lines = []
    for t in e['tags']:
        why = e['reasons'].get(t, {})
        path = ' > '.join(tax.path[t])
        how = 'hand assignment' if why.get('role') == 'hand' else why.get('role', '')
        lines.append(f"- {t}  (path: {path}; {how})\n  reasoning: {why.get('why', '')}\n  quote: {why.get('quote', '')}")
    gone = [f"- {t}: {x.get('why', '')}" for rv in (e.get('tagged') or {}).get('reviews', []) for t, x in rv['removed'].items()]
    return (f"Document: {rid}\nTitle: {rfc.get('title')}\nPublished: {rfc.get('year')} {rfc.get('month') or ''}\n"
            f"Stream: {rfc.get('stream')}\nWorking group: {rfc.get('wg')}\nStatus: {rfc.get('status')}\n"
            f"Summary (tagger's): {e.get('summary')}\n\n===== CURRENT TAGS =====\n" + ('\n'.join(lines) or '(none)') + '\n'
            + (f"\n===== TAGS REMOVED BY EARLIER REVIEWS =====\n" + '\n'.join(gone) + '\n' if gone else '')
            + (f"\n===== TAGS THE TAGGER REJECTED =====\n" + ('\n'.join(f"- {t}  (path: {' > '.join(tax.path[t])})\n  tagger's reason: {why}"
                                                                for t, why in rejected_of(e, tax)) or '(none)') + '\n' if rejected else '')
            + f"\n===== FULL TEXT =====\n{text}")

def check(out, before, tax, text, reasons=None, earlier=()):
    """The model's proposal checked against the taxonomy and the text. Returns the cleaned proposal.
    A removal is not checked against the text, so one that takes off a tag the tagger chose as
    primary is flagged for the person deciding. earlier: tags an earlier review removed, not added again."""
    notes = []; body = tagger.quotable(text)
    remove = []
    for x in out['remove']:
        if x['id'] not in before: notes.append(f"proposed removing {x['id']!r}, which the RFC does not carry"); continue
        if x['id'] not in {y['id'] for y in remove}: remove.append(x)
    add = []
    for x in out['add']:
        tid = x['id'] if x['id'] in tax.by_id else tax.lookup(x['id'])
        if not tid: notes.append(f"proposed adding {x['id']!r}, which is not a tag"); continue
        if tid in {y['id'] for y in add}: notes.append(f'proposed adding {tid} more than once; the first stands'); continue
        if tid in before:                      # removing and adding the same tag changes nothing
            notes.append(f'proposed removing and adding {tid}; no change' if tid in {y['id'] for y in remove} else f'proposed adding {tid}, already carried')
            remove = [y for y in remove if y['id'] != tid]; continue
        if tid in earlier: notes.append(f'{tid} was removed by an earlier review; not added again'); continue
        if not tagger.quote_found(x['quote'], body): notes.append(f'{tid}: {tagger.QUOTE_NOTE}')
        add.append(dict(x, id=tid))
    after = [t for t in before if t not in {y['id'] for y in remove}] + [x['id'] for x in add]
    changed = after != before
    for x in remove:
        if (reasons or {}).get(x['id'], {}).get('role') == 'primary':
            notes.append(f"flag: removes {x['id']}, the tagger's primary tag")
    if (out['verdict'] == 'change') != changed: notes.append(f"verdict {out['verdict']!r} but the proposal {'changes' if changed else 'changes nothing'}")
    return {'verdict': 'change' if changed else 'keep', 'why': out['why'], 'before': before, 'after': after,
            'remove': remove, 'add': add, 'notes': notes}

def check_relations(out, e, tax, text):
    """A relations review's answer checked against the entry, the taxonomy and the text. Returns the
    judgements as checked, the further uses, and the change they make, in the shape check() returns.
    Every carried and every rejected tag must be judged once; one left unjudged changes nothing and
    leaves a note. Notes starting 'flag: ' are for the person deciding and are listed in the report."""
    notes = []; body = tagger.quotable(text); before = list(e['tags']); reasons = e['reasons']
    rejected = dict(rejected_of(e, tax))
    earlier = {t for rv in (e.get('tagged') or {}).get('reviews', []) for t in rv['removed']}
    judged = {}
    for j in out['judgements']:
        t = j['id'] if j['id'] in tax.by_id else tax.lookup(j['id'])
        if t not in before and t not in rejected:
            notes.append(f"judged {j['id']!r}, which is neither carried nor rejected"); continue
        if t in judged: notes.append(f'{t} judged more than once; the first judgement stands'); continue
        judged[t] = dict(j, id=t, was='carried' if t in before else 'rejected')
    unjudged = [t for t in before + list(rejected) if t not in judged]
    if unjudged: notes.append(f"flag: not judged: {', '.join(unjudged)}")
    remove = []; add = []
    for t in before:
        j = judged.get(t)
        if not j or j['relation'] not in DROP: continue
        if reasons.get(t, {}).get('role') == 'hand': notes.append(f'{t} is a hand assignment (assignments.yaml); not removed'); continue
        remove.append({'id': t, 'relation': j['relation'], 'why': j['why']})
    for t in rejected:
        j = judged.get(t)
        if not j or j['relation'] != 'about': continue
        if t in earlier: notes.append(f'{t} was removed by an earlier review; not added again'); continue
        if not tagger.quote_found(j['quote'], body): notes.append(f'flag: {t}: {tagger.QUOTE_NOTE}')
        add.append({'id': t, 'role': j['role'] or 'secondary', 'quote': j['quote'], 'section': j['section'], 'why': j['why']})
    if before and len(remove) == len(before) and not add:            # a review does not empty an RFC; a person decides
        rank = lambda x: (reasons.get(x['id'], {}).get('role') != 'primary', DROP.index(x['relation']))
        kept = min(remove, key=rank); remove.remove(kept)
        notes.append(f"flag: every tag judged {'/'.join(DROP)}; {kept['id']} kept so that a tag remains")
    for x in remove:
        if reasons.get(x['id'], {}).get('role') == 'primary': notes.append(f"flag: removes {x['id']}, the tagger's primary tag")
    gone = {x['id'] for x in remove}
    after = [t for t in before if t not in gone] + [x['id'] for x in add]
    if after and not tax.two_axis(after)[1]: notes.append('no topic would remain (R8)')
    uses_also = []
    for u in out['uses_also']:
        t = u['id'] if u['id'] in tax.by_id else tax.lookup(u['id'])
        if not t: notes.append(f"uses_also: {u['id']!r} is not a tag"); continue
        if t in judged or t in before or t in rejected or any(x['id'] == t for x in uses_also): continue
        if tax.kind[t] != 'technology': notes.append(f'uses_also: {t} is a topic, not a technology'); continue
        if len(uses_also) == USES_ALSO_MAX: notes.append(f'uses_also: more than {USES_ALSO_MAX}; the rest dropped'); break
        if not tagger.quote_found(u['quote'], body): notes.append(f'uses_also: {t}: {tagger.QUOTE_NOTE}')
        uses_also.append(dict(u, id=t))
    changed = after != before
    if (out['verdict'] == 'change') != changed: notes.append(f"verdict {out['verdict']!r} but the judgements {'change' if changed else 'change nothing'}")
    return {'verdict': 'change' if changed else 'keep', 'why': out['why'], 'before': before, 'after': after,
            'remove': remove, 'add': add, 'judgements': [judged[t] for t in before + list(rejected) if t in judged],
            'uses_also': uses_also, 'notes': notes}

# ---- commands -----------------------------------------------------------------
def cmd_new(a):
    date = datetime.date.today().isoformat(); rid = f'{date}-{a.slug}'; d = ROOT / rid
    if d.exists(): sys.exit(f'review: {d} exists')
    d.mkdir(parents=True); (d / 'review.yaml').write_text((RULE_TEMPLATE if a.rule else RELATIONS_TEMPLATE if a.relations else TEMPLATE).format(id=rid, date=date, by=a.by))
    print(f'review: wrote {d}/review.yaml; fill it in, then: python3 review.py run {rid}')

def cmd_scope(a):
    d = locate(a.review); r = load(d); tax, rfcs, out = context()
    if is_rule(r): check_rule_tags(r, tax)
    ids = in_scope(r, tax, out)
    for k in ids: print(f"{k:8} {out[k]['year']}  {out[k]['title'][:60]:60}  {', '.join(out[k]['tags'])}")
    print(f'{len(ids)} RFCs in scope')

def cmd_run(a):
    d = locate(a.review); r = load(d)
    if state(d) == 'applied': sys.exit(f'review: {r["id"]} has been applied; revert it before running it again')
    tax, rfcs, out = context()
    if is_rule(r): check_rule_tags(r, tax)
    ids = in_scope(r, tax, out)
    if a.only: ids = [k for k in ids if k in a.only]
    ihash = instructions_hash(r)
    res_path = d / 'results.json'
    prev = json.load(open(res_path)) if res_path.exists() else None
    if prev and prev['instructions_hash'] != ihash:
        old = d / f"results-{prev['instructions_hash']}.json"; res_path.rename(old)
        print(f'review: instructions changed since the last run; earlier results kept as {old}'); prev = None
    if is_rule(r): return run_rule(d, r, tax, rfcs, out, ids, ihash, prev)
    model = r.get('model') or tagger.MODEL; effort = r.get('effort') or tagger.EFFORT
    p = prompt(r, tax); phash = hashlib.sha256(p.encode()).hexdigest()[:12]
    rel = is_relations(r); schema = SCHEMA_RELATIONS if rel else SCHEMA
    results = prev['rfcs'] if prev and prev['prompt_hash'] == phash else {}
    base = prev.get('cost', 0) if results and any('cost' not in v for v in results.values()) else 0.0
    cache = tagger.CACHE / f"review-{r['id']}"; cache.mkdir(parents=True, exist_ok=True)
    for k in ids:                       # answers saved by a run that stopped before writing results.json
        f = cache / f'{k}.json'
        if k not in results and f.exists():
            rec = json.loads(f.read_text())
            if rec.pop('prompt_hash', None) == phash: results[k] = rec
    todo = [k for k in ids if k not in results]
    if a.limit: todo = todo[:a.limit]
    pf = tagger.CACHE / f'review-prompt-{phash}.txt'; pf.write_text(p)
    print(f'review: {r["id"]}: {len(ids)} RFCs in scope, {len(ids) - len([k for k in ids if k not in results])} answered, '
          f'{len(todo)} to ask {model} about, {a.jobs} at a time', flush=True)
    stop = threading.Event()

    def work(k):
        if stop.is_set(): return k, None, 0
        text, _ = tagger.rfc_text(a.corpus, k)
        if text is None: return k, 'no text in the corpus', 0
        msg = message(k, rfcs.get(k, {}), out[k], tax, text, rejected=rel)
        for attempt in range(3):
            try:
                o, used, c = tagger.ask(pf, msg, model, schema=schema, effort=effort); break
            except tagger.ModelError as e:
                err = e
                if stop.is_set(): return k, None, 0
                time.sleep(20 * (attempt + 1))
        else:
            return k, err, 0
        res = check_relations(o, out[k], tax, text) if rel else check(o, list(out[k]['tags']), tax, text, out[k]['reasons'],
                                                                      {t for rv in (out[k].get('tagged') or {}).get('reviews', []) for t in rv['removed']})
        return k, dict(res, title=out[k]['title'], year=out[k]['year'], model=used, cost=round(c, 4)), c
    failed = []; streak = 0; asked = 0
    with concurrent.futures.ThreadPoolExecutor(a.jobs) as ex:
        for k, res, c in ex.map(work, todo):
            if res is None: continue
            if isinstance(res, str): failed.append(k); print(f'  {k}: {res}', flush=True); continue
            if isinstance(res, tagger.ModelError):
                failed.append(k); streak += 1; print(f'  {k}: failed: {res}', flush=True)
                if streak >= 5 and not stop.is_set():
                    stop.set(); print('review: five failures in a row; stopping. Answers so far are kept; run again to resume.', flush=True)
                continue
            streak = 0; asked += 1; results[k] = res
            (cache / f'{k}.json').write_text(json.dumps(dict(res, prompt_hash=phash), ensure_ascii=False))
            print(f"  {k}: {res['verdict']}" + (f"  {res['before']} -> {res['after']}" if res['verdict'] == 'change' else ''), flush=True)
    rs = {k: results[k] for k in ids if k in results}
    cost = base + sum(v.get('cost', 0) for v in rs.values())
    doc = {'review': r['id'], 'date': datetime.date.today().isoformat(), **({'method': 'relations'} if rel else {}),
           'model': model, 'effort': effort,
           'instructions_hash': ihash, 'prompt_hash': phash, 'index_rfcs': len(rfcs), 'cost': round(cost, 2),
           'scope': ids, 'failed': failed, 'rfcs': rs}
    res_path.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + '\n')
    write_report(d)
    n = sum(1 for v in rs.values() if v['verdict'] == 'change'); left = len(ids) - len(rs)
    print(f'review: asked about {asked} this run; {len(rs)} of {len(ids)} reviewed, {n} with proposed changes, {len(failed)} failed; '
          f'reported cost ${cost:.2f} in all. ' + (f'{left} not yet answered: run again to continue.' if left else
          f'Read {d}/report.md' + (' and changes.md' if rel else '') + ', then apply or decline.'))

def run_rule(d, r, tax, rfcs, out, ids, ihash, prev):
    """run for a rule review: the rule applied to each RFC in scope as it stands now. No model, no corpus text."""
    rule = rule_of(r)
    print(f'review: {r["id"]}: {len(ids)} RFCs in scope; applying the rule {rule_text(rule)} (no model)', flush=True)
    results = {}
    for k in ids:
        results[k] = dict(by_rule(rule, out[k], tax), title=out[k]['title'], year=out[k]['year'], model=None)
        v = results[k]
        if v['verdict'] == 'change': print(f"  {k}: change  {v['before']} -> {v['after']}" + ''.join(f'  [{n}]' for n in v['notes']), flush=True)
    doc = {'review': r['id'], 'date': datetime.date.today().isoformat(), 'method': 'rule', 'rule': rule, 'model': None, 'effort': None,
           'instructions_hash': ihash, 'prompt_hash': None, 'index_rfcs': len(rfcs), 'cost': 0,
           'scope': ids, 'failed': [], 'rfcs': results}
    (d / 'results.json').write_text(json.dumps(doc, indent=1, ensure_ascii=False) + '\n')
    write_report(d)
    n = sum(1 for v in results.values() if v['verdict'] == 'change')
    print(f'review: {len(results)} RFCs in scope, {n} changed by the rule. Read {d}/report.md, then apply or decline.')

def scope_text(scope):
    return '; '.join(f"{k}: {', '.join(map(str, v)) if isinstance(v, list) else v}" for k, v in scope.items() if v)

def decision_lines(d):
    return [f"- {e['date']} **{e['action']}** by {e['by']}" + (f" ({', '.join(e['relations'])})" if e.get('relations') else '')
            + (f": {len(e['rfcs'])} RFCs" if e.get('relations') else f": {', '.join(e['rfcs'])}" if e.get('rfcs') else '')
            + (f"; uses recorded for {e['uses_rfcs']}" if e.get('uses_rfcs') else '')
            + (f" (not applied: {len(e['excluded'])} RFCs)" if e.get('relations') and e.get('excluded') else f" (not applied: {', '.join(e['excluded'])})" if e.get('excluded') else '')
            + (f". {e['note']}" if e.get('note') else '')
            for e in decision(d)] or ['Not yet decided.']

def write_report(d):
    r = load(d); res = json.load(open(d / 'results.json')); rs = res['rfcs']
    if res.get('method') == 'relations': return write_relations_report(d, r, res)
    ch = {k: v for k, v in rs.items() if v['verdict'] == 'change'}; keep = {k: v for k, v in rs.items() if v['verdict'] == 'keep'}
    q = lambda s: '\n'.join('> ' + l for l in s.strip().split('\n'))
    rule = res.get('rule') if res.get('method') == 'rule' else None
    run = (f"Run {res['date']} by rule, with no model; instructions and rule {res['instructions_hash']}; "
           f"index of {res['index_rfcs']} RFCs." if rule is not None else
           f"Run {res['date']} with {res['model']} ({res['effort']} effort), "
           f"one fresh context per RFC; instructions {res['instructions_hash']}, prompt {res['prompt_hash']}; "
           f"index of {res['index_rfcs']} RFCs; reported cost ${res['cost']:.2f}.")
    L = [f"# Review {r['id']}: {r['title']}", '',
         f"Opened {r.get('opened')} by {r.get('by')}. " + run, '',
         f"**Status: {state(d)}.** {len(rs)} RFCs reviewed: {len(ch)} with proposed changes, {len(keep)} kept"
         + (f", {len(res['failed'])} failed ({' '.join(res['failed'])})" if res['failed'] else '') + '.', '',
         '## Feedback', '', q(r['feedback']), '', '## Instructions', '', q(r['instructions']), '']
    if rule is not None:
        L += ['## Rule', '', *[f"- {k}: {', '.join(v)}" for k, v in rule.items()], '',
              'A rule removes tags and never adds one.', '']
    L += ['## Scope', '', scope_text(r['scope']), '',
          '## Proposed changes', '']
    flagged = [k for k, v in ch.items() if any(n.startswith('flag: ') for n in v['notes'])]
    if flagged: L += [f"Flagged for a closer look (the tagger's primary tag removed): {', '.join(flagged)}.", '']
    if not ch: L.append('None.')
    for k, v in ch.items():
        L += [f"### {k} ({v['year']}) {v['title']}", '', f"Before: {', '.join(v['before']) or '(none)'}  ",
              f"After: {', '.join(v['after']) or '(none)'}", '', v['why'], '']
        L += [f"- remove **{x['id']}**: {x['why']}" for x in v['remove']]
        L += [f"- add **{x['id']}** ({x['role']}): {x['why']} Quote ({x['section']}): \"{x['quote']}\"" for x in v['add']]
        L += [f"- note: {n}" for n in v['notes']] + ['']
    L += ['## Kept', '', '| RFC | Year | Tags | Why |', '|---|---|---|---|']
    L += [f"| {k} | {v['year']} | {', '.join(v['before'])} | {v['why'].replace('|', '/')}" + (' Notes: ' + '; '.join(v['notes']) if v['notes'] else '') + ' |'
          for k, v in keep.items()]
    L += ['', '## Decision', ''] + decision_lines(d)
    (d / 'report.md').write_text('\n'.join(L) + '\n')

def write_relations_report(d, r, res):
    """A relations review's report.md, a summary, and changes.md, every proposed change."""
    rs = res['rfcs']; ch = {k: v for k, v in rs.items() if v['verdict'] == 'change'}
    q = lambda s: '\n'.join('> ' + l for l in s.strip().split('\n'))
    rel = collections.Counter((j['was'], j['relation']) for v in rs.values() for j in v['judgements'])
    pct = lambda n, t: f'{n} ({100 * n / t:.1f}%)' if t else '0'
    nc, nr = (sum(n for (w, _), n in rel.items() if w == x) for x in ('carried', 'rejected'))
    top = lambda c, n=25: ', '.join(f'{t} {k}' for t, k in c.most_common(n)) or 'none'
    removed = {x: collections.Counter(y['id'] for v in rs.values() for y in v['remove'] if y['relation'] in x)
               for x in (('uses',), ('mentions', 'wrong-meaning'))}
    added = collections.Counter(y['id'] for v in rs.values() for y in v['add'])
    uses = collections.Counter([j['id'] for v in rs.values() for j in v['judgements'] if j['relation'] == 'uses']
                               + [u['id'] for v in rs.values() for u in v.get('uses_also', [])])
    flags = collections.defaultdict(list)
    for k, v in rs.items():
        for n in v['notes']:
            if n.startswith('flag: '):
                kind = ('primary tag removed' if 'primary tag' in n else 'a tag kept so that one remains' if 'so that a tag remains' in n
                        else 'tag added on a possible quote error' if tagger.QUOTE_NOTE in n else 'tags not judged' if 'not judged' in n else 'other')
                if k not in flags[kind]: flags[kind].append(k)
    lose = sum(1 for v in ch.values() if v['remove']); gain = sum(1 for v in ch.values() if v['add'])
    so = second_opinions(d)
    op = lambda k, t: so.get(k, {}).get('decisions', {}).get(t) if so.get(k, {}).get('removed') == [x['id'] for x in rs[k]['remove']] else None
    checked = [(k, x) for k, v in rs.items() for x in v['remove'] if op(k, x['id'])]
    held = [(k, x) for k, x in checked if op(k, x['id'])['decision'] == 'keep']
    by = lambda xs, rel: sum(1 for _, x in xs if x['relation'] in rel)
    L = [f"# Review {r['id']}: {r['title']}", '',
         f"Opened {r.get('opened')} by {r.get('by')}. Relations review run {res['date']} with {res['model']} ({res['effort']} effort), "
         f"one fresh context per RFC; instructions {res['instructions_hash']}, prompt {res['prompt_hash']}; "
         f"index of {res['index_rfcs']} RFCs; reported cost ${res['cost']:.2f}.", '',
         f"**Status: {state(d)}.** {len(rs)} of {len(res['scope'])} RFCs in scope reviewed"
         + (f", {len(res['failed'])} failed in the last run" if res['failed'] else '') + f": {pct(len(ch), len(rs))} with proposed changes, "
         f"{pct(lose, len(rs))} losing a tag and {pct(gain, len(rs))} gaining one. Every change is in changes.md.", '',
         '## Relations', '', '| Relation | Carried tags | Rejected tags |', '|---|---|---|',
         *[f"| {x} | {pct(rel[('carried', x)], nc)} | {pct(rel[('rejected', x)], nr)} |" for x in RELATIONS],
         f"| all | {nc} | {nr} |", '',
         'A carried tag judged uses, mentions or wrong-meaning is removed; a rejected tag judged about is added.', '',
         '## Most often changed', '',
         f"- Removed as uses ({sum(removed[('uses',)].values())}): {top(removed[('uses',)])}.",
         f"- Removed as mentions or wrong-meaning ({sum(removed[('mentions', 'wrong-meaning')].values())}): {top(removed[('mentions', 'wrong-meaning')])}.",
         f"- Added ({sum(added.values())}): {top(added)}.",
         f"- Uses recorded (uses judgements and further uses, {sum(uses.values())}): {top(uses)}.", '',
         '## Second opinion', '']
    if not so: L += ['Not run (review.py verify).', '']
    else:
        L += [f"{len(checked)} of {sum(len(v['remove']) for v in rs.values())} proposed removals have a second opinion: "
              f"{len(checked) - len(held)} agreed, {len(held)} would be kept "
              f"(uses {by(held, ('uses',))} of {by(checked, ('uses',))}; mentions or wrong-meaning "
              f"{by(held, ('mentions', 'wrong-meaning'))} of {by(checked, ('mentions', 'wrong-meaning'))}). "
              "A removal the second opinion would keep is marked in changes.md.", '',
              f"- Kept by the second opinion, by tag: {top(collections.Counter(x['id'] for _, x in held))}.", '']
    sup = superseded(r['id']) & set(rs); eff = effective(d, res)
    er = collections.Counter(x['relation'] for v in eff.values() for x in v['remove'])
    L += ['## If applied', '',
          f"Applying every relation (only removals the second opinion agreed with"
          + (f"; not the {len(sup)} RFCs a later review supersedes" if sup else '') + f"): "
          f"{sum(er.values())} tags removed from {sum(1 for v in eff.values() if v['remove'])} RFCs "
          f"(uses {er['uses']}, mentions {er['mentions']}, wrong-meaning {er['wrong-meaning']}); "
          f"{sum(len(v['add']) for v in eff.values())} tags added to {sum(1 for v in eff.values() if v['add'])} RFCs; "
          f"uses recorded for {sum(1 for v in eff.values() if v['uses'])} RFCs (not {', '.join(USES_LEFT_OUT)}). "
          "apply --relations takes one set of relations at a time.", '']
    L += ['## Flagged for a closer look', '']
    L += [f"- {kind} ({len(ks)}): {', '.join(ks)}" for kind, ks in sorted(flags.items())] or ['None.']
    L += ['', '## Feedback', '', q(r['feedback']), '', '## Instructions', '', q(r['instructions']), '',
          '## Scope', '', scope_text(r['scope']), '', '## Decision', ''] + decision_lines(d)
    (d / 'report.md').write_text('\n'.join(L) + '\n')
    C = [f"# Review {r['id']}: proposed changes", '', f"{len(ch)} RFCs, from results.json of {res['date']}. "
         "Each: the tags before and after, the reviewer's reasoning, and each tag removed (with its relation) or added (with its quote).", '']
    for k, v in ch.items():
        C += [f"## {k} ({v['year']}) {v['title']}", '', f"{', '.join(v['before']) or '(none)'} → {', '.join(v['after']) or '(none)'}", '', v['why'], '']
        if k in sup: C += ['Superseded by a later review: not applied from this one.', '']
        for x in v['remove']:
            o = op(k, x['id'])
            C.append(f"- remove **{x['id']}** ({x['relation']}): {x['why']}"
                     + (f" Second opinion: **{'agrees' if o['decision'] == 'remove' else 'keep'}**. {o['why']}" if o else ''))
        C += [f"- add **{x['id']}** ({x['role']}): {x['why']} Quote ({x['section']}): \"{x['quote']}\"" for x in v['add']]
        C += [f"- note: {n}" for n in v['notes']] + ['']
    (d / 'changes.md').write_text('\n'.join(C) + '\n')

def verify_message(rid, rfc, e, v, tax, text):
    """What the second reviewer is given about one RFC: its tags, the removals proposed, the text."""
    lines = []
    for t in e['tags']:
        why = e['reasons'].get(t, {})
        lines.append(f"- {t}  (path: {' > '.join(tax.path[t])}; {why.get('role', '')})\n  tagger's reasoning: {why.get('why', '')}")
    rm = [f"- {x['id']}  (judged {x['relation']})\n  first reviewer's reason: {x['why']}" for x in v['remove']]
    return (f"Document: {rid}\nTitle: {rfc.get('title')}\nPublished: {rfc.get('year')} {rfc.get('month') or ''}\n"
            f"Stream: {rfc.get('stream')}\nWorking group: {rfc.get('wg')}\nStatus: {rfc.get('status')}\n"
            f"Summary (tagger's): {e.get('summary')}\n\n===== CURRENT TAGS =====\n" + '\n'.join(lines) + '\n'
            f"\n===== REMOVALS PROPOSED =====\n" + '\n'.join(rm) + f"\n\n===== FULL TEXT =====\n{text}")

def second_opinions(d):
    """verify.json's decisions, per RFC: {tag: {'decision', 'why'}}, for the removals they were made on."""
    p = d / 'verify.json'
    return json.load(open(p))['rfcs'] if p.exists() else {}

def cmd_verify(a):
    """A second opinion on every removal a relations review proposes: one fresh context per RFC that
    loses a tag, asked whether each removal should stand. A removal the second opinion would keep is
    marked in the report and changes.md. Answers are saved as they arrive, as for run."""
    d = locate(a.review); r = load(d)
    if not is_relations(r): sys.exit('review: verify is for relations reviews')
    res = json.load(open(d / 'results.json')); tax, rfcs, out = context()
    model = r.get('model') or tagger.MODEL; effort = r.get('effort') or tagger.EFFORT
    p = (open(GENERIC_VERIFY).read() + f"\n\n# The review the removals came from: {r['title']}\n\n## Its feedback\n\n{r['feedback'].strip()}\n\n"
         f"## Its instructions\n\n{r['instructions'].strip()}\n\n# Taxonomy\n\n" + tagger.taxonomy_tree(tax))
    phash = hashlib.sha256(p.encode()).hexdigest()[:12]
    pf = tagger.CACHE / f'verify-prompt-{phash}.txt'; pf.write_text(p)
    cache = tagger.CACHE / f"review-{r['id']}-verify"; cache.mkdir(parents=True, exist_ok=True)
    ids = [k for k, v in res['rfcs'].items() if v['remove'] and (not a.only or k in a.only)]
    done = {}
    for k in ids:
        f = cache / f'{k}.json'
        if f.exists():
            rec = json.loads(f.read_text())
            if rec['prompt_hash'] == phash and rec['removed'] == [x['id'] for x in res['rfcs'][k]['remove']]: done[k] = rec
    todo = [k for k in ids if k not in done]
    if a.limit: todo = todo[:a.limit]
    print(f"review: {r['id']}: {len(ids)} RFCs with removals, {len(done)} with a second opinion, {len(todo)} to ask {model} about", flush=True)
    stop = threading.Event()

    def work(k):
        if stop.is_set(): return k, None
        v = res['rfcs'][k]; text, _ = tagger.rfc_text(a.corpus, k)
        if text is None: return k, 'no text in the corpus'
        msg = verify_message(k, rfcs.get(k, {}), out[k], v, tax, text)
        for attempt in range(3):
            try:
                o, used, c = tagger.ask(pf, msg, model, schema=SCHEMA_VERIFY, effort=effort); break
            except tagger.ModelError as e:
                err = e
                if stop.is_set(): return k, None
                time.sleep(20 * (attempt + 1))
        else:
            return k, err
        removed = [x['id'] for x in v['remove']]; dec = {}; notes = []
        for x in o['decisions']:
            t = x['id'] if x['id'] in removed else tax.lookup(x['id'])
            if t in removed and t not in dec: dec[t] = {'decision': x['decision'], 'why': x['why']}
        for t in removed:
            if t not in dec: dec[t] = {'decision': 'keep', 'why': 'No second opinion given; kept.'}; notes.append(f'{t}: not decided')
        return k, {'prompt_hash': phash, 'removed': removed, 'decisions': dec, 'notes': notes, 'model': used, 'cost': round(c, 4)}
    streak = 0; failed = []
    with concurrent.futures.ThreadPoolExecutor(a.jobs) as ex:
        for k, rec in ex.map(work, todo):
            if rec is None: continue
            if isinstance(rec, str): failed.append(k); print(f'  {k}: {rec}', flush=True); continue
            if isinstance(rec, tagger.ModelError):
                failed.append(k); streak += 1; print(f'  {k}: failed: {rec}', flush=True)
                if streak >= 5 and not stop.is_set():
                    stop.set(); print('review: five failures in a row; stopping. Answers so far are kept; run again to resume.', flush=True)
                continue
            streak = 0; done[k] = rec; (cache / f'{k}.json').write_text(json.dumps(rec, ensure_ascii=False))
            kept = [t for t, x in rec['decisions'].items() if x['decision'] == 'keep']
            print(f"  {k}: " + (f"keeps {', '.join(kept)}" if kept else 'agrees'), flush=True)
    rs = {k: done[k] for k in ids if k in done}
    doc = {'review': r['id'], 'date': datetime.date.today().isoformat(), 'model': model, 'effort': effort, 'prompt_hash': phash,
           'results_date': res['date'], 'cost': round(sum(v['cost'] for v in rs.values()), 2), 'failed': failed, 'rfcs': rs}
    (d / 'verify.json').write_text(json.dumps(doc, indent=1, ensure_ascii=False) + '\n')
    write_report(d)
    n = sum(len(v['removed']) for v in rs.values()); kept = sum(1 for v in rs.values() for x in v['decisions'].values() if x['decision'] == 'keep')
    print(f"review: second opinions on {len(rs)} of {len(ids)} RFCs with removals: {n - kept} of {n} removals agreed, {kept} kept; "
          f"{len(failed)} failed; reported cost ${doc['cost']:.2f}" + (f'; {len(ids) - len(rs)} not yet asked: run again to continue.' if len(ids) > len(rs) else '.'))

def cmd_report(a):
    write_report(locate(a.review))

def superseding(rid, as_of=None):
    """The reviews in force that name rid under supersedes: not declined or reverted. With as_of (a
    date), as an apply made that day is taken to have seen them: those opened by then and not declined
    or reverted before that day (the record has dates, not times, so a same-day decline is not seen)."""
    ids = []
    for d in sorted(ROOT.iterdir()):
        if not (d / 'review.yaml').exists() or d.name == rid: continue
        ev = [e for e in decision(d) if not as_of or str(e['date']) < str(as_of)]
        r = yaml.safe_load(open(d / 'review.yaml')) or {}
        if (rid in (r.get('supersedes') or []) and (ev[-1]['action'] if ev else 'open') not in ('declined', 'reverted')
                and not (as_of and str(r.get('opened')) > str(as_of))): ids.append(d.name)
    return ids

def superseded(rid, as_of=None, by=None):
    """The RFCs whose results in review rid are replaced by a later relations review that names rid
    under supersedes: the later review's scope. Applying rid leaves them out, unless the later review
    has been declined or reverted, when it replaces nothing. by: the superseding reviews an apply
    recorded (superseded_by); without it, those in force now, or on the day as_of."""
    ids = set()
    for name in (superseding(rid, as_of) if by is None else by):
        d = ROOT / name; r = yaml.safe_load(open(d / 'review.yaml')) or {}
        ids |= set(json.load(open(d / 'results.json'))['scope'] if (d / 'results.json').exists() else in_scope_ids(r))
    return ids

def in_scope_ids(r):
    return set((r.get('scope') or {}).get('rfcs') or [])

def effective(d, res, relations=APPLY_RELATIONS, as_of=None, by=None):
    """A relations review's changes as they would be applied, per RFC: the removals of the chosen
    relations that the second opinion agreed with, the additions if about is chosen, and the uses
    to record if uses is chosen. RFCs a later review supersedes (opened by as_of, if given) are left
    out; so are RFCs with nothing."""
    so = second_opinions(d); sup = superseded(res['review'], as_of, by); eff = {}
    for k, v in res['rfcs'].items():
        if k in sup: continue
        o = so.get(k); valid = bool(o) and o['removed'] == [x['id'] for x in v['remove']]
        agreed = [x for x in v['remove'] if valid and o['decisions'][x['id']]['decision'] == 'remove']
        rm = [x for x in agreed if x['relation'] in relations]
        add = list(v['add']) if 'about' in relations else []
        uses = []
        if 'uses' in relations:
            gone = {x['id'] for x in agreed}
            uses = [{'id': j['id'], 'why': j['why']} for j in v['judgements']
                    if j['relation'] == 'uses' and (j['was'] == 'rejected' or j['id'] in gone)]
            uses += [{'id': u['id'], 'why': u['why'], 'quote': u['quote']} for u in v.get('uses_also', [])]
            uses = [dict(u, review=res['review']) for u in uses if u['id'] not in USES_LEFT_OUT]
        if rm or add or uses: eff[k] = {'remove': rm, 'add': add, 'uses': uses, 'before': v['before'], 'why': v['why']}
    return eff

def applied_relations(d):
    """The relations already applied from a relations review, since it was last reverted."""
    done = set()
    for e in decision(d):
        if e['action'] == 'applied': done |= set(e.get('relations') or [])
        elif e['action'] == 'reverted': done = set()
    return done

def before_of(v, rec, rid):
    """The tags an RFC must carry for review rid's change v to apply: those the review saw, as the
    review's earlier parts (a relations review applied in parts) left them."""
    expect = list(v['before'])
    for x in (rec or {'meta': {}})['meta'].get('reviews', []):
        if x['id'] == rid: expect = [t for t in expect if t not in x['removed']] + [t for t in x['added'] if t not in expect]
    return expect

def amend(rec, rid, v, date, by, rels=None):
    """Review rid's change v made to one model result rec, as apply makes it and audit replays it: the
    tags removed leave (their reasoning kept with the review's), the tags added carry the review's id,
    tagged.reviews gains an entry (one per part, with its relations, for a relations review), and the
    uses v records replace any this review recorded before. Returns (tags changed, uses recorded)."""
    drop = {x['id'] for x in v['remove']}
    if drop or v['add']:
        order = [t['id'] for t in rec['tags']]
        why = lambda x: f"{x['relation']}: {x['why']}" if rels is not None else x['why']
        removed = {t['id']: dict(tagger.fields(t), review_why=next(why(x) for x in v['remove'] if x['id'] == t['id']))
                   for t in rec['tags'] if t['id'] in drop}
        rec['tags'] = [t for t in rec['tags'] if t['id'] not in drop]
        rec['tags'] += [{'id': x['id'], 'role': x['role'], 'why': x['why'], 'quote': x['quote'], 'section': x['section'],
                         tagger.REVIEW_FIELD: rid} for x in v['add']]
        rec['meta'].setdefault('reviews', []).append({'id': rid, 'date': date, 'by': by, 'why': v['why'],
                                                     **({'relations': list(rels)} if rels is not None else {}),
                                                     'added': [x['id'] for x in v['add']], 'removed': removed, 'order': order})
    if v.get('uses'):
        rec['meta']['uses'] = [u for u in rec['meta'].get('uses', []) if u.get('review') != rid] + v['uses']
    return bool(drop or v['add']), bool(v.get('uses'))

def undo(rec):
    """The model's own tags before any review changed them, from what each review recorded (as revert
    restores them)."""
    tags = [dict(t) for t in rec['tags']]
    for x in reversed(rec['meta'].get('reviews', [])):
        tags = [t for t in tags if not (t.get(tagger.REVIEW_FIELD) == x['id'] and t['id'] in x['added'])]
        tags += [dict(id=t, **{f: y[f] for f in tagger.MODEL_FIELDS + (tagger.REVIEW_FIELD,) if f in y}) for t, y in x['removed'].items()]
        tags.sort(key=lambda t: x['order'].index(t['id']) if t['id'] in x['order'] else len(x['order']))
    return tags

def audit(tax, out, root=ROOT):
    """The review record checked against reviews/, for tagger.py --check. Every change rfc-tags.json
    records from a review must be what applying that review gives now: its results.json (verify.json
    and supersedes, through effective()) under the parts decision.yaml has applied and not reverted,
    replayed with amend() from the model's own result (undo()) in the order the entry records, each
    part on the tags the review saw (before_of()); and every RFC decision.yaml has applied must carry
    it. A review that supersedes an applied one counts from the day it was opened. The model's own
    fields are not checked: nothing outside rfc-tags.json records them. Returns
    the problems as [(review id, RFC or None, what)]; reads only, writes nothing."""
    probs = []; exp = collections.defaultdict(list); names = set()
    for d in sorted(p for p in root.iterdir() if (p / 'review.yaml').exists()):
        rid = d.name; names.add(rid)
        try:
            parts = []
            for e in decision(d):
                if e['action'] == 'applied': parts.append(e)
                elif e['action'] == 'reverted': parts = []
            if not parts: continue
            r = yaml.safe_load(open(d / 'review.yaml')); res = json.load(open(d / 'results.json'))
            if res['instructions_hash'] != instructions_hash(r): probs.append((rid, None, 'review.yaml changed after it was applied'))
            for i, e in enumerate(parts):
                skip = set(e.get('excluded') or [])
                if res.get('method') == 'relations':
                    eff = effective(d, res, e['relations'], e['date'], e.get('superseded_by')); ks = [k for k in eff if k not in skip]; rels = e['relations']
                    vs = {k: eff[k] for k in ks}
                    if set(e['rfcs']) != {k for k in ks if vs[k]['remove'] or vs[k]['add']}:
                        probs.append((rid, None, f"decision.yaml part {i + 1} lists RFCs that are not those applying it changes"))
                    if e.get('uses_rfcs', 0) != sum(1 for k in ks if vs[k]['uses']):
                        probs.append((rid, None, f"decision.yaml part {i + 1}: uses_rfcs is not the number of RFCs whose uses it records"))
                else:
                    ch = {k for k, v in res['rfcs'].items() if v['verdict'] == 'change'}; rels = None
                    if not set(e['rfcs']) <= ch or set(e['rfcs']) | skip != ch:
                        probs.append((rid, None, 'decision.yaml lists RFCs that are not those the review proposed changing'))
                    vs = {k: res['rfcs'][k] for k in e['rfcs'] if k in ch}
                for k, v in vs.items(): exp[k].append((rid, i, v, e['date'], e['by'], rels))
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as x:
            probs.append((rid, None, f'cannot be read ({type(x).__name__}: {x})'))
    carried = lambda k, tags: ([t for t in tags if t in tax.by_id and t not in (tax.overrides.get(k, {}).get('remove') or [])]
                               + [t for t in tax.overrides.get(k, {}).get('add') or [] if t not in tags])   # as tagger.build gives them
    for k, e in out.items():
        rec = tagger.from_entry(e); want = exp.get(k, [])
        if not rec:
            for rid in dict.fromkeys(p[0] for p in want): probs.append((rid, k, 'applied, but the RFC has no model result'))
            continue
        got = rec['meta'].get('reviews', []); uses = rec['meta'].get('uses', [])
        last = got[-1].get('id', '?') if got and isinstance(got[-1], dict) else '?'
        if not (got or uses or want or any(tagger.REVIEW_FIELD in t for t in rec['tags'])): continue
        try:
            named = ({x['id'] for x in got} | {u.get('review') for u in uses} | {t[tagger.REVIEW_FIELD] for t in rec['tags'] if tagger.REVIEW_FIELD in t}
                     | {y[tagger.REVIEW_FIELD] for x in got for y in x['removed'].values() if tagger.REVIEW_FIELD in y})
            for rid in sorted(named - names, key=str): probs.append((rid, k, 'named, but there is no such review in reviews/'))
            tags = undo(rec)
            odd = [t for t in tags if tagger.REVIEW_FIELD in t]
            if odd: probs.append((odd[0][tagger.REVIEW_FIELD], k, f"{odd[0]['id']} names the review, but no change it records added the tag")); continue
            pending = [p for p in want if p[2]['remove'] or p[2]['add']]; seq = []
            for x in got:                     # the recorded parts, matched in order to the parts decision.yaml applies
                p = next((p for p in pending if p[0] == x['id']), None)
                if not p or p[5] != x.get('relations'):
                    probs.append((x['id'], k, 'records a change that decision.yaml does not apply' + (f" ({', '.join(x.get('relations') or [])})" if x.get('relations') else ''))); break
                pending.remove(p); seq.append(p)
            else:
                for p in pending: probs.append((p[0], k, 'applied in decision.yaml, but the RFC does not record it' + (f" ({', '.join(p[5])})" if p[5] else '')))
            if len(seq) < len(got) or pending: continue
            sim = {'tags': tags, 'meta': {}}; seen = [carried(k, [t['id'] for t in tags])]
            for rid, i, v, date, by, rels in seq:
                saw = [t for t in before_of(v, sim, rid) if t in tax.by_id]
                if seen[-1] != saw:
                    probs.append((rid, k, f'tags before it were {seen[-1]}, not {saw} as the review saw')); break
                amend(sim, rid, dict(v, uses=[]), date, by, rels); seen.append(carried(k, [t['id'] for t in sim['tags']]))
            else:
                for rid, i, v, date, by, rels in want:   # uses alone change no tags: they need only have applied at some point
                    if not (v['remove'] or v['add']) and not any(s == [t for t in before_of(v, sim, rid) if t in tax.by_id] for s in seen):
                        probs.append((rid, k, f'recorded uses, but the RFC never carried the tags the review saw ({v["before"]})'))
                differ = lambda x, y: ', '.join(f for f in dict.fromkeys([*x, *y]) if x.get(f) != y.get(f))
                a = [t['id'] for t in rec['tags']]; b = [t['id'] for t in sim['tags']]
                if a != b: probs.append((last, k, f'tags {a}, where the reviews give {b}'))
                else:
                    for x, y in zip(rec['tags'], sim['tags']):
                        if x != y: probs.append((x.get(tagger.REVIEW_FIELD) or last, k, f"{x['id']}: {differ(x, y)} not as the review gives")); break
                for x, y in zip(got, sim['meta'].get('reviews', [])):
                    if x != y: probs.append((x['id'], k, f'tagged.reviews: {differ(x, y)} not as the review gives')); break
            recorded = {}                    # uses: per review, as its last applied part recorded them; in the entry's order of reviews
            for rid, i, v, *_ in want:
                if v.get('uses'): recorded[rid] = v['uses']
            order = list(dict.fromkeys(u.get('review') for u in uses)); order += [r for r in recorded if r not in order]
            for rid in order:
                if [u for u in uses if u.get('review') == rid] != recorded.get(rid, []):
                    probs.append((rid, k, 'uses not as the review records them')); break
            else:
                if uses != [u for r in order for u in recorded.get(r, [])]: probs.append((order[0], k, "uses not grouped by review"))
        except (KeyError, TypeError, ValueError, AttributeError) as x:
            probs.append((last, k, f'review record malformed ({type(x).__name__}: {x})'))
    return probs

def apply_relations(a, d, r, res):
    """apply for a relations review: only the chosen relations, only removals the second opinion
    agreed with, and not the RFCs a later review supersedes. A review may be applied in parts, one
    set of relations at a time; each part checks that an RFC's tags are as the earlier parts left them."""
    rels = a.relations or sys.exit(f"review: a relations review is applied by relation: --relations, from {', '.join(APPLY_RELATIONS)}")
    bad = sorted(set(rels) - set(APPLY_RELATIONS))
    if bad: sys.exit(f"review: unknown relation(s) {bad}; choose from {', '.join(APPLY_RELATIONS)}")
    again = sorted(set(rels) & applied_relations(d))
    if again: sys.exit(f"review: {', '.join(again)} already applied from {r['id']}")
    if set(rels) - {'about'}:
        so = second_opinions(d)
        missing = [k for k, v in res['rfcs'].items() if v['remove'] and so.get(k, {}).get('removed') != [x['id'] for x in v['remove']]]
        if missing: sys.exit(f'review: {len(missing)} RFCs with removals have no second opinion ({" ".join(missing[:10])}{" ..." if len(missing) > 10 else ""}); run review.py verify first')
    eff = effective(d, res, rels)
    unknown = sorted((set(a.only or []) | set(a.excluded or [])) - set(res['rfcs']))
    if unknown: sys.exit(f'review: not reviewed in {r["id"]}: {unknown}')
    pick = [k for k in eff if (not a.only or k in a.only) and k not in (a.excluded or [])]
    tax, rfcs, out = context(); store = store_of(tax, rfcs, out)
    today = datetime.date.today().isoformat(); tagged = []; noted = []; skipped = []
    for k in pick:
        v = eff[k]; rec = store.get(k)
        expect = before_of(v, rec, r['id'])
        if not rec or out[k]['tags'] != expect:
            skipped.append(k); print(f"  {k}: tags changed since the review ran ({expect} -> now {out[k]['tags']}); not applied"); continue
        drop = {x['id'] for x in v['remove']}
        if drop - {t['id'] for t in rec['tags']}:
            skipped.append(k); print(f'  {k}: would remove a hand-assigned tag; change assignments.yaml instead'); continue
        changed, used = amend(rec, r['id'], v, today, a.by, rels)
        if changed: tagged.append(k); print(f"  {k}: {out[k]['tags']} -> {[t['id'] for t in rec['tags']]}")
        if used: noted.append(k)
    near = save(tax, rfcs, out, store, sorted(set(tagged) | set(noted), key=lambda k: int(k[3:])))
    record(d, {'action': 'applied', 'date': today, 'by': a.by, 'relations': list(rels), 'superseded_by': superseding(r['id']), 'rfcs': tagged,
               **({'uses_rfcs': len(noted)} if noted else {}), 'excluded': sorted(set(eff) - set(pick) | set(skipped), key=lambda k: int(k[3:])),
               **({'note': a.note} if a.note else {})})
    write_report(d)
    print(f"review: applied {', '.join(rels)} from {r['id']}: tags changed in {len(tagged)} RFCs"
          + (f', uses recorded for {len(noted)}' if noted else '') + (f'; {len(skipped)} skipped' if skipped else '')
          + (f'; review notes updated on {len(near)} related RFCs ({" ".join(near)})' if near else '')
          + '. Run regen.py for the page and figures, and commit the result in a PR.')

def cmd_apply(a):
    d = locate(a.review); r = load(d)
    res = json.load(open(d / 'results.json'))
    if res['instructions_hash'] != instructions_hash(r):
        sys.exit('review: the instructions' + (' or rule' if is_rule(r) else '') + ' changed after the last run; run the review again first')
    if res.get('method') == 'relations': return apply_relations(a, d, r, res)
    if a.relations: sys.exit('review: --relations is for relations reviews')
    if state(d) == 'applied': sys.exit(f'review: {r["id"]} has already been applied')
    tax, rfcs, out = context()
    store = store_of(tax, rfcs, out)
    ch = [k for k, v in res['rfcs'].items() if v['verdict'] == 'change']
    unknown = sorted((set(a.only or []) | set(a.excluded or [])) - set(ch))
    if unknown: sys.exit(f'review: no proposed change for {unknown}')
    pick = [k for k in ch if (not a.only or k in a.only) and k not in (a.excluded or [])]
    today = datetime.date.today().isoformat(); done = []; skipped = []
    for k in pick:
        v = res['rfcs'][k]; rec = store.get(k)
        if not rec or out[k]['tags'] != before_of(v, rec, r['id']):
            skipped.append(k); print(f'  {k}: tags changed since the review ran ({v["before"]} -> now {out[k]["tags"]}); not applied'); continue
        drop = {x['id'] for x in v['remove']}
        if drop - {t['id'] for t in rec['tags']}:
            skipped.append(k); print(f'  {k}: would remove a hand-assigned tag; change assignments.yaml instead'); continue
        amend(rec, r['id'], v, today, a.by)
        done.append(k); print(f"  {k}: {v['before']} -> {v['after']}")
    near = save(tax, rfcs, out, store, done)
    record(d, {'action': 'applied', 'date': today, 'by': a.by, 'rfcs': done,
               'excluded': sorted(set(ch) - set(done)), **({'note': a.note} if a.note else {})})
    write_report(d)
    print(f'review: applied to {len(done)} RFCs in rfc-tags.json' + (f'; {len(skipped)} skipped' if skipped else '')
          + (f'; review notes updated on {len(near)} related RFCs ({" ".join(near)})' if near else '')
          + '. Run regen.py for the page and figures, and commit the result in a PR.')

def cmd_decline(a):
    d = locate(a.review)
    if state(d) == 'applied': sys.exit('review: it has been applied; use revert')
    record(d, {'action': 'declined', 'date': datetime.date.today().isoformat(), 'by': a.by, 'note': a.note})
    write_report(d); print('review: declined; nothing changed in rfc-tags.json')

def cmd_revert(a):
    """Undo an applied review in rfc-tags.json, every part of it, for RFCs not retagged since. Refuses,
    changing nothing, while a review applied after it (after its first part) has changed one of the
    same RFCs: undoing out of order could duplicate a tag or bring back one a reverted review added."""
    d = locate(a.review); r = load(d)
    if state(d) != 'applied': sys.exit(f'review: {r["id"]} is not applied')
    tax, rfcs, out = context()
    store = store_of(tax, rfcs, out)
    later = {}
    for k, rec in store.items():
        ids = [x['id'] for x in rec['meta'].get('reviews', [])]
        if r['id'] in ids and (after := sorted(set(ids[ids.index(r['id']):]) - {r['id']})): later[k] = after
    if later:
        ks = sorted(later, key=lambda k: int(k[3:]))
        sys.exit(f"review: {r['id']} not reverted: {len(ks)} RFCs were changed by a review applied after it "
                 f"({', '.join(sorted({x for v in later.values() for x in v}))}); revert that first. Nothing changed.\n"
                 + '\n'.join(f"  {k}: {', '.join(later[k])}" for k in ks[:20]) + (f'\n  ... and {len(ks) - 20} more' if len(ks) > 20 else ''))
    done = []
    for k, rec in store.items():
        rv = [x for x in rec['meta'].get('reviews', []) if x['id'] == r['id']]   # a relations review may have been applied in parts
        used = [u for u in rec['meta'].get('uses', []) if u.get('review') == r['id']]
        if not rv and not used: continue
        if rv:
            rec['tags'] = [t for t in rec['tags'] if t.get(tagger.REVIEW_FIELD) != r['id']]
            rec['tags'] += [dict(id=t, **{f: x[f] for f in tagger.MODEL_FIELDS + (tagger.REVIEW_FIELD,) if f in x})
                            for part in rv for t, x in part['removed'].items()]
            order = rv[0].get('order', [])
            rec['tags'].sort(key=lambda t: order.index(t['id']) if t['id'] in order else len(order))
            rec['meta']['reviews'] = [x for x in rec['meta']['reviews'] if x['id'] != r['id']]
            if not rec['meta']['reviews']: del rec['meta']['reviews']
        if used:
            rec['meta']['uses'] = [u for u in rec['meta']['uses'] if u.get('review') != r['id']]
            if not rec['meta']['uses']: del rec['meta']['uses']
        done.append(k)
    near = save(tax, rfcs, out, store, done)
    record(d, {'action': 'reverted', 'date': datetime.date.today().isoformat(), 'by': a.by, 'rfcs': sorted(done, key=lambda k: int(k[3:])), 'note': a.note})
    write_report(d); print(f'review: reverted in {len(done)} RFCs' + (f'; review notes updated on {len(near)} related RFCs ({" ".join(near)})' if near else '')
                           + '. Run regen.py for the page and figures, and commit the result in a PR.')

def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0], formatter_class=argparse.RawDescriptionHelpFormatter,
                                 epilog=textwrap.dedent(__doc__.split('\n', 1)[1]))
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('new'); p.add_argument('slug'); p.add_argument('--by', required=True)
    g = p.add_mutually_exclusive_group()
    g.add_argument('--rule', action='store_true', help='a rule review (no model) instead of a model review')
    g.add_argument('--relations', action='store_true', help='a relations review: about / uses / mentions for every carried and rejected tag')
    p.set_defaults(f=cmd_new)
    p = sub.add_parser('scope'); p.add_argument('review'); p.set_defaults(f=cmd_scope)
    p = sub.add_parser('run'); p.add_argument('review'); p.add_argument('--jobs', type=int, default=6)
    p.add_argument('--only', nargs='+', metavar='RFCn', help='review only these RFCs in scope (others keep their results)')
    p.add_argument('--limit', type=int, help='ask about at most N RFCs not yet answered (a batch); run again to continue')
    p.add_argument('--corpus', default=tagger.os.environ.get('RFC_CORPUS', tagger.os.path.expanduser('~/Data/RFCs')))
    p.set_defaults(f=cmd_run)
    p = sub.add_parser('verify'); p.add_argument('review'); p.add_argument('--jobs', type=int, default=6)
    p.add_argument('--only', nargs='+', metavar='RFCn'); p.add_argument('--limit', type=int)
    p.add_argument('--corpus', default=tagger.os.environ.get('RFC_CORPUS', tagger.os.path.expanduser('~/Data/RFCs')))
    p.set_defaults(f=cmd_verify)
    p = sub.add_parser('report'); p.add_argument('review'); p.set_defaults(f=cmd_report)
    p = sub.add_parser('apply'); p.add_argument('review'); p.add_argument('--by', required=True)
    p.add_argument('--only', nargs='+', metavar='RFCn'); p.add_argument('--except', dest='excluded', nargs='+', metavar='RFCn')
    p.add_argument('--relations', nargs='+', metavar='R', help=f"a relations review: the relations to apply ({', '.join(APPLY_RELATIONS)})")
    p.add_argument('--note'); p.set_defaults(f=cmd_apply)
    for name, f in (('decline', cmd_decline), ('revert', cmd_revert)):
        p = sub.add_parser(name); p.add_argument('review'); p.add_argument('--by', required=True)
        p.add_argument('--note', required=True); p.set_defaults(f=f)
    a = ap.parse_args(); a.f(a)

if __name__ == '__main__':
    main()
