# Respaldo Olvidado

- **Plataforma:** Tropical Hunters
- **Categoría:** Web
- **Puntos:** 200
- **ID CTFd:** 3
- **Dificultad:** medium
- **Instancia:** `http://chals.tropicalhunters.com:9014`
- **Autor:** spiedra

## Enunciado

> La Cooperativa Cafetalera Cerro Verde (Coopecerro Verde) tiene un repositorio de
> documentos para sus socios. Por seguridad, el servidor solo entrega archivos
> Markdown y PDF.
>
> Alguien de Ventas dejó un respaldo donde no debía. Encuéntralo y léelo.

## Datos de la instancia

| Dato | Valor |
| --- | --- |
| Portada | `GET /` (7919 B) — login falso; `static/app.js` solo empuja a `/ftp/` |
| Índice | `GET /ftp/` (1169 B) — HTML **custom**, lista exactamente 5 archivos |
| Estáticos | `GET /static/app.js` (508 B), `GET /static/style.css` (7664 B) |
| Filtro | extensión `.md` / `.pdf` (case-sensitive, `endswith` sobre la ruta decodificada sin query string) |
| Comportamiento | check corre **antes** de existencia: 403 = rechazado, 404 = pasó el check y no existe |
| Archivos | ninguno |
| Pistas | ninguna (`hints: []`) |

### Archivos publicados en `/ftp/`

| Archivo | Bytes | mtime |
| --- | --- | --- |
| `acta_asamblea_2025.md` | 575 | 2026-08-02 09:14 |
| `aviso_legal.md` | 228 | 2024-01-15 11:02 |
| `cupones_2025.md` | 341 | 2025-11-21 08:05 |
| `manual_secado_guardiola.pdf` | 1055 (índice: `1.0K`) | 2026-09-15 08:30 |
| `precios_cosecha_2025.md` | 263 | 2026-10-28 14:05 |
