# Superficies cuádricas · Reox Lab v1.0.0

Una cuádrica se obtiene al igualar a cero un polinomio de segundo grado en tres variables. Se representan seis casos con los ejes principales alineados con los ejes coordenados. Al restar el término cuadrático en z en la ecuación del elipsoide se obtiene un hiperboloide de una hoja. El signo por sí solo no determina la superficie. También se requiere conocer los términos lineales y la constante.

## Modelo y medición

Se fijaron a = 2, b = 3 y c = 4, donde a, b y c son los parámetros asociados a los ejes x, y y z, respectivamente. Las coordenadas son adimensionales. En las expresiones siguientes se emplean X = x/a, Y = y/b y Z = z/c, donde las mayúsculas indican coordenadas normalizadas.

| Superficie | Forma canónica | Intervalo representado |
|---|---|---|
| Elipsoide | X² + Y² + Z² = 1 | latitud de −π/2 a π/2 |
| Hiperboloide de una hoja | X² + Y² − Z² = 1 | parámetro hiperbólico de −0,8 a 0,8 |
| Hiperboloide de dos hojas | Z² − X² − Y² = 1 | parámetro hiperbólico de 0 a 0,48 por hoja |
| Paraboloide elíptico | z = X² + Y² | radio normalizado de 0 a 1,38 |
| Paraboloide hiperbólico | z = X² − Y² | X e Y de −1,1 a 1,1 |
| Cono elíptico | X² + Y² = Z² | Z de −1 a 1 |

Cada bloque contiene 49 filas y 97 columnas. Salvo en la silla, se recorre el azimut de 0 a 2π radianes. Se dibuja una de cada dos filas y una de cada cuatro columnas. La cámara ortográfica de Matplotlib se eleva 19° y gira 11° por segundo desde −62°. Se conserva la escala de 94 píxeles por unidad. Pillow compone los trazos a doble resolución y atenúa los segmentos posteriores. Las superficies abiertas se recortan en el dominio paramétrico.

En [las mediciones](resultados/cifras.json) se obtiene un residuo absoluto máximo de 8,88 × 10⁻¹⁶ al sustituir cada nodo en su ecuación. Los extremos interiores de las hojas se ubican en z = −4 y z = 4, donde x e y se anulan. Se midió una separación de 8 unidades. El valor coincide con el doble de c. Las seis formas ilustran una familia que admite infinitas variaciones de sus parámetros.

## Examen de jefe final

Se asignan 20 puntos a cada problema. Se pide identificar la superficie, localizar su centro o vértice y determinar el área encerrada por el corte indicado. En cada caso x, y y z son coordenadas cartesianas y el área se expresa en unidades cuadradas.

1. Se completa el cuadrado en 4x² + 9y² + 16z² − 16x + 18y − 119 = 0. Se obtiene 4(x − 2)² + 9(y + 1)² + 16z² = 144, donde el centro del elipsoide es (2, −1, 0). Los semiejes son 6, 4 y 3. En z = 0 el área es 24π.
2. Se comparan x²/9 + y²/4 − z²/16 = 1 y z²/16 − x²/9 − y²/4 = 1, donde los parámetros transversales se intercambian respecto al vídeo. Ambos hiperboloides se centran en el origen. El de una hoja encierra 6π en z = 0. El de dos hojas tiene vértices en (0, 0, ±4) y encierra 18π en z = 8.
3. En z = x²/4 + y²/9 − 2, el término independiente desplaza el vértice del paraboloide elíptico a (0, 0, −2). En z = 0 se obtiene una elipse de semiejes 2√2 y 3√2, con área 12π. En el vídeo se conserva el vértice en el origen.
4. En z = x²/4 − y²/9, los signos opuestos producen una silla en el origen. En z = 0 se obtienen las rectas y = ±3x/2, donde las pendientes tienen signos opuestos. No se delimita una región acotada.
5. En x²/4 + y²/9 = z²/16, el origen es el vértice del cono elíptico. Para z = 4 se obtiene una elipse de semiejes 2 y 3. Su área es 6π.

Para cada elipse se calcula A = πpq, donde p y q son los semiejes del corte. Se verifica el resultado mediante integración numérica de x respecto de y sobre el contorno orientado en sentido antihorario. Se comprueban también los residuos por sustitución en las ecuaciones originales.

## Reproducción en Magi

Se requieren Python 3, NumPy, Pillow, Matplotlib, pytest, Fontconfig, Montserrat o DejaVu Sans y FFmpeg con libx264 y AAC. Se utilizó el archivo local `~/musica-reoxlab/reoxlab-tema-ambiente-45s-norm.wav`. Se selecciona mediante el residuo módulo tres del MD5 de `superficies-cuadricas`, en el orden epica, ambiente, pulso.

```bash
export MPLCONFIGDIR=/tmp/mpl
python3 -m scripts.modelo
python3 -m scripts.render
python3 -m scripts.revisar
python3 -m pytest -q
ffprobe -v error -show_streams superficies-cuadricas-9x16-v100.mp4
ffmpeg -i superficies-cuadricas-9x16-v100.mp4 -vn -af volumedetect -f null -
```

Se generan el MP4 y la portada en la raíz. Los PNG de inspección se conservan en frames/ y quedan fuera de Git. Los textos de publicación quedan sujetos a revisión de Francisco.
