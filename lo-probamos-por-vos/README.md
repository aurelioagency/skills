# Lo probamos por vos

Skill para Codex y Claude Code que prepara pruebas reales de recursos con agentes de IA y convierte los resultados en el diálogo y plan de grabación de un reel de Aurelio.

## Instalación

Desde una copia de este repositorio:

```powershell
node install-skills.mjs lo-probamos-por-vos          # Claude Code
node install-skills.mjs lo-probamos-por-vos --codex  # Codex
```

También podés pasarle este pedido al agente:

```text
Instalá la skill lo-probamos-por-vos desde https://github.com/aurelioagency/skills.
Descargá sólo esa carpeta y el instalador si usás un checkout disperso.
Instalala en el directorio personal de skills de este agente y verificá que SKILL.md y references/flujo.md estén disponibles.
No instales ni ejecutes el recurso que vamos a evaluar todavía.
```

## Uso

En Codex: `$lo-probamos-por-vos` seguido de la URL del recurso.
En Claude Code: `/lo-probamos-por-vos` seguido de la URL del recurso.

1. Recibís un pantallazo: promesa, uso documentado, requisitos y aspectos de seguridad a observar, más un prompt común adaptado a un objetivo real.
2. Probás con el agente siguiendo la documentación. Grabás pantalla desde antes de pegar el prompt hasta mostrar y verificar el resultado. Después detenés OBS y pedís un resumen de cinco puntos y hasta 120 palabras por separado; no se graba ese paso ni se crean registros de la prueba. El uso del recurso no tiene un límite artificial de tiempo o intentos.
3. Volvés al mismo chat de planificación y decís «ya terminé, andá y revisá los resultados». La skill localiza el chat de prueba y lee sus resultados si tiene acceso, sin pedirte que vuelvas a invocarla o copies un informe. Sólo si no hay acceso se usa el resumen breve como alternativa. Video o capturas son opcionales; para recortes exactos se necesita poder inspeccionar el video.
4. En ese mismo chat de planificación recibís veredicto, nota justificada, guion completo con tiempos y textos separados para cámara y narración sobre pantalla, y se organiza la carpeta del recurso. La voz del resultado se puede grabar mirando la compu, sólo audio o filmándote mientras leés y comentás. El guion no se traslada al chat de prueba.

Objetivo interno: mantener la producción sencilla y rápida. No se impone un plazo al agente ni se recortan las acciones reales del uso documentado. Seguridad se informa aparte del puntaje; la skill no certifica seguridad y no presenta prospectos como ventas ni ofertas como empleo conseguido.

## Requisitos

Un agente con acceso de lectura a la web/repositorios y archivos aportados. La skill no necesita paquetes ni API keys propios. OBS es opcional para capturar la prueba; las dependencias del recurso se evalúan por separado antes de ejecutarlo. La instalación de esta skill no instala los recursos evaluados.

Entrada de instrucciones: [SKILL.md](SKILL.md). Prompts reutilizables: [references/flujo.md](references/flujo.md).

## Material del episodio

Cada recurso se entrega directamente en `Documentos/Lo probamos por vos/<Recurso>/`, nunca dentro de Codex ni carpetas de trabajo: TXT completo con diálogo y grabación, video original de pantalla y subcarpeta `resultados/` con los archivos producidos. Esta ubicación se reutiliza sin volver a preguntarla; los episodios y videos no se suben a este repositorio. Ver [references/carpeta.md](references/carpeta.md).
