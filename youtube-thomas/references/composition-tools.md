# Helpers de composición

Son opcionales: no reemplazan el criterio visual ni obligan a usar una única plantilla. No llaman a modelos ni requieren claves. Generar activos nuevos o retoques con ImageGen cuando corresponda; estos helpers conservan la fotografía original y ordenan activos existentes.

## Fotografía original

```powershell
python "<skill>/scripts/extract_photo.py" "foto.HEIC" --out "work/persona.png"
```

Necesita Pillow; HEIC usa pillow-heif. La extracción automática utiliza rembg con `birefnet-general-lite`; si ya se tiene una máscara del tamaño original, pasar `--mask "work/mascara.png"` y no se carga un modelo. Una máscara que no coincide con el tamaño orientado produce un error en vez de estirarse. El resultado RGBA conserva exactamente los RGB de la fotografía normalizada; esto no garantiza que la segmentación sea perfecta, por lo que debe abrirse y revisarse.

No modificar dependencias globales sin necesidad. Si falta un paquete, usar un entorno de la tarea o una herramienta existente; no cambiar de generador ni regenerar a la persona como salida fácil.

## Composición por capas

Guardar un JSON en la carpeta de trabajo. Las rutas se resuelven contra ese JSON. El fondo se ajusta al lienzo; las figuras y objetos sólo se redimensionan proporcionalmente. Las capas se dibujan en el orden de la lista, de atrás hacia delante. Los textos van después de las imágenes.

Ejemplo del formato; adaptar posiciones, tamaño y activos al video real:

```json
{
  "size": [1920, 1080],
  "background_color": "#07090e",
  "background": "fondo.png",
  "layers": [
    {"id": "persona", "path": "persona.png", "scale": 0.4, "x": 307, "y": -17},
    {"id": "esfera", "path": "esfera.png", "width": 650, "x": 475, "y": 365, "in_front_of": "persona"}
  ],
  "text_groups": [{
    "center_x": 559,
    "top": 100,
    "lines": [
      {"text": "CREÉ MI PROPIO", "size": 110, "fill": "#ffffff", "gap_after": 36},
      {"text": "JARVIS", "size": 205, "fill": "#ffffff", "banner": {"fill": "#e57d48", "pad_x": 34, "pad_y": 16}}
    ]
  }]
}
```

```powershell
python "<skill>/scripts/compose_thumbnail.py" "work/layout.json" --out "outputs/Portada.png"
```

Las coordenadas del ejemplo son del caso JARVIS con una foto concreta, no medidas para todas las poses. Ajustar primero el retrato y el contacto objeto/mano, luego la jerarquía del texto. `in_front_of` puede ser un ID o una lista: provoca un error si la capa no aparece después de las capas indicadas, para evitar volver a dibujar dedos delante de un holograma que debía estar encima.

Cada grupo de texto comparte un eje `center_x`. El helper mide la tinta real de cada línea y centra tanto el texto como su franja. Cada línea admite `font` (archivo real), `size`, `fill`, `gap_after`, `banner` y `shadow`. Si no se especifica fuente, busca Arial Bold en Windows o DejaVu Sans Bold en Linux. No descarga tipografías. Textos y franjas que saldrían del lienzo generan un error para corregir tamaño/posición en vez de guardarse cortados.

Cada capa admite `scale` o una dimensión `width`/`height`, `x`, `y` y un `glow` opcional con `color`, `radius` y `opacity`. El glow se genera detrás de esa capa a partir de su alfa. No cambia los RGB de la fuente. No aplicar estiramientos para que un retrato entre en una caja.

Se guardan el PNG, una vista de 320 px de ancho y un `.layout.json` con posiciones, límites de texto y orden de capas. El reporte geométrico ayuda a verificar el centrado; **abrir las imágenes sigue siendo obligatorio** para valorar la mano, objeto, retrato y título.

No hay publicación automática ni retoques faciales implícitos. Para un retoque autorizado, preparar una pequeña capa alfa con el parche puntual y revisar de cerca; no sustituir toda la cara por el recorte generado.
