# Writeup — Respaldo Olvidado (reto 3)

**Flag:** `TH{cupon_maestro_de_la_cosecha_34}`

## Idea

El enunciado dice que el servidor "solo entrega documentos en formato Markdown
(`.md`) y PDF (`.pdf`)" y que alguien de Ventas **dejó un respaldo donde no
debía**. El índice `/ftp/` lista 5 archivos, todos con esas extensiones.

La pista está en el **acta de la asamblea** (`acta_asamblea_2025.md`, punto 4):

> Ventas publica los cupones del comisariato 2025. Al actualizar el archivo de
> cupones dejó en el servidor la **copia de respaldo del archivo del año pasado**,
> que incluye el **cupón maestro**. Se acuerda borrarla "la otra semana".

Es decir: existe un `cupones_2024` **que no está en el índice** (el índice es un
HTML *custom* y estático, no un listado automático, así que un archivo puede
existir sin aparecer). Y como el filtro de extensión es un `endswith` sobre
`.md`/`.pdf`, un respaldo guardado como `cupones_2024.md.bak` **no es
descargable directamente** → 403.

Hay que saltarse el allowlist.

## Paso a paso

1. **Mapear la superficie.** `GET /` (7919 B, login falso), `/static/app.js`
   (508 B) que solo empuja a `/ftp/`, `/static/style.css` (7664 B) y el índice
   `/ftp/` (1169 B, HTML propio con exactamente 5 filas). Ninguno contiene
   `TH{`.

2. **Leer los 4 `.md` + el PDF.** El acta (arriba) es la única pista real; el
   resto es relleno benigno. No se menciona ningún nombre de archivo de
   respaldo.

3. **Caracterizar el filtro** (403 = rechazo de forma, 404 = pasó el check y no
   existe; el check corre **antes** de la existencia):

   | Petición | Resultado |
   | --- | --- |
   | `/ftp/cupones_2025.md` | 200 (341 B) |
   | `/ftp/cupones_2025.MD` | 403 (case-sensitive) |
   | `/ftp/sub/archivo.md`, `/ftp//…`, `/ftp/./…`, `/ftp/x/../…` | 403 (solo un segmento plano) |
   | `/static/sub/app.js`, `/static//app.js` | 404 (sin normalización) |
   | query string inerte | 200 siempre, índice idéntico (1169 B) |

4. **Encontrar la anomalía `%2500`.** Probando sufijos codificados apareció esto:

   | Petición | Resultado |
   | --- | --- |
   | `/ftp/acta_asamblea_2025.md%2500.md` | **200 / 575 B** — sirve el acta |
   | `/ftp/acta_asamblea_2025.md%2500` (sin `.md` final) | **403** |
   | `/ftp/acta_asamblea_2025.md%00.md` (crudo) | 404 |
   | `/ftp/…%252500…` | 404 (no hay doble `unquote` completo) |

   Eso fija el modelo:

   - El **check** corre sobre la ruta **decodificada una sola vez** y exige que
     termine **literalmente** en `.md` o `.pdf`. Con `%2500` la cadena que ve el
     check es `…%00.md` → termina en `.md` → **pasa**. Con `%2500` *sin* `.md`
     final ve `…%00` → **403**, o sea el truncado ocurre **después** del check.
   - El **lookup** después **trunca en el marcador `%00`** y abre el nombre base
     **con cualquier extensión**.
   - `%00` crudo da 404 (NUL real, no es el mismo camino) y `%252e%252e%252f` da
     404, así que **no hay doble decodificación** ni traversal por esta vía.

5. **Explotar.** El bypass permite leer cualquier archivo plano bajo `/ftp/`
   aunque su extensión no esté en el allowlist. Sondeando nombres de respaldo
   del tema (cupones 2024 / copia / maestro):

   ```
   GET /ftp/cupones_2024.md.bak%2500.md
   ```

   → **200 / 281 B**:

   ```markdown
   # Cupones del comisariato 2024 (RESPALDO - NO PUBLICAR)

   Generados por Ventas para la feria de la cosecha.

   - CAFE-TARRAZU-15  (15 % en abono orgánico)
   - DOTA-SECADOR-10  (10 % en repuestos)
   - LEON-CORTES-20   (20 % en sacos de yute)
   - MAESTRO: TH{cupon_maestro_de_la_cosecha_34}
   ```

6. **Confirmación del filtro:** la misma petición **sin** bypass es 403:

   ```
   GET /ftp/cupones_2024.md.bak   → 403 Forbidden
   GET /ftp/cupones_2024.md.bak%2500.md → 200 OK + flag
   ```

## Variantes que NO funcionan

- **Traversal** (`../`, `%2e%2e%2f`, `%252e%252e%252f`, `..%2f`, rutas a raíz y
  `/static/`): 403 en `/ftp/`, 404 en `/static/` y raíz. Sin doble-decode.
- **Query params** en `/ftp/` (27 claves × 9 valores, GET/POST/HEAD): el índice
  siempre devuelve 1169 B idéntico. No es dinámico.
- **`%3f` / `%23` / `%00` / `;param` / `%2f` / `%2e%2e` / case variants**:
  403 o 404.
- **`/FTP/…`**: 404 (case-sensitive en el prefijo también).
- **Nombres con espacio sin codificar**: 400 Bad Request (Python `http.server`).
  Codificar siempre con `urllib.parse.quote(n, safe="")`.
- **Raíz y `/static/`**: no filtran extensión, pero tampoco sirven el respaldo
  (no está ahí).

## Lecciones

- Un **índice estático no es un listado**: si el HTML lo genera el autor, un
  archivo puede existir sin aparecer. La ausencia en el índice no prueba
  inexistencia.
- **`endswith` sobre la extensión es un allowlist frágil**: no valida el *cuerpo*
  del nombre, solo el sufijo, así que cualquier truco que altere la forma del
  string sin tocar el final lo pasa.
- El orden **check → lookup** se puede sondear con un sufijo que cambie de
  estado entre ambas fases (`%2500` + `.md`): eso revela dónde ocurre cada cosa.
