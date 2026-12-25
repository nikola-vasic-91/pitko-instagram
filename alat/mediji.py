#!/usr/bin/env python3
"""python3 alat/mediji.py DANAS [dana=31] -> JSON {obrisi: [...], dodaj: [...]}
obrisi = fajlovi u repou ciji su svi dani prosli; dodaj = fajlovi za DANAS..DANAS+dana koji fale (putanje od Desktop/Pitko)."""
import json, os, sys, datetime
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = json.load(open(f'{R}/raspored.json'))
danas = sys.argv[1]; dalje = int(sys.argv[2]) if len(sys.argv) > 2 else 31
do = (datetime.date.fromisoformat(danas) + datetime.timedelta(days=dalje)).isoformat()
treba = set()
for m in M:
    if danas <= m['date'] <= do:
        treba |= set(m['objava']['mediji']) | set(m.get('objava2', {}).get('mediji', [])) | ({m['storij']['fajl']} if m['storij']['fajl'] else set())
uRepou = set()
for d, _, fs in os.walk(R):
    for f in fs:
        p = os.path.relpath(os.path.join(d, f), R)
        if p.startswith(('instagram/', 'video/', 'shorts/', 'pesme/')): uRepou.add(p)
print(json.dumps(dict(obrisi=sorted(uRepou - treba), dodaj=sorted(treba - uRepou)), ensure_ascii=False, indent=1))
