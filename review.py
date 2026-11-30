#!/usr/bin/env python3
"""Recorded reviews: a model re-reads a set of tagged RFCs against one concern and proposes changes;
a person decides whether to apply them to rfc-tags.json.

Usage:  python3 review.py new SLUG --by NAME      start reviews/<date>-SLUG/review.yaml to fill in
        python3 review.py scope REVIEW            list the RFCs in scope and the tags they carry now
        python3 review.py run REVIEW              ask the model about each RFC in scope; write results.json and report.md
        python3 review.py report REVIEW           write report.md again from results.json
        python3 review.py apply REVIEW --by NAME [--only RFCn ...] [--except RFCn ...] [--note TEXT]
        python3 review.py decline REVIEW --by NAME --note TEXT
        python3 review.py revert REVIEW --by NAME --note TEXT

A review is a directory under reviews/ that holds the whole record:
  review.yaml    the concern: feedback, instructions, scope, model (written by a person)
  results.json   what the model proposed for each RFC, with the instructions and prompt it saw
  report.md      the same for reading, and the decision once made
  decision.yaml  who decided what and when: applied, declined, reverted
  results-<hash>.json   results of an earlier run whose instructions were since amended

REVIEW is the directory or its name. Each RFC is reviewed in its own fresh model context (a
sub-agent: the `claude` program, as tagger.py uses it) given the review's instructions, the
taxonomy, the RFC's current tags with their reasoning, and its full text.

Reviews are how tags change: a person opens one, runs it once, reads report.md and applies all,
some or none of it; it can be reverted, amended and run again. Reviews are run by a person, never by CI.

Applying a review changes the model results stored in rfc-tags.json: removed tags are taken out
(their reasoning is kept under tagged.reviews), added tags carry the review's id. Only the entries
the review changes are rewritten, with the review notes of the RFCs they obsolete or are obsoleted
by. apply and revert refuse to run unless rfcs.json and rfc-tags.json cover the same RFCs and
rfc-tags.json is current (tagger.py --check passes). assignments.yaml is not touched. Retagging an
RFC with tagger.py --retag replaces its result, review changes included.
"""
import argparse, concurrent.futures, datetime, hashlib, json, pathlib, sys, textwrap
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
    return r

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
    s = r['scope']; ids = set()
    for t in s.get('tags') or []:
        if t not in tax.by_id: sys.exit(f'review: scope names unknown tag {t!r}')
        ids |= {k for k, v in out.items() if t in v['tags']}
    ids |= set(s.get('rfcs') or [])
    for prior in s.get('reviews') or []:
        ids |= set(json.load(open(locate(prior) / 'results.json'))['rfcs'])
    missing = sorted(ids - set(out))
    if missing: sys.exit(f'review: not in rfc-tags.json: {missing}')
    return sorted(ids, key=lambda k: int(k[3:]))

# ---- what the reviewer is given -----------------------------------------------
def prompt(r, tax):
    return (open(GENERIC).read() + f"\n\n# This review: {r['title']}\n\n## Feedback that raised it\n\n{r['feedback'].strip()}\n\n"
            f"## Instructions\n\n{r['instructions'].strip()}\n\n# Taxonomy\n\n" + tagger.taxonomy_tree(tax))

def message(rid, rfc, e, tax, text):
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
            + f"\n===== FULL TEXT =====\n{text}")

