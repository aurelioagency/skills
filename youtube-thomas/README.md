# YouTube estilo Thomas

Paquetes de publicación para **La Casa de Aurelio**, inspirados en las portadas de [Thomas Berton (@thomasbssh)](https://www.youtube.com/@thomasbssh).

Entrega:

- **Portada PNG de 1920 × 1080**, con la foto original recortada, composición según la referencia y revisión a 320 × 180.
- **Descripción completa en español**, lista para copiar y pegar, con el bloque de Aurelio, la IA de WhatsApp, y el [enlace directo correcto](https://www.aurelioagency.com/es/aurelio).
- **Tres títulos A/B: A, B y C.** Si replicás un video de Thomas, A es una traducción fiel de su título; si es un video propio, las propuestas son originales.

También permite pedir una sola pieza o corregir una versión existente. Las referencias no se reducen a JARVIS: se incluyen 16 portadas, su manifest de fuentes y una guía de distintas familias visuales.

## Instalación en Codex

Pensada para Codex con su herramienta integrada **ImageGen** para crear o editar activos visuales. Los helpers no usan API keys. Otros agentes pueden usar las instrucciones de texto y los helpers, pero necesitan una herramienta compatible para la parte generativa de las portadas.

Desde un checkout del repositorio:

```powershell
node install-skills.mjs youtube-thomas --codex
```

Para instalar sólo esta skill desde cero, pegá este pedido en Codex:

```text
Instalá youtube-thomas desde https://github.com/aurelioagency/skills.
Hacé un clon temporal con sparse checkout de youtube-thomas e install-skills.mjs.
Ejecutá node install-skills.mjs youtube-thomas --codex para instalarla permanentemente.
No instales ni modifiques otras skills.
Confirmá que SKILL.md se puede leer y explicame cómo usarla.
```

Si el instalador no está presente en un checkout parcial, copiar la carpeta `youtube-thomas/` a `~/.codex/skills/youtube-thomas/` también instala la skill.

## Uso

Video replicado:

```text
Usá $youtube-thomas. Repliqué este video de Thomas: [enlace exacto].
Estas son mis fotos y esto es lo que realmente hice y mostré.
Quiero portada, descripción completa y los tres títulos para probar.
```

Video propio:

```text
Usá $youtube-thomas para un video propio sobre [tema].
Estas son mis fotos y mi resumen del video.
Quiero la dirección visual de Thomas, con textos originales.
```

No hace falta volver a proporcionar datos ya confirmados en el chat. Una referencia sólo visual no significa que hayas replicado el contenido de ese video.

## Requisitos de los helpers opcionales

- **Python y Pillow** para generar la plancha de referencias y componer PNGs.
- **pillow-heif** para abrir fotografías HEIC.
- **rembg y el modelo de segmentación** para extraer una figura automáticamente. Si ya hay una máscara, `extract_photo.py --mask` no necesita rembg.
- Una fuente gruesa local: Arial Bold en Windows o DejaVu Sans Bold en Linux; también se puede indicar un archivo de fuente.

No se instalan dependencias ni se hacen llamadas pagas al ejecutar los helpers por sí solos. La extracción automática puede necesitar descargar el modelo si no está en la caché. Las rutas y los comandos están en [la guía de composición](references/composition-tools.md).

## Qué conserva

La figura sale de la fotografía real: rostro, expresión, ropa y pose no se sustituyen por una persona generada. Un retoque facial se limita a lo que pidas. Los encabezados y las franjas se centran por sus límites de tinta. Para una esfera sobre la palma, el orden de capas se declara y se comprueba, para que los dedos no queden por delante por error.

La descripción usa tus hechos, tus recursos y tu marca; no atribuye a tu video los resultados o cifras de Thomas. Preparar el paquete no publica el video ni modifica tu canal.

## Archivos

- [SKILL.md](SKILL.md): instrucciones del flujo.
- [Dirección visual](references/visual-style.md) y [plancha de portadas](references/channel-sample/contact-sheet.jpg).
- [Títulos, descripción y enlaces](references/copy-and-links.md).
- `scripts/reference_fetch.py`: metadatos públicos y miniaturas de referencia.
- `scripts/extract_photo.py`: extracción con conservación de los RGB originales.
- `scripts/compose_thumbnail.py`: composición, centrado y orden de capas.

Las miniaturas originales de terceros se incluyen como referencias de análisis visual; ver su [procedencia](references/channel-sample/NOTICE.md).
