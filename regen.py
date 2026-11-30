"""Regenerate the page and the figures from the committed taxonomy.yaml, rfcs.json and rfc-tags.json.

Usage:  python3 regen.py           write rfc-tags.html, rfc-tags.csv and the generated parts of the tracked files
        python3 regen.py --check   write nothing; exit 1 if any generated part of a tracked file is out of date

Run after any change to taxonomy.yaml, rfcs.json or rfc-tags.json (tagger.py, review.py apply/revert),
and commit the tracked files it changes with that change. It writes rfc-tags.html and rfc-tags.csv (not
committed), and in tracked files the uuid, slug and stats of each tag in taxonomy.yaml, the figures in
README.md and validation.md and the generated blocks in code.md. Those depend only on the committed
inputs, so CI runs --check to confirm they are current. The page carries the date it was rendered;
--check ignores the page. Everything is read and written in the working directory.
"""
import json, collections, statistics, csv, re, sys, argparse
import engine
ap=argparse.ArgumentParser(description=__doc__.split('\n')[0])
ap.add_argument('--check',action='store_true',help='write nothing; exit 1 if a generated part of a tracked file is out of date')
CHECK=ap.parse_args().check; stale=[]; lost=[]
def put(path,text):
    """Write a tracked file, or under --check note that it would change."""
    if CHECK:
        if open(path).read()!=text: stale.append(path)
    else: open(path,'w').write(text)
def sub(pattern,repl,text,what):
    """re.sub that reports a passage no longer in the file (its figure would silently go stale); --check fails on it."""
    new,n=re.subn(pattern,repl,text,flags=re.S)
    if not n: lost.append(what); print(f'regen: {"" if CHECK else "warning: "}{what}: passage not found; not refreshed ({pattern})', file=sys.stderr)
    return new
tax=engine.Taxonomy('taxonomy.yaml', require_ids=False)   # tags may still lack uuid/slug; assigned below
rfcs=json.load(open('rfcs.json')); RT=json.load(open('rfc-tags.json'))
if {r['id'] for r in rfcs}!=set(RT):
    sys.exit('regen: rfcs.json and rfc-tags.json do not cover the same RFCs; run tagger.py (see its --check)')
res={k:v['tags'] for k,v in RT.items()}; two={k:{'technology':v['technology'],'topic':v['topic']} for k,v in RT.items()}
used=collections.Counter(t for v in res.values() for t in v)
SEP=' / '   # ids may contain '/' and spaces; ' / ' occurs in no id
def paths(tags): return sorted(SEP.join(p) for p in {tax.path[t][:i] for t in tags for i in range(1,len(tax.path[t])+1)})
counts=[len(paths(res[r['id']])) for r in rfcs]
depth=collections.Counter(len(p) for p in tax.path.values()); kinds=collections.Counter(tax.kind.values())
oc=[len(v['topic']) for v in two.values()]; tc=[len(v['technology']) for v in two.values()]
ROOTS=[t for t in tax.order if len(tax.path[t])==1]
MON={m:i for i,m in enumerate(engine.MONTHS,1)}
order=sorted(rfcs,key=lambda r:(r['year'] or 0,MON.get(r['month'],6),int(r['id'][3:])))
seen=set();dist=collections.Counter();multi=0
for r in order:
    new=[t for t in res[r['id']] if t not in seen];seen.update(new);dist[len(new)]+=1
    if len(new)>=2: multi+=1
seen=set();m2=0;late=[]
for r in order:
    new=[x for x in two[r['id']]['topic'] if x not in seen];seen.update(new)
    if len(new)>=2:m2+=1
    if new and r['year']>=2003: late.append((r['id'],r['year'],new))
single=sorted(t for t,c in used.items() if c==1); c16=sorted(dist.items())
root_total=collections.Counter()
for v in res.values():
    for r in {tax.root[t] for t in v}: root_total[r]+=1
total=collections.Counter()
for v in res.values():
    for a in tax.closure(v): total[a]+=1
# ---- per-tag stats, written into taxonomy.yaml (generated block) and used by the browser page
import yaml, datetime
per_year=collections.defaultdict(collections.Counter); years_of=collections.defaultdict(list); docs=collections.defaultdict(list)
byid={r['id']:r for r in rfcs}
for k,v in res.items():
    y=byid[k]['year']
    for a in tax.closure(v):
        docs[a].append(k)
        if y: per_year[a][y]+=1; years_of[a].append(y)
