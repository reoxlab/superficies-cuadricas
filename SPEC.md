# SPEC — Superficies cuádricas v1.0.0

## Contexto

Vídeo nuevo Reox Lab. Reel fuente: Instagram
`https://www.instagram.com/reel/Dgsibx3O3iy/` de **unpocodetodo**
(@unpocodetodoinf), publicado 8 dic 2026, verificado por
navegador 8 dic 2026 12:00–12:02. Tema: las superficies
cuádricas, «una ecuación, infinitas formas», con un examen de
jefe final de 5 problemas.

El reel es una animación 3D pregrabada en 7 láminas: 6
superficies como malla de alambre de colores sobre fondo negro,
girando lento con ejes x, y, z, y una hoja de examen final.

**Agendado vie 2 abr 2027 19:00 CST en las 5 redes** (primer
hueco libre tras penetracion-tres-materiales, 1 abr; aprobado
por Francisco 8 dic 2026 12:04, con matplotlib).

Repo: `/home/rixuko/superficies-cuadricas` (rama `dev`, remoto
`origin` Gitea `fpena/superficies-cuadricas`, espejo GitHub
`reoxlab/superficies-cuadricas`). Todo en Skynet (agy en Skynet
construye y renderiza directo; el piloto a Magi se abandonó el
8 dic 2026).

## Las 6 superficies (ecuaciones canónicas)

| # | Superficie | Ecuación canónica | Color en el reel |
|---|---|---|---|
| 1 | Elipsoide | x²/a² + y²/b² + z²/c² = 1 | rojo |
| 2 | Hiperboloide de una hoja | x²/a² + y²/b² − z²/c² = 1 | cian |
| 3 | Hiperboloide de dos hojas | z²/c² − x²/a² − y²/b² = 1 | morado |
| 4 | Paraboloide elíptico («el cuenco») | z = x²/a² + y²/b² | dorado |
| 5 | Paraboloide hiperbólico («la silla») | z = x²/a² − y²/b² | azul |
| 6 | Cono elíptico | x²/a² + y²/b² = z²/c² | rojo |

**Valores de a, b, c a fijar en el repo** (p. ej. 2, 3, 4,
distintos entre sí para que la forma no sea de revolución);
resolución de malla y velocidad de giro a fijar en el repo.
El paraboloide elíptico del reel lleva un desplazamiento
(z + 2 = ...); el repo fija el vértice en su forma canónica
(z = x²/a² + y²/b²) y lo dice en pantalla si se usa el
desplazado.

## Render: matplotlib 3D (NO turtle)

Francisco pidió primero turtle (8 dic 12:00) y el 8 dic 12:04
aceptó matplotlib tras la recomendación: turtle es 2D, su 3D es
una proyección manual sin profundidad ni relleno, y para 45 s
(1.350 fotogramas) es lento. Matplotlib 3D (`mplot3d`, ya
instalado en el venv de Skynet) da proyección real, malla de
alambre, ejes, ecuaciones y render rápido fotograma a
fotograma.

**El efecto turtle se conserva:** la malla se revela
progresivamente renglón por renglón, como si se dibujara sola,
en vez de aparecer completa de golpe. Render offline
fotograma a fotograma, ensamblado con ffmpeg a 30 fps.

## El examen de jefe final

El reel cierra con un examen ficticio de 5 problemas (100
puntos). El vídeo lo usa como gancho de cierre («¿lo
resuelves?»). **Las soluciones se calculan y verifican en el
repo** (completar cuadrados, centros, semiejes, secciones y
áreas); no se copian del reel. Las 5 ecuaciones del examen
(elipsoide 4x² + 9y² + 16z² − 16x + 18y − 119 = 0; los dos
hiperboloides x²/9 + y²/4 − z²/16 = 1 y su gemelo; paraboloide
elíptico z = x²/4 + y²/9 − 2; paraboloide hiperbólico
z = x²/4 − y²/9; cono x²/4 + y²/9 = z²/16) quedan en el repo y
en la descripción, con sus soluciones verificadas.

