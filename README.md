# Koenigsegg CCGT · Benchmark de animación 3D

¿Qué cambia cuando distintos modelos de IA reciben el mismo encargo de animación? Cada modelo arma el [Koenigsegg CCGT de 2007](https://www.koenigsegg.com/model/ccgt) en un estudio blanco. Las piezas aparecen suspendidas, se alinean y se unen hasta que el auto completo se apoya en el suelo.

[![Koenigsegg CCGT de GPT 6.3 Astra Preview, vista delantera a tres cuartos](GPT-6.3-Astra-Preview/capturas/01-tres-cuartos.png)](GPT-6.3-Astra-Preview/entrega/Koenigsegg_CCGT.mp4)

**[Ver el video de GPT 6.3 Astra Preview](https://github.com/sergiogare/ccgt/raw/refs/heads/main/GPT-6.3-Astra-Preview/entrega/Koenigsegg_CCGT.mp4)** · [Explorar las siete vistas](GPT-6.3-Astra-Preview/README.md) · [Abrir la imagen 4K](GPT-6.3-Astra-Preview/entrega/CCGT_4K.png)

## Resultados por modelo

La primera ejecución corresponde a una versión preliminar de GPT 6.3 Astra. Una futura evaluación de la versión oficial tendrá su propia carpeta.

| Modelo | Animación | Vistas | Proyecto |
| --- | --- | --- | --- |
| [GPT 6.3 Astra Preview](GPT-6.3-Astra-Preview/) | [20 s · 1080p · 24 fps](GPT-6.3-Astra-Preview/entrega/Koenigsegg_CCGT.mp4) | [Galería](GPT-6.3-Astra-Preview/README.md) | [Blender](GPT-6.3-Astra-Preview/escena/CCGT.blend) |

## Encargo común

> Haz una animación de un Koenigsegg CCGT de 2007. Empieza con un escenario completamente blanco. Haz que las piezas aparezcan una a una, flotando, y se unan hasta formar el auto completo. Sé riguroso y realista. Puedes usar Blender o cualquier otra herramienta.

La primera ejecución fija el formato de comparación. Cada modelo crea su propia animación y declara qué recursos reutilizó, qué construyó y qué partes aproximó. Así se puede distinguir el trabajo de modelado del de materiales, iluminación y movimiento.

### El mismo plano de 20 segundos

Un solo movimiento de cámara recorre el auto desde atrás, pasa por el costado del piloto y termina a tres cuartos de frente. Usa el [desglose de la primera ejecución](GPT-6.3-Astra-Preview/escena/secuencia.csv) como referencia de tiempos. Las acciones se solapan mientras las piezas vuelan hacia su sitio.

| Fotogramas a 24 fps | Acción de referencia |
| --- | --- |
| 1–11 | Blanco puro, sin texto ni piezas visibles |
| 12–111 | Aparecen el monocasco, los bastidores y el V8 |
| 112–207 | Se montan la suspensión, los frenos y el habitáculo |
| 208–320 | Se cierran la carrocería, las puertas y los cristales |
| 321–417 | Encajan las ópticas, el alerón, las ruedas y las tuercas |
| 418–480 | El auto termina de bajar al piso y se encienden las luces |

### Las mismas siete cámaras

Renderiza el auto terminado en PNG de 1920 × 1080, con el mismo fondo blanco, perspectiva de 56 mm y sensor horizontal de 36 mm. Usa metros, con el origen en el piso entre ambos ejes, el frente hacia −Y y la vertical en +Z. El azimut se mide desde −Y hacia +X. La cámara apunta a (0, Y, Z). En la vista superior, el frente queda a la izquierda.

| Archivo en `capturas/` | Azimut | Elevación | Distancia (m) | Y (m) | Z (m) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 01-tres-cuartos.png | 36.5° | 9.2° | 8.04 | −0.211 | 0.517 |
| 02-frente.png | 0° | 5° | 7.20 | −0.080 | 0.540 |
| 03-lateral-izquierdo.png | 90° | 4° | 8.65 | −0.085 | 0.530 |
| 04-tres-cuartos-trasero.png | 140° | 13° | 8.70 | 0.050 | 0.560 |
| 05-trasera.png | 180° | 5° | 7.35 | −0.080 | 0.540 |
| 06-lateral-derecho.png | −90° | 4° | 8.65 | −0.085 | 0.530 |
| 07-superior.png | 90° | 90° | 8.85 | −0.085 | 0.530 |

[Script de cámaras para Blender](GPT-6.3-Astra-Preview/scripts/capturas.py) · [Trayectoria y tiempos de cámara](GPT-6.3-Astra-Preview/scripts/animacion.py)

## Cómo comparar y agregar otra ejecución

1. Crea una carpeta con el nombre del modelo separado por guiones, por ejemplo `GPT-6.3-Astra-Preview/`. Conserva intactos los resultados anteriores.
2. Guarda el MP4 H.264 de 480 fotogramas en `entrega/Koenigsegg_CCGT.mp4`, las siete imágenes en `capturas/` y el proyecto editable en `escena/`. Incluye los recursos y scripts necesarios para reproducirlo.
3. Añade una galería en el README de la carpeta. Documenta herramientas, fuentes, licencias, intervención manual y limitaciones. Agrega una fila a la tabla de resultados.
4. Compara el perfil y las proporciones con el CCGT real, la lectura de los materiales blancos sobre blanco y los detalles de faros, ruedas y alerón. En el video revisa las trayectorias, los cruces entre piezas, la continuidad de la cámara y el apoyo final de los neumáticos.

## Licencias

La [licencia MIT del repositorio](LICENSE) cubre el código propio. Consulta los créditos de cada ejecución antes de reutilizar sus recursos. El [modelo base de Ddiaz Design](https://sketchfab.com/3d-models/2007-koenigsegg-ccgt-gt1-a930b9ad6d9b474595c93f1b8c4a3ed6) y la adaptación visual de GPT 6.3 Astra Preview se comparten bajo [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es).
