# Signed Conversion

- **Categoría:** Pwn — 50 pts
- **Autor:** emanuelle
- **Servicio:** `nc chals.tropicalhunters.com 9006`
- **Flag:** `TH{4GNGl3id7znVhQ0uWT3MGxGD}`

## Vulnerabilidad

La cantidad se compara como entero con signo contra el límite de 16 y después se convierte o utiliza como entero sin signo. Por ello un valor negativo pasa el filtro pero se vuelve enorme tras la conversión.

## Explotación

La entrada mínima es:

```text
-1
```

La comprobación signed permite `-1` porque `-1 <= 16`. Al convertirse a un entero sin signo de 32 bits se interpreta como `4294967295`, satisfaciendo la condición asociada a una cantidad muy grande.

## Mitigación

- Mantener un único tipo numérico para validación y uso.
- Validar el rango completo antes de convertir.
- Rechazar explícitamente cantidades negativas cuando el dominio es no negativo.
