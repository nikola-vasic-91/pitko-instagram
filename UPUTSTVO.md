# Pitko Instagram – kako radi

Repo je javni hosting medija za Buffer: https://raw.githubusercontent.com/nikola-vasic-91/pitko-instagram/main/<putanja>
(putanje su iste kao od /Users/nikolavasic/Desktop/Pitko na Macu).

- `raspored.json` – ceo plan 8.12.2026–17.10.2027 (objava + storij po danu, vreme, tekst, mediji, uputstvo za nalepnicu; neki dani imaju i `objava2` = druga objava tog dana).
- `linkovi.json` – YouTube ID-jevi videa (kopija iz Utils/youtube/zakazano_log.json, osvežava ga zadatak „mediji“).
- `linkovi_rucno.json` – linkovi koje je korisnica poslala ručno (stari videi bez evidencije); zadatak „mediji“ ga NE menja.
- `stanje.json` – `poslednja_dopuna_medija` (datum).

Dva zakazana zadatka:
1. **Mediji (traži Mac)** – `python3 alat/mediji.py DANAS`: briše prošle fajlove, dodaje sa Maca fajlove za narednih 31 dan,
   osvežava linkovi.json, sažima istoriju (orphan commit + force push). Najviše jednom dnevno.
2. **Buffer (bez Maca)** – nađe najkasniji dueAt među zakazanim/poslatim postovima, pa
   `python3 alat/buffer_sledece.py <taj dueAt|nema> <sada>` i zakazuje redom dok Buffer nema 10 zakazanih
   (besplatni plan). Stavke sa nepraznim „fali“ preskače (i staje tu, da redosled ostane).