## Entrega

- Vídeo: `out/superficies-cuadricas-9x16-v100.mp4`, **45,0 s
  exactos**, 1080×1920, 30 fps, h264, **con pista de audio
  real** (música CC0, sin voz genérica, sin narración).
- Español en pantalla, unidades SI (sin unidades aquí: son
  formas puras, a, b, c en unidades arbitrarias), **una cifra
  por plano**.
- Sin leyenda de crédito al autor original en el vídeo.
- Toda función nueva o tocada lleva comentario/docstring en
  español.
- Tests en verde (pytest del proyecto).
- Commit en `dev` + push a `origin/dev`. Informe con HEAD, tests,
  md5 del vídeo y números medidos.

## Esqueleto maestro (45 s, guía §2.3)

Capas fijas: logo v2 (gráfico, no solo texto) en cabecera desde el
fotograma 0 junto a `REOX LAB`; pastilla «Simulado con Python»
bajo la cabecera (y ≈ 130–200); simulación a cuadro completo 9:16,
paneles grandes, sin aire vacío; música CC0; zonas seguras libres.

1. **0–3 s — Gancho:** el elipsoide YA dibujándose desde el
   fotograma 0 (la malla revelándose renglón por renglón),
   con la pregunta en grande encima (1 línea): «¿Una ecuación,
   infinitas formas?». Cero código. Nada de portada estática.
2. **3–10 s — Referencia:** el elipsoide completo, girando, con
   su ecuación canónica; se señala la región de interés (los
   tres semiejes a, b, c) y la condición que se va a variar
   (los signos de la ecuación).
3. **10–20 s — Cambio:** se cambia un signo con el mismo
   encuadre y la misma escala (elipsoide → hiperboloide de una
   hoja); se ve cómo la forma se abre.
4. **20–24 s — Núcleo técnico:** sobre la simulación, fragmento
   FIJO de 1–6 líneas clave, letra grande, del código real de
   la malla (p. ej. la parametrización y la proyección 3D de
   matplotlib). El archivo completo queda en el repo y
   enlazado en la descripción.
5. **24–36 s — Contraste:** las 6 superficies con la misma
   escala y el mismo giro; se señala dónde divergen (una hoja
   conectada contra dos hojas separadas; cuenco contra silla).
6. **36–42 s — Veredicto:** se responde la pregunta inicial con
   la tabla de clasificación: la forma se lee en los signos de
   la ecuación canónica. Cierre con el examen de jefe final:
   5 problemas, 100 puntos, «¿lo resuelves?».
7. **42–45 s — Tarjeta final (3 s, diseño único):** fondo vino
   `#80001E`, «¡Suscríbete!» en dorado, lema «Ciencia y
   tecnología sin humo» en blanco, `@reoxlab` en dorado. Solo
   al final.

## Render

Matplotlib 3D en Python (numpy + mplot3d) con el venv del
proyecto en Skynet. Una superficie por plano, giro lento
continuo, malla de alambre con revelado progresivo, ejes x, y, z
visibles, ecuación en pantalla. Añadir tests: duración 45,0 s;
1080×1920; 30 fps; pista de audio presente; primer fotograma
con la malla dibujándose (no portada); tarjeta final solo en los
últimos 3 s; las 6 ecuaciones canónicas renderizan sin error y
las 5 soluciones del examen verifican contra cálculo
independiente.

## Verificación antes de entregar

- `ffprobe`: 1080×1920, 30 fps, 45,0 s, pista de audio presente.
- Fotogramas leídos: t≈0 (gancho dibujándose), t≈22 (núcleo
  técnico), t≈39 (veredicto), t≈43,5 (tarjeta).
- `md5sum` del vídeo anotado en el informe.
- `git log --oneline -3` y `git status` limpio tras el push;
  HEAD = origin/dev.
- Crons (SOLO tras verificar): crear los 3 crons (IG/Threads
  2 abr 19:00; FB/YT y X, programar vie 5 mar 19:00/19:15).
