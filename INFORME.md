# Verificación de superficies-cuadricas v1.0.0

Se verificó en Magi el HEAD de entrega `4baea87812ceac9d454a8d1ac351972955848832` de la rama dev. El commit posterior agrega únicamente este informe. Se obtiene el identificador del cierre con `git rev-parse HEAD`.

## Archivo y sonido

El MD5 de `superficies-cuadricas-9x16-v100.mp4` es `ebf6c8339977f8cd599061c255891676`. Se registró la salida de ffprobe en [resultados/ffprobe.json](resultados/ffprobe.json). Se obtuvieron 1350 fotogramas H.264 de 1080 × 1920 a 30/1 fps. Tanto el vídeo como el audio AAC estéreo de 48 kHz duran 45,000000 s.

Se seleccionó la variante ambiente, índice 1 del hash del nombre. Se utilizó la pista propia CC0 1.0 normalizada. Con volumedetect sobre el AAC decodificado se midieron −15,8 dB de volumen medio y −1,0 dB de volumen máximo.

## Validación

Se obtuvo `14 passed` con pytest. Se verificaron las seis parametrizaciones, los cinco problemas, las ecuaciones renderizadas, el formato, el movimiento inicial y el corte a la tarjeta en el fotograma 1260. Se ejecutó Graphify local con la opción --code-only.

Se inspeccionaron los PNG extraídos del MP4 a los 0, 6, 22, 30, 39 y 43,5 s. Se observó el trazado parcial inicial, los semiejes, las tres líneas fijas de Python, el cuenco, la clasificación con el reto y la tarjeta vino. Se revisó la portada obtenida a los 30,9 s. Los PNG intermedios quedan en frames/.

Se midieron semiejes de 2, 3 y 4 unidades y una separación entre vértices de 8 unidades. El residuo absoluto máximo fue de 8,88 × 10⁻¹⁶. Se muestran seis formas. Los cinco problemas y los 100 puntos corresponden al diseño del examen. Los resultados por corte se conservan en [resultados/cifras.json](resultados/cifras.json).

## Ajustes respecto al SPEC

Se siguieron las instrucciones prioritarias de entrega local en la raíz, sin push, crons ni programación. Se dejaron enlaces relativos al código en la descripción de YouTube porque el repositorio carece de remoto público configurado. Se añadió TikTok a los textos.

Se empleó la matriz ortográfica de mplot3d y se rasterizaron las líneas con Pillow para controlar el revelado y la profundidad. La atenuación por profundidad es aproximada y se conservan visibles las líneas posteriores. Se añadió la distancia medida en el plano de dos hojas. El veredicto distingue también la constante para separar el cono del hiperboloide. Los 5 problemas y los 100 puntos se muestran en intervalos consecutivos. Se eligieron cortes horizontales concretos porque el SPEC no fijaba las alturas.
