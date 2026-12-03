# CTF — Challenge Solutions

Per-challenge writeups and reproducible solve scripts.

## Layout

| Path | Description |
| --- | --- |
| `reto1/` | EduLab — Las notas de Manuel (Web, IDOR) |
| `reto2/` | JWT `alg=none` — alumno → admin (Web) |
| `reto3/` | La juguetería clonada — exfiltración en HAR (Web) |

Each challenge directory contains:

- `README.md` — writeup: vulnerability, steps, root cause.
- `solve.py` — self-contained script that reproduces the flag.

## Running a solve

```sh
python3 reto1/solve.py
python3 reto2/solve.py
python3 reto3/solve.py   # reads ~/Downloads/visita_tienda.har (path overridable)
```

Scripts are self-contained (stdlib only, no third-party deps): `reto1` and
`reto2` hit their live targets with `urllib`, `reto3` decodes the HAR capture
offline. Each prints the flag on success with exit code 0.

## Conventions

- Flags are recorded in the writeup after the fact; scripts fetch them live.
- Shared lab instances reset periodically, so IDs and data may change between runs.
- No credentials beyond those published in the public challenge statement are stored.
