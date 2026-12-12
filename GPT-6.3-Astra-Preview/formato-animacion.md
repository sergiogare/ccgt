# Formato histórico de la animación

[Metodología CCGT](../README.md) · [Galería de GPT 6.3 Astra Preview](README.md) · [Video de 20 s · 1080p · 24 fps](entrega/Koenigsegg_CCGT.mp4)

Esta página conserva el formato de la demo pública asistida del [Koenigsegg CCGT de 2007](https://www.koenigsegg.com/model/ccgt). La demo se basó en una malla existente y no es comparable con la reconstrucción de memoria en Blender.

## Encargo original

> Haz una animación de un Koenigsegg CCGT de 2007. Empieza con un escenario completamente blanco. Haz que las piezas aparezcan una a una, flotando, y se unan hasta formar el auto completo. Sé riguroso y realista. Puedes usar Blender o cualquier otra herramienta.

## Plano de 20 segundos

Un solo movimiento de cámara recorre el auto desde atrás, pasa por el costado del piloto y termina a tres cuartos de frente. Las acciones se solapan mientras las piezas vuelan hacia su sitio. El [desglose de la escena](escena/secuencia.csv) conserva los tiempos de cada grupo.

| Fotogramas a 24 fps | Acción de referencia |
| --- | --- |
| 1–11 | Blanco puro, sin texto ni piezas visibles |
| 12–111 | Aparecen el monocasco, los bastidores y el V8 |
| 112–207 | Se montan la suspensión, los frenos y el habitáculo |
| 208–320 | Se cierran la carrocería, las puertas y los cristales |
| 321–417 | Encajan las ópticas, el alerón, las ruedas y las tuercas |
| 418–480 | El auto termina de bajar al piso y se encienden las luces |

## Siete cámaras

Las capturas del auto terminado son PNG de 1920 × 1080, con fondo blanco, perspectiva de 56 mm y sensor horizontal de 36 mm. La escena usa metros, con el origen en el piso entre ambos ejes, el frente hacia −Y y la vertical en +Z. El azimut se mide desde −Y hacia +X. La cámara apunta a (0, Y, Z). En la vista superior, el frente queda a la izquierda.

| Archivo en `capturas/` | Azimut | Elevación | Distancia (m) | Y (m) | Z (m) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 01-tres-cuartos.png | 36.5° | 9.2° | 8.04 | −0.211 | 0.517 |
| 02-frente.png | 0° | 5° | 7.20 | −0.080 | 0.540 |
| 03-lateral-izquierdo.png | 90° | 4° | 8.65 | −0.085 | 0.530 |
| 04-tres-cuartos-trasero.png | 140° | 13° | 8.70 | 0.050 | 0.560 |
| 05-trasera.png | 180° | 5° | 7.35 | −0.080 | 0.540 |
| 06-lateral-derecho.png | −90° | 4° | 8.65 | −0.085 | 0.530 |
| 07-superior.png | 90° | 90° | 8.85 | −0.085 | 0.530 |

[Script de cámaras para Blender](scripts/capturas.py) · [Trayectoria y tiempos de cámara](scripts/animacion.py)

El video se entregó en MP4 H.264 de 480 fotogramas. Las siete imágenes están en `capturas/` y el [proyecto editable](escena/CCGT.blend) en `escena/`. La galería documenta las fuentes, los créditos, la licencia y las limitaciones de la demo.
