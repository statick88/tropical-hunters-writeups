# EduLab — El archivo oculto

- **Plataforma:** Tropical Hunters
- **Categoría:** Web
- **Puntos:** 100
- **ID CTFd:** 49
- **Instancia:** `http://chals.tropicalhunters.com:9015`
- **Autor:** emanuelle

## Enunciado

> La sección de Materiales del campus EduLab deja descargar archivos del curso
> por nombre (GET /api/materials/download?file=). El catálogo público vive en
> una carpeta, pero hay una carpeta hermana, solucionario/, que la interfaz
> nunca enlaza.
>
> El nombre del archivo se concatena a la ruta sin validación. Escápate del
> catálogo público y lee el solucionario filtrado.
>
> Forma parte del laboratorio EduLab (instancia compartida, se reinicia cada 30
> minutos). Inicia sesión con la cuenta de estudiante ana / VPJPW5HAYuAUP8uf.

## Datos de la instancia

| Dato | Valor |
| --- | --- |
| Usuario | `ana` |
| Contraseña | `VPJPW5HAYuAUP8uf` |
| Cookie de sesión | `edulab_token` (JWT) |
| Cookie de bucket | `edulab_sid` (UUID, HttpOnly) |
| Endpoint | `GET /api/materials/download?file=<nombre>` |