def check(out, before, tax, text):
    """The model's proposal checked against the taxonomy and the text. Returns the cleaned proposal."""
    notes = []; body = tagger.quotable(text)
    remove = []
    for x in out['remove']:
        if x['id'] not in before: notes.append(f"proposed removing {x['id']!r}, which the RFC does not carry"); continue
        remove.append(x)
    add = []
    for x in out['add']:
        tid = x['id'] if x['id'] in tax.by_id else tax.lookup(x['id'])
        if not tid: notes.append(f"proposed adding {x['id']!r}, which is not a tag"); continue
        if tid in before and tid not in {y['id'] for y in remove}: notes.append(f'proposed adding {tid}, already carried'); continue
        if not tagger.quote_found(x['quote'], body): notes.append(f'{tid}: {tagger.QUOTE_NOTE}')
        add.append(dict(x, id=tid))
    after = [t for t in before if t not in {y['id'] for y in remove}] + [x['id'] for x in add if x['id'] not in before]
    changed = after != before
    if (out['verdict'] == 'change') != changed: notes.append(f"verdict {out['verdict']!r} but the proposal {'changes' if changed else 'changes nothing'}")
    return {'verdict': 'change' if changed else 'keep', 'why': out['why'], 'before': before, 'after': after,
            'remove': remove, 'add': add, 'notes': notes}

# ---- commands -----------------------------------------------------------------
def cmd_new(a):
    date = datetime.date.today().isoformat(); rid = f'{date}-{a.slug}'; d = ROOT / rid
    if d.exists(): sys.exit(f'review: {d} exists')
    d.mkdir(parents=True); (d / 'review.yaml').write_text(TEMPLATE.format(id=rid, date=date, by=a.by))
    print(f'review: wrote {d}/review.yaml; fill it in, then: python3 review.py run {rid}')

def cmd_scope(a):
    d = locate(a.review); r = load(d); tax, rfcs, out = context()
    ids = in_scope(r, tax, out)
    for k in ids: print(f"{k:8} {out[k]['year']}  {out[k]['title'][:60]:60}  {', '.join(out[k]['tags'])}")
    print(f'{len(ids)} RFCs in scope')

def cmd_run(a):
    d = locate(a.review); r = load(d)
    if state(d) == 'applied': sys.exit(f'review: {r["id"]} has been applied; revert it before running it again')
    tax, rfcs, out = context()
    ids = in_scope(r, tax, out)
    if a.only: ids = [k for k in ids if k in a.only]
    model = r.get('model') or tagger.MODEL; effort = r.get('effort') or tagger.EFFORT
    p = prompt(r, tax); phash = hashlib.sha256(p.encode()).hexdigest()[:12]
    ihash = hashlib.sha256((r['feedback'] + r['instructions']).encode()).hexdigest()[:12]
    res_path = d / 'results.json'
    prev = json.load(open(res_path)) if res_path.exists() else None
    if prev and prev['instructions_hash'] != ihash:
        old = d / f"results-{prev['instructions_hash']}.json"; res_path.rename(old)
        print(f'review: instructions changed since the last run; earlier results kept as {old}'); prev = None
    results = prev['rfcs'] if prev and prev['prompt_hash'] == phash else {}
    todo = [k for k in ids if k not in results]
    tagger.CACHE.mkdir(exist_ok=True); pf = tagger.CACHE / f'review-prompt-{phash}.txt'; pf.write_text(p)
    print(f'review: {r["id"]}: {len(ids)} RFCs in scope, {len(todo)} to ask {model} about, {a.jobs} at a time', flush=True)
    cost = prev.get('cost', 0) if prev and results else 0.0

    def work(k):
        text, _ = tagger.rfc_text(a.corpus, k)
        if text is None: return k, 'no text in the corpus', 0
        try:
            o, used, c = tagger.ask(pf, message(k, rfcs.get(k, {}), out[k], tax, text), model, schema=SCHEMA, effort=effort)
        except tagger.ModelError as e:
            return k, f'failed: {e}', 0
        return k, dict(check(o, list(out[k]['tags']), tax, text), title=out[k]['title'], year=out[k]['year'], model=used), c
    failed = []
    with concurrent.futures.ThreadPoolExecutor(a.jobs) as ex:
        for k, res, c in ex.map(work, todo):
            if isinstance(res, str): failed.append(k); print(f'  {k}: {res}', flush=True); continue
            results[k] = res; cost += c
            print(f"  {k}: {res['verdict']}" + (f"  {res['before']} -> {res['after']}" if res['verdict'] == 'change' else ''), flush=True)
    doc = {'review': r['id'], 'date': datetime.date.today().isoformat(), 'model': model, 'effort': effort,
           'instructions_hash': ihash, 'prompt_hash': phash, 'index_rfcs': len(rfcs), 'cost': round(cost, 2),
           'scope': ids, 'failed': failed, 'rfcs': {k: results[k] for k in ids if k in results}}
    res_path.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + '\n')
    write_report(d)
    n = sum(1 for v in doc['rfcs'].values() if v['verdict'] == 'change')
    print(f'review: {len(doc["rfcs"])} reviewed, {n} with proposed changes, {len(failed)} failed; reported cost ${cost:.2f}. '
          f'Read {d}/report.md, then apply or decline.')

