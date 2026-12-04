# Tropical Hunters — Soluciones

Registro de resoluciones de **Tropical Hunters**, una CTF costarricense (autora: `nightwing`).

Cada reto vive en su propio directorio con el enunciado original, los archivos
de entrada, un writeup que explica cómo se derivó la flag y un script
reproducible.

## Estructura

```
NN-<slug>/
  reto<N>.md    enunciado original del reto (tal cual, en español)
  <inputs>       archivos de entrada, sin modificar
  writeup.md      razonamiento, comandos y derivación de la flag
  solve.py        script que reproduce la flag (stdlib, sin dependencias)

edulab-NN-<slug>/
  ...             retos del laboratorio paralelo EduLab (no son días del
                  calendario y no entregan pieza)

web-NN-<slug>/
  ...             otros retos web del CTFd que no son días ni EduLab
                  (NN = ID CTFd; no entregan pieza)
```

## Índice

| # | Reto | Categoría | Puntos | Flag | Pieza |
|---|------|-----------|--------|------|-------|
| 01 | Tu aguinaldo está retenido | misc | 50 | `TH{los_enlaces_cortos_tambien_mienten_30}` | Pieza 01/24 — Santa |
| 02 | Una carta de Santa… con faltas | forensics | 50 | `TH{santa_no_escribe_con_i_mayuscula_46}` | Pieza 02/24 — regresó |
| 03 | La juguetería clonada | web | 100 | `TH{la_tienda_clonada_robaba_tarjetas_49}` | Pieza 03/24 — a |
| edulab-01 | EduLab — Las notas de Manuel | web | 100 | `TH{idor_n0tas_privadas_de_manuel}` | — |
| edulab-02 | EduLab — Ascenso a administrador | web | 100 | `TH{jwt_s1n_f1rma_alumno_es_admin}` | — |
| edulab-03 | EduLab — La reseña del profesor | web | 100 | `TH{stored_xss_c0ntexto_del_profesor}` | — |
| edulab-04 | EduLab — El archivo oculto | web | 100 | `TH{path_tr4versal_solucionario_filtrado}` | — |
| web-02 | Pulpería Doña Ana | web | 200 | `TH{fiado_hasta_el_viernes_12}` | — |
| web-03 | Respaldo Olvidado | web | 200 | `TH{cupon_maestro_de_la_cosecha_34}` | — |
| web-40 | Carné de Socio | web | 200 | `TH{bienvenida_dona_chepa_23}` | — |

> Las piezas (01–24) se guardan para el rompecabezas final del 24 de diciembre.
> Los números 01–24 están reservados para los días del calendario; los retos
> EduLab son un laboratorio paralelo y usan prefijo `edulab-`, y los demás retos
> web sin pieza usan prefijo `web-` con su ID CTFd.

## Ejecutar los solve

```sh
python3 03-la-jugueteria-clonada/solve.py   # lee ~/Downloads/visita_tienda.har (ruta sobreescribible)
python3 edulab-01-las-notas-de-manuel/solve.py
python3 edulab-02-ascenso-a-administrador/solve.py
python3 edulab-03-la-resena-del-profesor/solve.py  # [intentos] [segundos]; espera la visita del profesor
python3 edulab-04-el-archivo-oculto/solve.py
python3 web-02-pulperia-dona-ana/solve.py
python3 web-03-respaldo-olvidado/solve.py
python3 web-40-carne-de-socio/solve.py
```

Scripts autocontenidos (solo stdlib): los de EduLab golpean su objetivo en vivo
con `urllib`, el de la juguetería decodifica la captura HAR sin red, el de
Doña Ana hace extracción booleana cegada en vivo contra `:9012`, y el de
Respaldo Olvidado usa sockets crudos contra `:9014` (con `urllib` el `%` del
payload se re-codificaría a `%25` y el bypass dejaría de funcionar). Imprimen
la flag y salen con código 0.

## Convenciones

- Las flags quedan registradas en el writeup después de resolver; los scripts
  las obtienen en vivo.
- Las instancias compartidas se reinician periódicamente, así que IDs y datos
  pueden cambiar entre ejecuciones.
- No se guardan credenciales más allá de las publicadas en el enunciado.
