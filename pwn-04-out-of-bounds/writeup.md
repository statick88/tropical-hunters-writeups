# Out Of Bounds

- **Categoría:** Pwn — 100 pts
- **Autor:** emanuelle
- **Servicio:** `nc chals.tropicalhunters.com 9005`
- **Flag:** `TH{FCvLQLjjRhkTlGUeehqRp8bm}`

## Vulnerabilidad

El programa valida únicamente el límite superior de un índice:

```c
if (index > 3) fail();
entries[index] = value;
```

Los índices negativos pasan la validación. El arreglo empieza en `rbp-0x1c` y el permiso está justo antes, en `rbp-0x20`.

## Explotación

El índice `-1` apunta al permiso:

```text
rbp - 0x1c + (-1 * 4) = rbp - 0x20
```

La entrada exacta fue:

```text
-1 1337
```

El valor `1337` satisface la comparación contra `0x539` y dispara `print_flag`.

## Mitigación

Validar ambos extremos antes de indexar:

```c
if (index < 0 || index >= ENTRY_COUNT) reject();
```

Los campos de control tampoco deberían compartir una región indexable con datos del usuario.