def write_report(d):
    r = load(d); res = json.load(open(d / 'results.json')); rs = res['rfcs']
    ch = {k: v for k, v in rs.items() if v['verdict'] == 'change'}; keep = {k: v for k, v in rs.items() if v['verdict'] == 'keep'}
    q = lambda s: '\n'.join('> ' + l for l in s.strip().split('\n'))
    L = [f"# Review {r['id']}: {r['title']}", '',
         f"Opened {r.get('opened')} by {r.get('by')}. Run {res['date']} with {res['model']} ({res['effort']} effort), "
         f"one fresh context per RFC; instructions {res['instructions_hash']}, prompt {res['prompt_hash']}; "
         f"index of {res['index_rfcs']} RFCs; reported cost ${res['cost']:.2f}.", '',
         f"**Status: {state(d)}.** {len(rs)} RFCs reviewed: {len(ch)} with proposed changes, {len(keep)} kept"
         + (f", {len(res['failed'])} failed ({' '.join(res['failed'])})" if res['failed'] else '') + '.', '',
         '## Feedback', '', q(r['feedback']), '', '## Instructions', '', q(r['instructions']), '',
         '## Scope', '', '; '.join(f"{k}: {', '.join(map(str, v))}" for k, v in r['scope'].items() if v), '',
         '## Proposed changes', '']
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
    ev = decision(d)
    L += ['', '## Decision', '']
    L += [f"- {e['date']} **{e['action']}** by {e['by']}" + (f": {', '.join(e['rfcs'])}" if e.get('rfcs') else '')
          + (f" (not applied: {', '.join(e['excluded'])})" if e.get('excluded') else '') + (f". {e['note']}" if e.get('note') else '')
          for e in ev] or ['Not yet decided.']
    (d / 'report.md').write_text('\n'.join(L) + '\n')

def cmd_report(a):
    write_report(locate(a.review))

