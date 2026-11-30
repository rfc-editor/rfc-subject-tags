#!/usr/bin/env python3
"""Build rfcs.json from the RFC Editor's rfc-index.xml.

rfcs.json is tracked: it is the corpus metadata rfc-tags.json covers. A curator refreshes it before
tagging newly published RFCs with tagger.py and commits it with them.

Usage:  python3 make_corpus_from_index.py              download a fresh rfc-index.xml, write rfcs.json
        python3 make_corpus_from_index.py --no-fetch   use the rfc-index.xml already here
        options: --index PATH (default rfc-index.xml), --out PATH (default rfcs.json)

Output: one record per published RFC, one record per line, so that a refresh diffs readably — id,
title, year, month, day, keywords, abstract, draft, status, stream, area, wg,
obsoletes/obsoleted_by/updates/updated_by. `day` is present only when the index records one, which
it does only for the April 1st series.
"""
import argparse, datetime, email.utils, json, os, sys, urllib.request, xml.etree.ElementTree as ET

NS = {'r': 'https://www.rfc-editor.org/rfc-index'}
URL = 'https://www.rfc-editor.org/rfc-index.xml'

def text(el, tag):
    x = el.find(f'r:{tag}', NS)
    return x.text.strip() if x is not None and x.text else None

def fetch(path):
    """Download the index to `path` (via a temporary file, so a failed download leaves no partial
    index). Returns the server's Last-Modified date, if it gave one."""
    tmp = path + '.part'
    with urllib.request.urlopen(URL) as r, open(tmp, 'wb') as f:
        modified = r.headers.get('Last-Modified')
        while chunk := r.read(1 << 20): f.write(chunk)
    os.replace(tmp, path)
    return modified

def write_rfcs(out, dst):
    """rfcs.json: a JSON list, one record per line."""
    tmp = dst + '.tmp'
    with open(tmp, 'w') as f:
        f.write('[\n' + ',\n'.join(json.dumps(r) for r in out) + '\n]\n')
    os.replace(tmp, dst)

def records(src):
    out = []
    for e in ET.parse(src).getroot().findall('r:rfc-entry', NS):
        doc_id = text(e, 'doc-id')                       # e.g. RFC9000
        date = e.find('r:date', NS)
        rec = {
            'id': doc_id,
            'title': text(e, 'title'),
            'month': text(date, 'month') if date is not None else None,
            'year': int(text(date, 'year')) if date is not None and text(date, 'year') else None,
            'day': int(text(date, 'day')) if date is not None and text(date, 'day') else None,
            'keywords': [k.text.strip() for k in e.findall('r:keywords/r:kw', NS) if k.text],
            'abstract': ' '.join(p.text.strip() for p in e.findall('r:abstract/r:p', NS) if p.text),
            'draft': text(e, 'draft'),
            'status': text(e, 'current-status'),
            'stream': text(e, 'stream'),
            'area': text(e, 'area'),
            'wg': (text(e, 'wg_acronym') or '').lower() or None,
        }
        for rel in ('obsoletes', 'obsoleted-by', 'updates', 'updated-by'):
            rec[rel.replace('-', '_')] = [d.text for d in e.findall(f'r:{rel}/r:doc-id', NS) if d.text]
        out.append(rec)
    return out

def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--index', default='rfc-index.xml', help='where the index is kept (default rfc-index.xml)')
    ap.add_argument('--no-fetch', action='store_true', help='use the index already at --index instead of downloading it')
    ap.add_argument('--out', default='rfcs.json', help='output (default rfcs.json)')
    a = ap.parse_args()
    if a.no_fetch:
        if not os.path.exists(a.index): sys.exit(f'{a.index} not found; run without --no-fetch to download it')
        when = datetime.datetime.fromtimestamp(os.path.getmtime(a.index)).strftime('%Y-%m-%d %H:%M') + ' (file time)'
    else:
        print(f'downloading {URL} ...', flush=True)
        modified = fetch(a.index)
        when = (email.utils.parsedate_to_datetime(modified).strftime('%Y-%m-%d %H:%M %Z') + ' (Last-Modified)') if modified else f'downloaded {datetime.datetime.now():%Y-%m-%d %H:%M} (server gave no date)'
    out = records(a.index)
    write_rfcs(out, a.out)
    print(f'index {a.index}: {when}, {os.path.getsize(a.index):,} bytes, {len(out):,} RFCs '
          f'(highest {max((r["id"] for r in out), key=lambda k: int(k[3:]), default="none")})')
    print(f'wrote {len(out):,} records to {a.out}')

if __name__ == '__main__':
    main()
