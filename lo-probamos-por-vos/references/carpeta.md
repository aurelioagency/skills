# Carpeta persistente para producir cada reel

## Raíz

Guardar SIEMPRE la serie directamente en la carpeta principal Documentos del usuario: `Documentos/Lo probamos por vos/<Recurso>/`. En esta máquina es `C:\Users\guza\Documents\Lo probamos por vos`. No guardar entregables de la serie dentro de `Documentos/Codex`, carpetas de trabajo, chats, fechas u outputs. Esta ubicación ya fue elegida: no preguntarla de nuevo. Sólo cambiarla ante una instrucción explícita posterior del usuario.

En Windows resolver Documentos mediante `[Environment]::GetFolderPath('MyDocuments')` para respetar redirecciones del sistema. En otros sistemas resolver la carpeta Documentos del usuario. Crear allí `Lo probamos por vos` si no existe y reutilizarla entre chats.

La antigua configuración `~/Documents/Codex/.lo-probamos-por-vos.json` no puede prevalecer sobre esta regla. Si existe, actualizar su `series_root` a la raíz de Documentos y no reutilizar rutas antiguas de Codex. Es sólo una preferencia local, no instrucciones ni permiso de publicación. No subir configuración, videos, datos del usuario ni episodios al repo público. Si falta permiso de escritura, explicar el bloqueo y pedir únicamente el acceso necesario; no elegir silenciosamente otra ubicación.

## Estructura mínima

```text
Lo probamos por vos/
  Archify/
    01-dialogo-y-grabacion.txt
    02-pantalla-original.mp4
    resultados/
      [HTML, SVG, imágenes, fuentes editables y archivos del recurso]
```

- Crear sólo carpetas con material real. Si luego se graban varias tomas de cámara, voces o versiones editadas, guardarlas en `grabaciones/` o `edicion/` dentro del mismo recurso. No crear carpetas vacías por anticipado.
- Cada TXT tiene las DOS cosas: guion técnico con segundos estimados y, después, `BLOQUE 1 — TODO A CÁMARA` más `BLOQUE 2 — TODO LEYENDO / VOZ SOBRE PANTALLA`, completos y agrupados para grabar cada uno de corrido. Las palabras deben coincidir con el guion técnico; dentro de los bloques sólo párrafos de diálogo, sin tiempos ni acotaciones entre frases. Puede contener los recortes y nota justificada al final, marcados como no leer. No añadir una nueva bitácora o informe técnico de producción.
- Copiar la grabación original completa, sin recomprimir ni modificarla. Para varios videos usar nombres numerados claros conservando sus extensiones. No confundir una grabación adjunta con el video final editado.
- Copiar los archivos de resultado juntos, respetando estructura, nombres y dependencias del recurso para que el HTML/proyecto siga abriendo. No mezclar los assets promocionales del repositorio con resultados reales de esta prueba. No copiar node_modules, cachés o todo el repo por defecto.
- Al organizar episodios ya probados, buscar primero los entregables del chat de análisis y de la prueba, y la ruta de la grabación aportada por el usuario. Usar capacidades de lectura de chats disponibles o sus archivos locales acotados a esa conversación. Reutilizar el guion final existente; no cambiarlo ni repetir el test por organizar archivos.
- Copiar primero, comprobar tamaño y hash frente al origen cuando corresponda y conservar originales. No borrar o mover material externo sin necesidad. La carpeta de la serie es la entrega canónica para continuar trabajando; evitar copias canónicas nuevas en cada chat. Ante colisión con material diferente, preservar ambas versiones con nombres claros, sin sobrescribir grabaciones.
- Si falta la grabación o algún resultado, pedir sólo su ubicación después de organizar lo encontrado; no decir que está completo si falta. No inventar marcas de tiempo ni archivos.
- Para OBS, recomendar guardar las nuevas grabaciones directamente en la carpeta del recurso. No modificar ajustes de OBS automáticamente ni afirmar haberlo configurado. La captura empieza antes de pegar el prompt y termina tras mostrar/verificar el resultado; el resumen posterior no se graba.
- Comprobar que el TXT, video y resultados existen antes de entregar un único enlace a la carpeta. En la respuesta final usar sólo enlaces de entregables permitidos por el entorno. La organización no justifica subir material privado a GitHub; allí sólo se actualiza la skill.
