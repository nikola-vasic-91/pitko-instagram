#!/usr/bin/env python3
"""python3 alat/buffer_sledece.py POSLEDNJI_DUEAT SADA [koliko=10]
POSLEDNJI_DUEAT = najkasniji dueAt medju zakazanim/poslatim Buffer postovima (ISO sa offsetom, ili 'nema').
SADA = trenutno vreme (ISO sa offsetom). Ispisuje sledece stavke za zakazivanje, redom, sa gotovim URL-ovima i linkom za storij.
Stavka se preskace ako njen medij jos nije u repou (polje 'fali')."""
import json, os, sys, datetime
from zoneinfo import ZoneInfo
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = json.load(open(f'{R}/raspored.json'))
L = {}
for _f in ('linkovi.json', 'linkovi_rucno.json'):
    if os.path.exists(f'{R}/{_f}'): L.update(json.load(open(f'{R}/{_f}')))
TZ = ZoneInfo('Europe/Belgrade'); RAW = 'https://raw.githubusercontent.com/nikola-vasic-91/pitko-instagram/main/'
posl = None if sys.argv[1] == 'nema' else datetime.datetime.fromisoformat(sys.argv[1])
sada = datetime.datetime.fromisoformat(sys.argv[2]); koliko = int(sys.argv[3]) if len(sys.argv) > 3 else 10
def dugi_link(kod):
    """Link na DUGI video (ili spot pesme) za kod kao 'V15' ili 'P01'. Shortsovi se nikad ne biraju."""
    k = [kk for kk in L if kk.startswith(kod + '_') and '_short' not in kk.lower()]
    k.sort(key=lambda kk: (0 if ('SA_ZVUKOM' in kk or '_SPOT' in kk or not kk.endswith('.mp4')) else 1, kk))
    return f'https://youtu.be/{L[k[0]]}' if k else None

out = []
for m in M:
    for deo in ('storij', 'objava', 'objava2'):   # objava2 = optional second post that day
        if deo not in m: continue
        x = m[deo]
        if deo == 'storij' and not x['fajl']: continue
        hh, mm = map(int, x['vreme'].split(':'))
        d = datetime.datetime.fromisoformat(m['date']).replace(hour=hh, minute=mm, tzinfo=TZ)
        if d <= sada or (posl and d <= posl): continue
        fajlovi = x['mediji'] if deo != 'storij' else [x['fajl']]
        it = dict(date=m['date'], deo=deo, dueAt=d.isoformat(), fali=[f for f in fajlovi if not os.path.exists(f'{R}/{f}')])
        if deo != 'storij':
            it.update(tip=x['tip'], tekst=x['opis'], instagram_type='reel' if x['tip'] == 'Reel' else 'post', urls=[RAW + f for f in fajlovi], schedulingType='automatic')
        else:
            link = None
            if x.get('link_za'):
                link = dugi_link(x['link_za'])
            tekst = f"STORIJ: {x['tip'].rstrip('.!?')}.\n{x['uputstvo']}"
            if x.get('link_za'): tekst += f"\nLink: {link}" if link else "\nLink kopiraj sa YouTube-a (Podeli → Kopiraj link)."
            it.update(tip=x['tip'], tekst=tekst, instagram_type='story', urls=[RAW + x['fajl']], link=link, schedulingType='notification')
        out.append(it)
out.sort(key=lambda i: i['dueAt'])
print(json.dumps(out[:koliko], ensure_ascii=False, indent=1))