def cmd_apply(a):
    d = locate(a.review); r = load(d)
    if state(d) == 'applied': sys.exit(f'review: {r["id"]} has already been applied')
    res = json.load(open(d / 'results.json'))
    ihash = hashlib.sha256((r['feedback'] + r['instructions']).encode()).hexdigest()[:12]
    if res['instructions_hash'] != ihash: sys.exit('review: the instructions changed after the last run; run the review again first')
    tax, rfcs, out = context()
    store = store_of(tax, rfcs, out)
    ch = [k for k, v in res['rfcs'].items() if v['verdict'] == 'change']
    unknown = sorted((set(a.only or []) | set(a.excluded or [])) - set(ch))
    if unknown: sys.exit(f'review: no proposed change for {unknown}')
    pick = [k for k in ch if (not a.only or k in a.only) and k not in (a.excluded or [])]
    today = datetime.date.today().isoformat(); done = []; skipped = []
    for k in pick:
        v = res['rfcs'][k]; rec = store.get(k)
        if out[k]['tags'] != v['before'] or not rec:
            skipped.append(k); print(f'  {k}: tags changed since the review ran ({v["before"]} -> now {out[k]["tags"]}); not applied'); continue
        drop = {x['id'] for x in v['remove']}
        if drop - {t['id'] for t in rec['tags']}:
            skipped.append(k); print(f'  {k}: would remove a hand-assigned tag; change assignments.yaml instead'); continue
        order = [t['id'] for t in rec['tags']]
        removed = {t['id']: dict(tagger.fields(t), review_why=next(x['why'] for x in v['remove'] if x['id'] == t['id']))
                   for t in rec['tags'] if t['id'] in drop}
        rec['tags'] = [t for t in rec['tags'] if t['id'] not in drop]
        rec['tags'] += [{'id': x['id'], 'role': x['role'], 'why': x['why'], 'quote': x['quote'], 'section': x['section'],
                         tagger.REVIEW_FIELD: r['id']} for x in v['add']]
        rec['meta'].setdefault('reviews', []).append({'id': r['id'], 'date': today, 'by': a.by, 'why': v['why'],
                                                     'added': [x['id'] for x in v['add']], 'removed': removed, 'order': order})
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
    """Undo an applied review in rfc-tags.json, for RFCs not retagged since."""
    d = locate(a.review); r = load(d)
    if state(d) != 'applied': sys.exit(f'review: {r["id"]} is not applied')
    tax, rfcs, out = context()
    store = store_of(tax, rfcs, out)
    done = []
    for k, rec in store.items():
        rv = [x for x in rec['meta'].get('reviews', []) if x['id'] == r['id']]
        if not rv: continue
        rec['tags'] = [t for t in rec['tags'] if t.get(tagger.REVIEW_FIELD) != r['id']]
        rec['tags'] += [dict(id=t, **{f: x[f] for f in tagger.MODEL_FIELDS + (tagger.REVIEW_FIELD,) if f in x}) for t, x in rv[0]['removed'].items()]
        order = rv[0].get('order', [])
        rec['tags'].sort(key=lambda t: order.index(t['id']) if t['id'] in order else len(order))
        rec['meta']['reviews'] = [x for x in rec['meta']['reviews'] if x['id'] != r['id']]
        if not rec['meta']['reviews']: del rec['meta']['reviews']
        done.append(k)
    near = save(tax, rfcs, out, store, done)
    record(d, {'action': 'reverted', 'date': datetime.date.today().isoformat(), 'by': a.by, 'rfcs': sorted(done, key=lambda k: int(k[3:])), 'note': a.note})
    write_report(d); print(f'review: reverted in {len(done)} RFCs' + (f'; review notes updated on {len(near)} related RFCs ({" ".join(near)})' if near else '')
                           + '. Run regen.py for the page and figures, and commit the result in a PR.')

def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0], formatter_class=argparse.RawDescriptionHelpFormatter,
                                 epilog=textwrap.dedent(__doc__.split('\n', 1)[1]))
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('new'); p.add_argument('slug'); p.add_argument('--by', required=True); p.set_defaults(f=cmd_new)
    p = sub.add_parser('scope'); p.add_argument('review'); p.set_defaults(f=cmd_scope)
    p = sub.add_parser('run'); p.add_argument('review'); p.add_argument('--jobs', type=int, default=6)
    p.add_argument('--only', nargs='+', metavar='RFCn', help='review only these RFCs in scope (others keep their results)')
    p.add_argument('--corpus', default=tagger.os.environ.get('RFC_CORPUS', tagger.os.path.expanduser('~/Data/RFCs')))
    p.set_defaults(f=cmd_run)
    p = sub.add_parser('report'); p.add_argument('review'); p.set_defaults(f=cmd_report)
    p = sub.add_parser('apply'); p.add_argument('review'); p.add_argument('--by', required=True)
    p.add_argument('--only', nargs='+', metavar='RFCn'); p.add_argument('--except', dest='excluded', nargs='+', metavar='RFCn')
    p.add_argument('--note'); p.set_defaults(f=cmd_apply)
    for name, f in (('decline', cmd_decline), ('revert', cmd_revert)):
        p = sub.add_parser(name); p.add_argument('review'); p.add_argument('--by', required=True)
        p.add_argument('--note', required=True); p.set_defaults(f=f)
    a = ap.parse_args(); a.f(a)

if __name__ == '__main__':
    main()
