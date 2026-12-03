# Writeup — Carné de Socio (reto 40)

**Flag:** `TH{bienvenida_dona_chepa_23}`

## Idea

El servidor autentica los carnés con JWT **RS256** y el enunciado insiste en que
"firmados con RSA, así que nadie los puede falsificar... ¿verdad?" — la pista
clásica de la **confusión de algoritmos RS256 → HS256**: si la implementación
elige el algoritmo desde el header del token en vez de fijarlo, podemos firmar
nosotros mismos un token usando la **clave pública** como secreto HMAC.

## Paso a paso

1. **Login de invitado** (`POST /api/ingresar-invitado`) para obtener un JWT
   legítimo y leer su estructura:

   ```json
   {"typ":"JWT","alg":"RS256","kid":"KmhhbBtgKvMf37-B20YW3TrkzsDFZPBgDgn1S0xsq4"}
   {"iss":"http://chals.tropicalhunters.com:9013",
    "data":{"correo":"invitado@sodalanegra.test","rol":"invitado"},"iat":...}
   ```

2. **`GET /api/perfil`** como invitado: el `mensaje` dice
   *"Recompensa del club: solo Doña Chepa, la dueña, la puede ver."* — objetivo
   confirmado: `dona.chepa@sodalanegra.test` con `rol: "dueña"`.

3. **Buscar la clave pública.** `/.well-known/jwks.json`, `/jwks.json`, etc. dan
   404, pero `GET /.well-known/openid-configuration` (descubierto por fuzzing)
   revela el OIDC completo:

   ```json
   {"issuer": "...", "jwks_uri": "http://chals.tropicalhunters.com:9013/oauth/jwks", ...}
   ```

   `GET /oauth/jwks` devuelve la clave RSA (`n`, `e`, `kid`).

4. **Ataque RS256→HS256:**
   - Reconstruir el PEM `SubjectPublicKeyInfo` a partir de `n` y `e`.
   - Armar header `{"typ":"JWT","alg":"HS256","kid":"<kid del JWKS>"}` y payload
     `{"iss":"http://chals.tropicalhunters.com:9013","data":{"correo":"dona.chepa@sodalanegra.test","rol":"dueña"},"iat":...}`.
   - Firmar `base64(header) + "." + base64(payload)` con **HMAC-SHA256 usando el
     PEM como secreto**.

5. **Enviar el carné falsificado:** `GET /api/perfil` con
   `Cookie: soda_carne=<token>` → 200 con el perfil de Doña Chepa:

   ```json
   {"correo": "dona.chepa@sodalanegra.test", "rol": "dueña",
    "nombre": "Josefa “Chepa” Rojas", "nivel": "Dueña", "numero": "0001",
    "puntos": 1840, "visitas": [...],
    "mensaje": "Bienvenida, Doña Chepa. Clave de la caja fuerte del club: TH{bienvenida_dona_chepa_23}"}
   ```

## Variantes que NO funcionan

- `alg:none` (con o sin kid, `None`/`NONE`) → 401.
- `jwk` embebido en el header, `jku` apuntando a rutas internas → 401.
- `kid` con path traversal (`../../etc/passwd`) → 401 (el kid se usa como
  identificador, no como ruta).
- HS256 con secretos obvios (`sodalanegra`, `carnet`, el `kid`…) → 401.
- El PEM sin saltos de línea o con CRLF → 401 (el secreto exacto es el PEM
  con `\n` final, formato estándar `SubjectPublicKeyInfo`).

## Lección

Fijar el algoritmo en el servidor (`RS256` en duro) y rechazar tokens cuyo
`alg` no coincida; nunca derivar el método de verificación del header del
token. Publicar el JWKS no es el problema — confiar en él *y* en el header
del atacante sí lo es.
