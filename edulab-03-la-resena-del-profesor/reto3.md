# EduLab — La reseña del profesor

- **Plataforma:** Tropical Hunters
- **Categoría:** Web
- **Puntos:** 100
- **ID CTFd:** 48
- **Instancia:** `http://chals.tropicalhunters.com:9015`
- **Autor:** spiedra

## Enunciado

> Publica una reseña que robe la cookie del profesor y la envíe al panel de monitoreo del campus (/api/collect). Luego léela en /exfil y decodifica el token: el premio viaja dentro de la sesión del profesor.

## Datos de la instancia

| Dato | Valor |
| --- | --- |
| Usuario | `ana` |
| Contraseña | `VPJPW5HAYuAUP8uf` |
| Cookie de sesión | `edulab_token` (JWT HS256, sin `exp`) |
| Cookie de bucket | `edulab_sid` (UUID, **HttpOnly**) |
| Curso de prueba | `meteorologia-101` |

## Notas de contexto

- La instancia es compartida y se reinicia cada ~30 minutos: vacía los comentarios
  y los registros de `/api/collect`. Tras cada reinicio hay que volver a loguearse,
  recuperar `edulab_sid` y republicar el payload.
- El `edulab_sid` es HttpOnly, así que el `document.cookie` del victim **no** lo
  incluye: la cookie que se roba es `edulab_token`.
