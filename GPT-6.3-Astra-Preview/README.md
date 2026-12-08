# GPT 6.3 Astra Preview · Koenigsegg CCGT

[Volver al benchmark](../README.md) · [Ver el montaje de 20 segundos](https://github.com/sergiogare/ccgt/raw/refs/heads/main/GPT-6.3-Astra-Preview/entrega/Koenigsegg_CCGT.mp4) · [Escena editable](escena/CCGT.blend) · [Imagen 4K](entrega/CCGT_4K.png)

![Vista delantera a tres cuartos del CCGT](capturas/01-tres-cuartos.png)

| Frente | Trasera |
| --- | --- |
| ![Frente](capturas/02-frente.png) | ![Trasera](capturas/05-trasera.png) |
| **Lateral izquierdo** | **Lateral derecho** |
| ![Lado del piloto](capturas/03-lateral-izquierdo.png) | ![Lateral derecho](capturas/06-lateral-derecho.png) |
| **Tres cuartos trasero** | **Vista superior** |
| ![Tres cuartos trasero](capturas/04-tres-cuartos-trasero.png) | ![Superior](capturas/07-superior.png) |

## Cómo se hizo

Blender 5.3 y Cycles renderizaron los 480 fotogramas. La animación agrupa 772 objetos en [74 entradas](escena/secuencia.csv). La cámara sigue el montaje desde el V8 hasta el encendido de las luces. Los efectos estéreo se sintetizaron y sincronizaron con los encajes.

La carrocería, la decoración y gran parte del habitáculo proceden de [2007 Koenigsegg CCGT (GT1), de Ddiaz Design](https://sketchfab.com/3d-models/2007-koenigsegg-ccgt-gt1-a930b9ad6d9b474595c93f1b8c4a3ed6), basado en Forza Horizon 4 con crédito a [astijusrwarzone](https://sketchfab.com/astijusrwarzone). Se reorganizó la malla, se reconstruyeron los materiales y se añadieron el V8, la caja, elementos de suspensión y otras piezas. El interior mecánico y el orden de montaje son aproximaciones visuales. Hay pequeños solapamientos en uniones del estribo y el alerón.

La adaptación visual conserva la licencia [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es). Consulta los [créditos, las referencias y los pasos de reconstrucción](LEEME.txt).

## Repetir las capturas

Desde esta carpeta, con Blender en el PATH, ejecuta el siguiente comando. El script toma el fotograma 480, ajusta la cámara en memoria y escribe los siete PNG sin guardar cambios en la escena.

```sh
blender -b escena/CCGT.blend --python-exit-code 1 -P scripts/capturas.py
```

El MP4, la escena y las imágenes están disponibles directamente en el repositorio. Los fotogramas intermedios y el ZIP duplicado se generan localmente.