served=collections.Counter(t for v in two.values() for t in v['topic'])
doc=yaml.safe_load(open('taxonomy.yaml'))
# uuid: assigned once, to tags that lack one; never regenerated, so a renamed tag keeps its uuid.
# slug: Django slugify of the id, deduplicated in file order; regenerated every run.
import uuid as _uuid
slugs=engine.slugs_for([e['id'] for e in doc['tags']])
for e in doc['tags']:
    if not e.get('uuid'): e['uuid']=str(_uuid.uuid4())
    e['slug']=slugs[e['id']]
    e2={k:e[k] for k in ['id','uuid','slug'] if k in e}; e2.update({k:v for k,v in e.items() if k not in e2}); e.clear(); e.update(e2)
for e in doc['tags']:
    t=e['id']; ys=years_of[t]
    e['stats']={'direct':used[t],'total':total[t],'first_year':min(ys) if ys else None,'last_year':max(ys) if ys else None}
    if tax.kind[t]=='topic' and t not in tax.decomp: e['stats']['served']=served[t]
class Dm(yaml.SafeDumper): pass
Dm.add_representer(str, lambda dd,x: dd.represent_scalar('tag:yaml.org,2002:str', x, style="'" if ('\\' in x or ':' in x) and '\n' not in x else None))
put('taxonomy.yaml', yaml.dump(doc, Dumper=Dm, sort_keys=False, allow_unicode=True, width=200))
if not CHECK: engine.Taxonomy('taxonomy.yaml')   # strict re-load: every tag now has a uuid and the generated slug
# ---- browser page: the review page (data model: tags / rows / pairs / window)
years_all=[byid[k]['year'] for k in byid if byid[k]['year']]
W0=2021; today=datetime.date.today(); window_years=round((today-datetime.date(W0,1,1)).days/365.25,2)
tag_index={t:i for i,t in enumerate(tax.order)}
tags_data=[]
for e in doc['tags']:
    t=e['id']; st=e['stats']; n21=sum(1 for k in docs[t] if (byid[k]['year'] or 0)>=W0)
    tags_data.append({'id':t,'root':tax.root[t],'d':len(tax.path[t])-1,'parent':e.get('parent'),'path':SEP.join(tax.path[t]),'desc':e['desc'],'kind':e['kind'],
        'direct':st['direct'],'total':st['total'],'rate':round(n21/window_years,1),'first':st['first_year'],'last':st['last_year'],'n21':n21,
        'im':tax.implies.get(t,[])+tax.decomp.get(t,[])})
rows=[]
for k in sorted(RT, key=lambda x:int(x[3:])):
    v=RT[k]
    EV={'primary':'p','secondary':'s','hand':'h'}   # per tag: the model's role for it, plus h when a person assigned it
    rows.append([int(k[3:]), v['year'], v['title'], [tag_index[t] for t in v['tags']], [tag_index[t] for t in v['technology']], [tag_index[t] for t in v['topic']],
                 v.get('review',[]), {str(tag_index[t]):EV[w['role']]+('h' if 'hand' in w else '') for t,w in v.get('reasons',{}).items()}, 1 if v.get('reviewed') else 0])
# the setter's reasoning, per RFC, for the page's Reasoning switch: one entry per tag carried, in the order of the
# tags, then one per tag the model chose that the entry does not carry. Entry: [tag, role, why, quote, section, hand]
# where tag is a tag index (or the id, for a tag no longer in the taxonomy), role is p/s/h/x (x: removed) and hand is
# [why, by, date] when a person assigned it (or, for x, removed it), else 0.
tax.load_overrides('assignments.yaml')
reasoning={}
for k,v in RT.items():
    ov=tax.overrides.get(k,{}); out=[]
    def hand_of(h): return [h.get('why') or '',h.get('by',''),h.get('date','')] if h else 0
    for t in v['tags']:
        w=v.get('reasons',{}).get(t,{}); role=EV.get(w.get('role'),'p')
        out.append([tag_index[t],role,w.get('why','') if role!='h' else '',w.get('quote',''),w.get('section',''),hand_of(w.get('hand') or (w if role=='h' else None))])
    for t,w in ((v.get('tagged') or {}).get('removed') or {}).items():
        h=({'why':ov.get('reason'),'by':str(ov.get('by','')),'date':str(ov.get('date',''))} if t in (ov.get('remove') or []) else {'why':'no longer in the taxonomy','by':'','date':''})
        out.append([tag_index.get(t,t),'x',w.get('why',''),w.get('quote',''),w.get('section',''),hand_of(h)])
    if out or v.get('tagged'): reasoning[k[3:]]=out   # present but empty: tagged, but no tag the model chose is in the taxonomy
