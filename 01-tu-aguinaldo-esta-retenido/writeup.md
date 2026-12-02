# 01 — Tu aguinaldo está retenido

- **Category:** misc
- **Difficulty:** very easy
- **Points:** 50
- **Author:** nightwing
- **Flag:** `TH{los_enlaces_cortos_tambien_mienten_30}`
- **Piece:** Pieza 01/24 → `Santa`

## Challenge

Two input files:

- `sms_elfos.txt` — SMS messages forwarded by workshop staff.
- `chlat_export.csv` — full log of the `ch.lat` URL shortener.

The question: where does the short link in the phishing SMS *really* lead, and
what was in the suitcase of whoever built it.

## Solution

### 1. Isolate the phishing message

Of all the forwarded SMS, only one carries the bait and a short link:

```
[2026-12-01 19:52] De: TALLER-PAGOS
TALLER: Tu aguinaldo está retenido, confirmá aquí: ch.lat/Ag24 antes de las 23:59 o se pierde.
```

Target code: **`Ag24`**.

### 2. Follow the redirect chain, not just one lookup

`chlat_export.csv` maps `codigo,destino,creado`. Shorteners get chained, so the
code has to be followed until a non-`ch.lat` destination appears:

| code | destination |
|------|-------------|
| `Ag24` | `https://ch.lat/q7Rz` |
| `q7Rz` | `https://ch.lat/Tw9k` |
| `Tw9k` | `https://taIlerdesanta.lat/aguinaldo/confirmar?ref=…` |

```python
import csv

idx = {r["codigo"]: r["destino"] for r in csv.DictReader(open("chlat_export.csv"))}

code = "Ag24"
while (dest := idx.get(code)) and "ch.lat/" in dest:
    print(code, "->", dest)
    code = dest.rsplit("/", 1)[1]
print(code, "->", dest)
```

### 3. Read the destination carefully

Two traps live in the final URL:

1. **Homograph host.** The host is `taIlerdesanta.lat` — uppercase **`I`**
   instead of the lowercase `i` of the legitimate `tallerdesanta.lat`. A
   typosquat, not the real workshop domain.
2. **Percent-encoded payload.** The `ref` parameter is encoded. Decoding it with
   a URL decoder, never by eye:

```
ref = rumbo=sur; kit=TH{los_enlaces_cortos_tambien_mienten_30}; Pieza 01/24: Santa; -- Los Traviesos
```

```python
from urllib.parse import urlsplit, parse_qs, unquote

final = "https://taIlerdesanta.lat/aguinaldo/confirmar?ref=%72%75%6D%62%6F%3D..."
print(unquote(parse_qs(urlsplit(final).query)["ref"][0]))
```

### 4. Extract what matters

The `kit` parameter is the suitcase:

- `rumbo=sur` — a navigation hint for the meta-challenge.
- `kit=TH{los_enlaces_cortos_tambien_mienten_30}` — **the flag**.
- `Pieza 01/24: Santa` — the piece for the December 24th puzzle.

## Lessons

- **Shorteners chain.** One lookup gives a redirect, not an answer. Follow the
  chain until the destination stops being a short link.
- **Decode, never eyeball.** Reading percent-encoding visually drops characters;
  the whole flag lives inside that parameter.
- **Hostnames lie.** Compare the destination host against the legitimate one
  character by character — one swapped case is enough.
