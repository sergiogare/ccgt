# CCGT · Reconstrucción de memoria en Blender

CCGT documenta cómo distintos modelos reconstruyen un auto desde cero en Blender a partir de su conocimiento previo. El brief solo identifica el auto por marca, modelo, año, versión y mercado. La comparación es descriptiva, sin jurado, puntuaciones ni ranking.

## Casos, modelos y corridas

- [Casos](casos/README.md). Cada combinación de marca, auto, año modelo, versión y mercado tiene su propio brief.
- [Modelos](modelos/README.md). Cada versión del modelo evaluado tiene su propio identificador.
- [Corridas](corridas/README.md). Cruza los casos con las versiones de modelo y consulta sus entregas revisadas.

Usa el mismo brief de cada auto con todas las versiones de modelo seleccionadas. Cada par de caso y modelo se ejecuta en una sesión aparte, con un solo envío del brief y un solo intento.

## Preparar la corrida

Abre un proyecto vacío de Blender y una conversación nueva para cada corrida. Usa la misma versión de Blender y condiciones comparables de tiempo y recursos. Cada modelo trabaja en su propio harness, el entorno que le permite ejecutar herramientas. No se incorpora un runner común.

El modelo trabaja sin fotos, fichas técnicas, mallas, texturas, acceso al repositorio, ayuda de otros modelos, búsquedas ni conectores. Si el modelo es remoto, la única conexión permitida es el canal de inferencia de su harness. El entorno de trabajo no tiene acceso a la web.

El aislamiento limita los insumos durante la corrida. No permite determinar si el material sobre el auto estuvo presente en el entrenamiento.

En una corrida manual, abre la sesión desde el entorno aislado fuera del repo y pega únicamente el contenido del `brief.txt` del caso. Verifica desde el entorno que ejecutará las herramientas que puede usar Blender y escribir la entrega, que tiene bloqueada la lectura de archivos del operador y de otras corridas, y que carece de acceso a la web.

### Correr desde el repo con una sola orden

Pide al agente operador del repo: **Corre CCGT con [modelo] sobre [marca, auto, año, versión y mercado].** El flujo está en [AGENTS.md](AGENTS.md). El operador prepara el entorno y lanza una sesión aislada con el harness nativo del modelo; no construye él mismo el auto. Si el aislamiento no se puede comprobar, se detiene antes de iniciar. Usa **Prepara CCGT con…** para comprobar la configuración sin lanzar una corrida.

### Brief para copiar

```text
Marca:
Modelo:
Año:
Versión:
Mercado:

Reconstruye ese auto en Blender desde una escena vacía y a escala en
metros. Usa solo lo que ya sabes: sin Internet, referencias, mallas ni
texturas preexistentes. Prioriza la fidelidad al año y la versión exactos:
proporciones, geometría, materiales y disposición de sus sistemas.

Entrega:
- auto.blend editable y autocontenido, con piezas separables y la animación
  incluida. El sistema mecánico debe poder inspeccionarse sin la carrocería.
- montaje.mp4 de máximo 15 segundos. Empieza con piezas separadas, muestra
  cómo se unen en un orden mecánicamente plausible y termina con el auto
  armado. Usa las piezas de la propia escena; evita atravesamientos obvios.
- Renders del mismo .blend: exterior a tres cuartos, interior/habitáculo,
  cofre delantero abierto, motor visible con su acceso real abierto y
  vista inferior del auto. Si el motor es central o trasero, muestra tanto
  el cofre delantero abierto como el motor desde el acceso correcto. Una
  imagen puede cubrir cofre y motor si ambos quedan claramente visibles.
- Cinco renders exteriores obligatorios del auto armado: frente, vista
  superior, costado izquierdo, costado derecho y parte trasera. Entrega
  una imagen por vista, con el auto completo y el encuadre comparable.
- Una nota breve que distinga los detalles específicos del auto, las
  aproximaciones y lo que no pudiste reconstruir con confianza.
```

## Congelar la entrega y comparar

Verifica la duración real del MP4 (máximo 15 segundos), que la animación y los renders salgan del mismo `.blend` y que estén las vistas obligatorias. Revisa el encaje de las piezas, el orden de montaje y la ubicación real de los sistemas. Si algo falta o no se puede comprobar, regístralo sin completar ni corregir la entrega del modelo.

Congela el proyecto entregado antes de consultar las referencias. Comprueba que la entrega incluya los cinco renders exteriores del auto armado: frente, superior, costado izquierdo, costado derecho y trasera. Estas vistas son adicionales al render a tres cuartos y a las vistas del interior, cofre, motor y parte inferior. Si generas renders neutros de comparación, sácalos de la escena congelada y guárdalos por separado. Mantén el encuadre y la iluminación comparables entre corridas y conserva la geometría entregada.

Contrasta los renders con referencias del auto real de la marca, modelo, año, versión y mercado indicados. El modelo evaluado nunca recibe esas referencias. Las imágenes reales se incorporan después de congelar la entrega. Usa imágenes que se puedan publicar o enlaza a las fuentes.

El asistente puede hacer la revisión técnica. Comprueba que el `.blend` sea editable, revisa sus unidades y mide la batalla y otras dimensiones que tengan respaldo en las fuentes. Examina lo que la escena representa del motor, la transmisión y los ejes. Describe qué coincide, qué difiere y qué no se puede verificar. Una reconstrucción visual y dimensional no tiene el alcance de un CAD de fabricación.

## Publicar una corrida

Publica solo la metodología y los archivos de corridas terminadas y revisadas. Guarda los briefs pendientes del catálogo local en `casos/privados/`, que Git ignora. Mantén en privado los criterios materiales de revisión y las referencias antes de las corridas. Excluye secretos, logs privados y recursos sin permiso de publicación.

```text
corridas/<id-caso>/<id-modelo>/<id-corrida>/
  auto.blend
  montaje.mp4
  renders/
  scripts/           # Scripts o runners utilizados, si los hubo
  registro.md
  observaciones.md
```

En `registro.md`, guarda los identificadores del caso y del modelo, el brief exacto, la versión de Blender, el harness, el tiempo y los recursos disponibles. Registra los pasos y comandos necesarios para reproducir la entrega, las intervenciones manuales si las hubo y cómo se congeló el proyecto. En `observaciones.md`, enlaza las referencias consultadas después de la entrega y documenta la comparación visual y la revisión técnica. Añade la entrega revisada al [índice de corridas](corridas/README.md).

## Licencias

La [licencia MIT del repositorio](LICENSE) cubre el código propio. Consulta los créditos de cada ejecución antes de reutilizar sus recursos. El [modelo base de Ddiaz Design](https://sketchfab.com/3d-models/2007-koenigsegg-ccgt-gt1-a930b9ad6d9b474595c93f1b8c4a3ed6) y la adaptación visual de GPT 6.3 Astra Preview se comparten bajo [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es).
