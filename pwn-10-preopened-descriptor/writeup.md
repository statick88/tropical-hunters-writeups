# Preopened Descriptor

- **Categoría:** Pwn — 100 pts
- **Autor:** emanuelle
- **Servicio:** `nc chals.tropicalhunters.com 9011`
- **Flag:** `TH{5KZMjn51mOCC2bjnTxCVJpfq}`

## Vulnerabilidad

El programa ya abre `FLAG_FILE` antes de recibir input y fuerza su descriptor a `7`:

```c
FILE *flag = fopen(flag_path, "r");
int fd = fileno(flag);
dup2(fd, 7);
```

Luego acepta un descriptor entre 3 y 9 y llama a `read` sobre el valor elegido.

## Explotación

La entrada correcta es:

```text
7
```

El descriptor 7 ya referencia el archivo secreto, por lo que el `read` imprime su contenido.

## Mitigación

Los descriptores que contienen secretos no deben permanecer disponibles para entradas controladas por usuarios. Cerrar el descriptor, restringir el selector a recursos permitidos y evitar usar números de descriptor como una API de usuario.
