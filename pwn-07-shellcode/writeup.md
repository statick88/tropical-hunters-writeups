# Shellcode

- **Categoría:** Pwn — 100 pts
- **Autor:** emanuelle
- **Servicio:** `nc chals.tropicalhunters.com 9008`
- **Flag:** `TH{yqKOECqoaUb0RvrUUl83xdlx}`

## Objetivo

El servicio ejecuta hasta 16 bytes de código máquina x86-64 y concede la bandera si el código retorna `0x1337` en `EAX`.

## Explotación

El ABI System V x86-64 devuelve enteros en `EAX`. El shellcode mínimo es:

```asm
mov eax, 0x1337
ret
```

Bytes enviados:

```text
b8 37 13 00 00 c3
```

El payload ocupa seis bytes y vuelve al llamador con el valor exacto requerido.

## Aprendizajes

- El código máquina debe respetar la ABI del llamador, incluso en retos pequeños.
- Ejecutar bytes no confiables en memoria ejecutable es una primitiva de ejecución arbitraria y no debe existir en aplicaciones reales.
