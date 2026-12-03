# Pulpería Doña Ana

- **Plataforma:** Tropical Hunters
- **Categoría:** Web
- **Puntos:** 200
- **ID CTFd:** 2
- **Dificultad:** medium
- **Instancia:** `http://chals.tropicalhunters.com:9012`
- **Autor:** spiedra

## Enunciado

> Doña Ana por fin puso su pulpería en internet. El catálogo tiene un buscador
> para encontrar el café, la natilla y la salsa sin tener que llamarla.
>
> Dicen que Doña Ana también pasó a la computadora el famoso cuaderno de fiados,
> pero ninguna página lo muestra. Lo que buscas no está en ninguna línea del
> cuaderno, sino en cómo Doña Ana lo armó.

## Datos de la instancia

| Dato | Valor |
| --- | --- |
| Endpoint | `GET /api/productos/buscar?q=<texto>` |
| Respuesta OK | `{"status":"ok","data":[...]}` |
| Respuesta error | `{"error": "No pudimos completar la búsqueda. Intente de nuevo."}` |
| Campos por fila | `id`, `nombre`, `descripcion`, `precio`, `eliminado` |
| Archivos | ninguno |
