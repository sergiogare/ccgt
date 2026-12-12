# CCGT: instrucciones para el agente operador

Estas instrucciones son para el agente que recibe la orden desde el repo. Nunca las pases a la sesión del modelo evaluado. La metodología está en README.md.

## Orden de una línea

`Corre CCGT con <modelo o endpoint> sobre <marca, auto, año, versión y mercado>.`

`Prepara CCGT con …` ejecuta solo la comprobación previa, sin llamadas al modelo. No hagas corridas por abrir el repo. Una orden explícita de correr autoriza el trabajo local de esa corrida, no un commit ni un push.

## Flujo

1. Reutiliza las condiciones documentadas del caso (Blender, tiempo y recursos); si es el primer intento, registra lo disponible y no lo presentes como comparación. Comprueba instalación de Blender, disponibilidad del harness y autenticación sin mostrar claves. Registra identidad real del modelo y del harness; no sustituyas el modelo.
2. Crea una carpeta privada y vacía por corrida fuera del repo, con ID nuevo. Inicia una sesión nueva desde el harness nativo del modelo, sin historial, memoria, conectores, herramientas web, referencias, resultados ni acceso al repo, perfil o archivos del operador. Una carpeta vacía no es un sandbox. Antes de iniciar, verifica desde el entorno efectivo de ejecución acceso a Blender y escritura en la carpeta, denegación de lectura fuera de los insumos permitidos y ausencia de salida web. Para inferencia remota, usa únicamente el canal restringido del harness al proveedor; no entregues secretos al entorno del modelo. No ejecutes como prueba controlada si una barrera no está verificada: entrega el bloqueo. No cambies la seguridad del equipo para saltarte un bloqueo.
3. Usa únicamente el contenido de `brief.txt` si el caso ya está registrado bajo `casos/` o `casos/privados/`. Para un caso nuevo, copia el bloque «Brief para copiar» del README.md y rellena los cinco campos. Usa el mismo texto para todos los modelos que corran ese caso. No pases el README completo, referencias ni resultados de otras corridas.

4. Lanza la corrida y espera su desenlace, sin coaching, reintentos silenciosos ni reparaciones del resultado. Conserva la entrega original y registra su hash SHA-256. Si falla, documenta el fallo en vez de inventar artefactos. El archivo .blend se abre en un entorno aislado, sin autoejecutar scripts; no ejecutes scripts de la entrega en el equipo del operador.
5. Solo con la entrega congelada, comprueba el tiempo real del MP4, el montaje y las vistas requeridas. Después contrasta las vistas con fuentes del auto real y revisa medidas, arquitectura y edición. Separa los renders de comparación de los del modelo. Anota coincidencias, diferencias y detalles no verificables, sin puntuación ni ranking. Si la corrida termina y se revisa, copia los artefactos aptos para publicar a `corridas/<id-caso>/<id-modelo>/<id-corrida>/`, con `registro.md` y `observaciones.md`, y enlaza la entrega desde `corridas/README.md`. Conserva los datos de ejecución sensibles fuera del repo y los briefs pendientes del catálogo local en `casos/privados/`, que Git ignora. No hagas commit ni push sin una orden aparte.
