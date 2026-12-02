# 01 — Tu aguinaldo está retenido

- **Categoría:** misc
- **Dificultad:** muy fácil
- **Puntos:** 50
- **Autor:** nightwing
- **Flag:** `TH{los_enlaces_cortos_tambien_mienten_30}`
- **Pieza:** Pieza 01/24 → `Santa`

## Enunciado

Dos archivos de entrada:

- `sms_elfos.txt` — SMS reenviados por el personal del taller.
- `chlat_export.csv` — registro completo del acortador `ch.lat`.

La pregunta: ¿a dónde lleva de verdad el enlace corto del SMS de phishing y qué
llevaba en la maleta quien lo armó?

## Resolución

### 1. Aislar el mensaje con cebo

De todos los SMS reenviados, solo uno trae el cebo y un enlace corto:

```
[2026-12-01 19:52] De: TALLER-PAGOS
TALLER: Tu aguinaldo está retenido, confirmá aquí: ch.lat/Ag24 antes de las 23:59 o se pierde.
```

Código objetivo: **`Ag24`**.

### 2. Seguir la cadena de redirecciones, no una sola consulta

`chlat_export.csv` mapea `codigo,destino,creado`. Los acortadores se encadenan,
así que hay que seguir el código hasta que deje de aparecer un destino `ch.lat`:

| código | destino |
|--------|---------|
| `Ag24` | `https://ch.lat/q7Rz` |
| `q7Rz` | `https://ch.lat/Tw9k` |
| `Tw9k` | `https://taIlerdesanta.lat/aguinaldo/confirmar?ref=…` |

```python
import csv

idx = {r["codigo"]: r["destino"] for r in csv.DictReader(open("chlat_export.csv"))}

codigo = "Ag24"
while (destino := idx.get(codigo)) and "ch.lat/" in destino:
    print(codigo, "->", destino)
    codigo = destino.rsplit("/", 1)[1]
print(codigo, "->", destino)
```

### 3. Leer el destino con lupa

Dos trampas viven en la URL final:

1. **Host homógrafo.** El host es `taIlerdesanta.lat` — `I` **mayúscula** en
   lugar de la `i` minúscula del taller legítimo `tallerdesanta.lat`. Un
   typosquat, no el dominio real.
2. **Payload percent-encoded.** El parámetro `ref` viene codificado. Se decodifica
   con un decodificador de URLs, nunca a ojo:

```
ref = rumbo=sur; kit=TH{los_enlaces_cortos_tambien_mienten_30}; Pieza 01/24: Santa; -- Los Traviesos
```

```python
from urllib.parse import urlsplit, parse_qs, unquote

final = "https://taIlerdesanta.lat/aguinaldo/confirmar?ref=%72%75%6D%62%6F%3D..."
print(unquote(parse_qs(urlsplit(final).query)["ref"][0]))
```

### 4. Extraer lo que importa

El parámetro `kit` es la maleta:

- `rumbo=sur` — pista de navegación para el meta-reto.
- `kit=TH{los_enlaces_cortos_tambien_mienten_30}` — **la flag**.
- `Pieza 01/24: Santa` — la pieza para el rompecabezas del 24 de diciembre.

## Aprendizajes

- **Los acortadores se encadenan.** Una consulta da una redirección, no una
  respuesta. Sigue la cadena hasta que el destino deje de ser un enlace corto.
- **Decodificar, no mirar.** Leer percent-encoded a ojo hace que se pierdan
  caracteres; la flag completa vive dentro de ese parámetro.
- **Los hostnames mienten.** Compara el host de destino con el dominio legítimo
  carácter por carácter: basta con un cambio de mayúscula.
