# Carné de Socio

- **Plataforma:** Tropical Hunters
- **Categoría:** Web
- **Puntos:** 200
- **ID CTFd:** 40
- **Dificultad:** medium
- **Instancia:** `http://chals.tropicalhunters.com:9013`
- **Autor:** spiedra

## Enunciado

> La Soda La Negra lanzó su club de socios en línea. Cualquiera puede entrar con un
> carné de invitado, pero la recompensa del club solo la ve la dueña, Doña Chepa
> (`dona.chepa@sodalanegra.test`).
>
> Los carnés vienen firmados con RSA, así que nadie los puede falsificar... ¿verdad?
> Consigue un carné a nombre de Doña Chepa.

## Datos de la instancia

| Dato | Valor |
| --- | --- |
| Login invitado | `POST /api/ingresar-invitado` → cookie `soda_carne` (JWT RS256) |
| Perfil | `GET /api/perfil` (requiere cookie válida) |
| JWKS | `GET /oauth/jwks` |
| OIDC | `GET /.well-known/openid-configuration` |
| Login dueña | `POST /api/ingresar` `{correo, clave}` (sin credenciales) |
| Archivos | ninguno |
