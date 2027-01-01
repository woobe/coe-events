#!/usr/bin/env python3
"""T42 final validation: 39 records parse, 62 keys, keyset == Chicago T04, capture existence,
food_drink_checks x3 + transit, open/closed counts, coordinate derivation, quote probes."""
import json, os, glob, re, html, sys
BASE='/home/joe/repo_dev/coe-events/research/abu-dhabi/2027'
V=os.path.join(BASE,'venues')
C='/home/joe/repo_dev/coe-events/research/chicago/2027/venues'

def strip_html(path):
    raw=open(path,'rb').read()
    if raw[:4]==b'%PDF':
        from pypdf import PdfReader
        t='\n'.join((pg.extract_text() or '') for pg in PdfReader(path).pages)
    else:
        t=raw.decode('utf-8','replace')
        metas=re.findall(r'<meta[^>]+content=["\']([^"\']+)["\']',t,re.I)
        t=re.sub(r'<script[^>]*>.*?</script>',' ',t,flags=re.S|re.I)
        t=re.sub(r'<style[^>]*>.*?</style>',' ',t,flags=re.S|re.I)
        t=re.sub(r'<[^>]+>',' ',t)
        t=html.unescape(t)
        t=t+' '+' '.join(html.unescape(m) for m in metas)
    return re.sub(r'\s+',' ',t)

CAPTEXT={}
def captext(rel):
    if rel not in CAPTEXT:
        p=os.path.join(BASE,rel)
        CAPTEXT[rel]=strip_html(p) if os.path.exists(p) else None
    return CAPTEXT[rel]

RAWTEXT={}
def rawtext(rel):
    if rel not in RAWTEXT:
        p=os.path.join(BASE,rel)
        if not os.path.exists(p): RAWTEXT[rel]=None
        elif p.lower().endswith('.pdf'):
            from pypdf import PdfReader
            RAWTEXT[rel]='\n'.join((pg.extract_text() or '') for pg in PdfReader(p).pages)
        else:
            RAWTEXT[rel]=open(p,'rb').read().decode('utf-8','replace')
    return RAWTEXT[rel]

files=[f for f in sorted(glob.glob(os.path.join(V,'*.json')))]
print(f"ABU DHABI RECORDS: {len(files)}")
ref=None
for cf in sorted(glob.glob(os.path.join(C,'*.json'))):
    ref=set(json.load(open(cf)).keys()); break
print(f"reference keyset (Chicago): {len(ref)} keys")

def all_strings(o):
    if isinstance(o,dict):
        for v in o.values(): yield from all_strings(v)
    elif isinstance(o,list):
        for v in o: yield from all_strings(v)
    elif isinstance(o,str): yield o

bad=[]; open_n=closed_n=0; missing=set(); qfail=[]; qtotal=0
for fp in files:
    name=os.path.basename(fp)
    try: rec=json.load(open(fp))
    except Exception as e: bad.append(f"{name}: PARSE_FAIL {e}"); continue
    keys=set(rec.keys())
    if len(keys)!=62: bad.append(f"{name}: {len(keys)} keys")
    if ref is not None and keys!=ref: bad.append(f"{name}: keyset diff +{sorted(keys-ref)} -{sorted(ref-keys)}")
    if rec.get('record')!='run-a-venue-deep-dive/1': bad.append(f"{name}: record id {rec.get('record')}")
    if not rec.get('name'): bad.append(f"{name}: no name")
    if rec.get('city')!='abu-dhabi': bad.append(f"{name}: city {rec.get('city')}")
    if rec.get('city_slug')!='abu-dhabi': bad.append(f"{name}: city_slug")
    fd=rec.get('food_drink_checks',{})
    for k in ('venue_catering','delivery_allowed','alcohol_allowed'):
        if k not in fd: bad.append(f"{name}: food_drink_checks missing {k}")
    if 'transit' not in rec: bad.append(f"{name}: no transit")
    vs=rec.get('venue_status')
    if vs=='open': open_n+=1
    elif vs=='closed': closed_n+=1
    else: bad.append(f"{name}: venue_status {vs}")
    # coordinates
    lat,lon=rec.get('latitude'),rec.get('longitude')
    geo=rec.get('geo',{})
    if lat is not None:
        if not isinstance(lat,(int,float)) or not isinstance(lon,(int,float)): bad.append(f"{name}: coords not numbers")
        if geo.get('lat')!=lat or geo.get('lon')!=lon: bad.append(f"{name}: geo lat/lon mismatch record")
    else:
        if not geo.get('failed_lookups'): bad.append(f"{name}: null coords without failed_lookups")
    # capture existence (skip wall-annotated paths) + quote probes (value tokens in cited capture)
    for s in all_strings(rec):
        for m in re.finditer(r'captures/[\w\-./]+\.(?:html|pdf|json|tsv|txt)',s):
            rel=m.group(0)
            after=s[m.end():m.end()+12]
            if after.startswith(' [wall'): continue
            if not os.path.exists(os.path.join(BASE,rel)): missing.add(rel)
    for entry in rec.get('capacity_public_stated',[]):
        cap=entry.get('capture'); val=entry.get('capacity','')
        if not cap or not val: continue
        txt=captext(cap); rw=rawtext(cap)
        if txt is None and rw is None:
            qfail.append(f"{name}: cited capture {cap} missing"); continue
        tn=re.sub(r'\s+',' ',txt or '').lower()
        rn=re.sub(r'\s+',' ',rw or '').lower().replace('\\"','"')
        toks=[]
        for t in re.findall(r'\d[\d,]*\.?\d*',val):
            t=t.strip(',.')
            if len(t.replace(',','').replace('.',''))>=2: toks.append(t)
        qtotal+=1
        miss=[t for t in toks if t.lower() not in tn and t.replace(',','').lower() not in tn
              and t.lower() not in rn and t.replace(',','').lower() not in rn]
        if miss:
            qfail.append(f"{name}: value tokens not in {cap}: {miss[:4]} :: {val[:60]}")
print(f"open={open_n} closed={closed_n}")
print(f"missing capture files: {len(missing)}")
for m in sorted(missing): print('  MISS',m)
print(f"quote probes: {qtotal} run, {len(qfail)} failed")
for f in qfail[:20]: print('  QFAIL',f)
if bad:
    print('STRUCTURAL FAILURES:',len(bad))
    for b in bad[:30]: print('  ',b)
    sys.exit(1)
print('ALL STRUCTURAL CHECKS PASS')
sys.exit(0)
