# Integer Overflow

- **Categoría:** Pwn — 100 pts
- **Autor:** emanuelle
- **Servicio:** `nc chals.tropicalhunters.com 9007`
- **Flag:** `TH{4WlMGgczl5uyXw0HXje5IGQv}`

## Vulnerabilidad

La deuda se almacena en un `uint32_t` y se incrementa con un pago de 0 a 100 sin comprobar desbordamiento. El binario inicializa:

```c
uint32_t debt = 0xfffffff0;
```

## Explotación

El pago correcto es:

```text
16
```

La aritmética de 32 bits produce:

```text
0xfffffff0 + 0x10 = 0x1_00000000 → 0
```

El resultado envuelto satisface el control de deuda saldada.

## Mitigación

Comprobar el overflow antes de sumar, por ejemplo con `__builtin_add_overflow`, o usar una representación que rechace resultados fuera de rango.