pair_c=collections.Counter()
for v in RT.values():
    ids=sorted(tag_index[t] for t in v['tags'])
    for i in range(len(ids)):
        for j in range(i+1,len(ids)): pair_c[(ids[i],ids[j])]+=1
pairs=[[a,b,c] for (a,b),c in pair_c.items() if c>=2]; pairs.sort(key=lambda p:-p[2])
data={'version':f'taxonomy.yaml, {len(tax.by_id)} tags in {len(ROOTS)} roots, build of {today:%-d %B %Y}','tags':tags_data,'rows':rows,'pairs':pairs,
      'window':[W0, today.year],'reviewNote':'A document with an entry in assignments.yaml has been reviewed by a person.','windowYears':window_years,'yearMin':min(years_all),'yearMax':max(years_all)}
html=open('browser_template.html').read()
html=html.replace('__DATA__', json.dumps(data, separators=(',',':')).replace('</','<\\/'))
html=html.replace('__REASONING__', json.dumps(reasoning, separators=(',',':'), ensure_ascii=False).replace('</','<\\/'))
html=html.replace('__EYEBROW__', f'taxonomy.yaml &middot; {len(tax.by_id)} tags in {len(ROOTS)} roots &middot; corpus {len(rfcs):,} RFCs &middot; {today:%B %Y}')
html=html.replace('__DATE__', f'{today:%-d %B %Y}')
if not CHECK:   # the page and the CSV are not committed, and the page carries today's date
    open('rfc-tags.html','w').write(html)
    # ---- rfc-tags.csv: the same table as rfc-tags.json
    with open('rfc-tags.csv','w',newline='') as f:
        w=csv.writer(f); w.writerow(['rfc','title','year','tags','paths','technology','topic'])
        for k in sorted(RT, key=lambda x:int(x[3:])):
            v=RT[k]; w.writerow([k, v['title'], v['year'], ';'.join(v['tags']), ' | '.join(SEP.join(p) for p in v['paths']), ';'.join(v['technology']), ';'.join(v['topic'])])
# ---- figures in validation.md
tech_n=len(set(t for v in two.values() for t in v['technology'])); ocnt=collections.Counter(t for v in two.values() for t in v['topic'])
fig=f"""

### Curated tree

- **Tags:** {len(tax.by_id)} — {depth[1]} roots, {depth[2]} at level 2, {depth[3]} at level 3, {depth[4]} at level 4; {kinds["technology"]} technology, {kinds["topic"]} topic.
- **Coverage:** {sum(1 for c in counts if c==0)} untagged, of which {sum(1 for v in RT.values() if not v.get("tagged"))} the model has not read (no text in the corpus, or awaiting a tagger run).
- **Tags per RFC (with ancestors):** mean {statistics.mean(counts):.2f}, median {int(statistics.median(counts))}, max {max(counts)}.
- **Distribution:** {" · ".join(f"{a}:{b:,}" for a,b in sorted(collections.Counter(counts).items()))}.
- **Over ten tags:** {sum(1 for c in counts if c>10)} documents ({100*sum(1 for c in counts if c>10)/len(counts):.1f}%).
- **Unused tags (no document directly or beneath):** {len([t for t in tax.by_id if total[t]==0])}.
- **Single-document tags:** {len(single)} — {", ".join(single)}.
- **Humor:** {used["humor"]} documents, {sum(1 for v in res.values() if "humor" in v and len(v)>1)} carrying other tags as well (R16).
- **Stability replay:** {c16[0][1]:,} RFCs debut no tag, {c16[1][1]} debut one, {c16[2][1] if len(c16)>2 else 0} debut two, {c16[3][1] if len(c16)>3 else 0} debut three. {multi} documents debut more than one tag.

### Served view

- **Axes:** {tech_n} technology tags, {len(ocnt)} topics.
- **Zero-technology documents:** {sum(1 for x in tc if x==0):,} — governance, process, humor, ARPANET-era notes, general-subject documents.
- **Zero-topic documents:** {sum(1 for x in oc if x==0)}.
- **Per RFC:** technology mean {statistics.mean(tc):.2f}, topic mean {statistics.mean(oc):.2f}, combined mean {statistics.mean(a+b for a,b in zip(oc,tc)):.2f}.
- **Over ten combined:** {sum(1 for a,b in zip(oc,tc) if a+b>10)} documents ({100*sum(1 for a,b in zip(oc,tc) if a+b>10)/len(oc):.1f}%); maximum {max(a+b for a,b in zip(oc,tc))}.
- **Documents whose only topics are roots:** {sum(1 for v in two.values() if v['topic'] and set(v['topic'])<=set(ROOTS)):,}.
- **Topic replay:** {m2} documents debut two or more topics. Debuts since 2003: {", ".join(f"{nt[0]} ({y})" for i,y,nt in late)}.
"""
p='validation.md'; n=open(p).read(); put(p, sub(r'(## Figures \([^)\n]*\)).*', lambda m: m.group(1)+fig, n, p+' figures'))   # the heading is kept as written
p='README.md'; r=open(p).read()
r=sub(r'- \d+ tags: \d+ roots, \d+ at level 2, \d+ at level 3, \d+ at level 4\.', lambda m: f'- {len(tax.by_id)} tags: {depth[1]} roots, {depth[2]} at level 2, {depth[3]} at level 3, {depth[4]} at level 4.', r, 'README.md')
r=sub(r'- \d+ technologies and \d+ topics in the tree \(\d+ topics reach the served view', lambda m: f'- {kinds["technology"]} technologies and {kinds["topic"]} topics in the tree ({len(ocnt)} topics reach the served view', r, 'README.md')
r=sub(r'- Mean [\d.]+ tags per RFC including ancestors', lambda m: f'- Mean {statistics.mean(counts):.2f} tags per RFC including ancestors', r, 'README.md')
r=sub(r'- \*\*technology\*\* — \d+ tags', lambda m: f'- **technology** — {tech_n} tags', r, 'README.md'); r=sub(r'- \*\*topic\*\* — \d+ tags', lambda m: f'- **topic** — {len(ocnt)} tags', r, 'README.md')
last=collections.defaultdict(int); per=collections.defaultdict(int)
for kk,v in RT.items():
    y=v['year'] or 0
    for t in set(v['technology'])|set(v['topic']):
        last[t]=max(last[t],y)
        if 2021<=y<=2025: per[t]+=1
