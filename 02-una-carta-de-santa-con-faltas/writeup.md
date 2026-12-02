# 02 — Una carta de Santa… con faltas

- **Categoría:** forensics
- **Dificultad:** muy fácil
- **Puntos:** 50
- **Autor:** nightwing
- **Flag:** `TH{santa_no_escribe_con_i_mayuscula_46}`
- **Pieza:** Pieza 02/24 → `regresó`

## Enunciado

Un correo "de Santa" pide a los elfos reiniciar sus claves antes de la medianoche,
y varios ya abrieron el adjunto. Hay que revisar el correo completo, de punta a
punta: quién lo mandó de verdad, desde dónde salió y qué dejaron escondido los
autores.

Archivo: `correo_santa.eml`.

**Pista:** Leé el remitente letra por letra.

## Resolución

### 1. Leer los cabeceros, no el saludo

Un `.eml` es RFC 5322: los cabeceros mienten menos que el cuerpo. El remitente
real se ve aquí:

```
From:            "Santa Claus" <santa@taIlerdesanta.lat>
Return-Path:     <santa@taIlerdesanta.lat>
Delivered-To:    elfos@tallerdesanta.lat
```

**Pista letra por letra:** `taIlerdesanta.lat` lleva una **`I` mayúscula** donde
debería ir la `i` de `tallerdesanta.lat`. Es el mismo typosquat del reto 01 —
la misma pandilla, el mismo truco. El nombre mostrado `Santa Claus` es maquillaje;
el dominio del sobre es la verdad.

```python
import email

m = email.message_from_file(open("correo_santa.eml"))
print(m["From"])
# "Santa Claus" <santa@taIlerdesanta.lat>
```

### 2. Rastrear la ruta del correo

Los dos `Received` cuentan la historia completa:

```
from correo.taIlerdesanta.lat (unknown [198.51.100.24])
    by mx1.tallerdesanta.lat (Postfix) with ESMTP id 7C1D24A0B1
```

- **Origen:** `correo.taIlerdesanta.lat`, IP `198.51.100.24` — rango de
  documentación (TEST-NET-2), no un servidor real del Polo Norte.
- **Destino:** el taller legítimo `tallerdesanta.lat` sí lo recibió, porque el
  atacante apunta a él.
- El `Message-ID` también firma el dominio falso:
  `<20261201211409.2412@correo.taIlerdesanta.lat>`.

### 3. No dejarse engañar por SPF

```
Authentication-Results: mx1.tallerdesanta.lat;
    spf=pass smtp.mailfrom=taIlerdesanta.lat;
    dkim=none; dmarc=none header.from=taIlerdesanta.lat
```

**`spf=pass` no significa "legítimo".** Significa que quien envió estaba
autorizado *por el dominio que él mismo declaró* — `taIlerdesanta.lat`, el dominio
del atacante. Y con `dkim=none` y `dmarc=none` no hay ninguna autenticación que
atar el correo al taller real. La autenticación pasó en la casa equivocada.

### 4. El cuerpo confirma el disfraz

El texto tiene faltas sistemáticas que Santa nunca cometería: `escrivo`,
`detecto`, `segurida`, `Abri`, `travajo`. Además pide usuario, clave actual y
clave nueva — una **forma de robo de credenciales** pura, alojada en el adjunto
`Reinicio_Clave.html`, sin `action` ni destino: los datos se quedan en la página.

```python
for p in m.walk():
    if p.get_content_type() == "text/html":
        html = p.get_payload(decode=True).decode("utf-8")
```

### 5. La firma escondida

Los autores dejaron su rastro en un comentario HTML — el lugar clásico donde se
esconde lo que no debe verse:

```html
<!--
  nota interna (no borrar):
  lote de diciembre listo, mandar las claves al jefe.
  kit: TH{santa_no_escribe_con_i_mayuscula_46}
  Pieza 02/24: regresó
  -- Los Traviesos ^^
-->
```

```python
import re
print(re.search(r"kit:\s*(TH\{[^}]+\})", html).group(1))
```

## Aprendizajes

- **Leé el remitente carácter por carácter.** El nombre mostrado es cosmético;
  el dominio del `From` y del `Return-Path` es la identidad. Un solo byte
  distinto (`I` vs `i`) separa al taller real del typosquat.
- **`spf=pass` no es un certificado de confianza.** SPF valida la relación
  remitente-dominio *declarado*; un atacante controla su propio dominio y hace
  pasar su propio SPF. Con `dkim=none` y `dmarc=none` no hay anclaje al dominio
  legítimo.
- **Los comentarios HTML son adjuntos con disfraz.** El `<!-- ... -->` es texto
  plano visible para cualquiera que abra el archivo: revisar adjuntos de punta a
  punta incluye lo que el navegador no muestra.
- **Autenticación ≠ legitimidad.** Combina cabeceros de ruta, dominio y
  coherencia interna; ninguna señal sola basta.
