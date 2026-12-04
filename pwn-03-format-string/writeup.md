# Format String

- **Categoría:** Pwn — 100 pts
- **Autor:** emanuelle
- **Servicio:** `nc chals.tropicalhunters.com 9004`
- **Flag:** `TH{VlLhSX4IY89DXTZoBZAk3gml}`

## Vulnerabilidad

El binario lee un mensaje con `fgets` y lo entrega directamente a `printf`:

```c
fgets(message, 0x40, stdin);
printf(message);
scanf("%x %x", &submitted_key1, &submitted_key2);
```

Las dos claves requeridas permanecen como argumentos variádicos de la llamada vulnerable a `printf`.

## Explotación

Como `key1` y `key2` están en los registros de argumentos variádicos, el mensaje siguiente las imprime en hexadecimal:

```text
%x %x
```

El servicio devolvió:

```text
13579922 373f35c2
```

Esos mismos valores se envían como segunda línea:

```text
13579922 373f35c2
```

## Causa raíz y mitigación

Nunca se debe utilizar input como formato. La llamada segura es:

```c
printf("%s", message);
```

Además, los secretos no deben convivir en argumentos o memoria accesibles desde una función de formato vulnerable.