dormant=sum(1 for t in tax.by_id if last[t]<2021)
r=sub(r'- `security` averaged about \d+ RFCs a year,', lambda m: f'- `security` averaged about {round(per["security"]/5)} RFCs a year,', r, 'README.md')
r=sub(r'- `routing` about \d+,', lambda m: f'- `routing` about {round(per["routing"]/5)},', r, 'README.md')
r=sub(r'- `network management` about \d+\.', lambda m: f'- `network management` about {round(per["network management"]/5)}.', r, 'README.md')
r=sub(r'Dormant tags are equally legitimate: \d+ of the \d+ tags have had no RFC since 2021\.', lambda m: f'Dormant tags are equally legitimate: {dormant} of the {len(tax.by_id)} tags have had no RFC since 2021.', r, 'README.md')
put(p,r)

# ---- generated blocks in code.md
def fill(text, name, body):
    return sub(r'(<!-- generated:%s -->).*?(<!-- /generated -->)' % name, lambda m: m.group(1)+body+m.group(2), text, 'code.md '+name)
cov=f"Coverage: {len(rfcs):,} RFCs; {sum(1 for x in rfcs if x.get('wg')):,} with a working group; {sum(1 for x in rfcs if x.get('keywords')):,} with keywords; {sum(1 for x in rfcs if x.get('abstract')):,} with abstracts."
comp=['','| Composite tag | Becomes |','|---|---|']
for t in tax.order:
    if t in tax.decomp: comp.append(f"| `{t}` | {' + '.join('`'+x+'`' for x in tax.decomp[t])} |")
comp.append('')
byt=collections.defaultdict(list)
for t in tax.order:
    for x in tax.implies.get(t,[]): byt[x].append(t)
imp=['','| Topic | Implied by |','|---|---|']
for x in sorted(byt, key=lambda x:-len(byt[x])): imp.append(f"| `{x}` | {', '.join(byt[x])} |")
imp.append('')
p='code.md'; c=open(p).read()
c=fill(c,'coverage',cov); c=fill(c,'composites','\n'.join(comp)); c=fill(c,'implies','\n'.join(imp))
put(p,c)
if CHECK:
    if stale: print(f'regen: out of date: {", ".join(stale)}. Run python3 regen.py and commit the result.', file=sys.stderr)
    if lost: print('regen: a passage regen.py refreshes is missing; fix the document or the pattern in regen.py', file=sys.stderr)
    if stale or lost: sys.exit(1)
    print('regen: taxonomy.yaml, README.md, validation.md and code.md are current'); sys.exit(0)
print(f'regenerated: {len(tax.by_id)} tags, mean {statistics.mean(counts):.2f}, unused {len([t for t in tax.by_id if total[t]==0])}, zero-topic {sum(1 for x in oc if x==0)}')
