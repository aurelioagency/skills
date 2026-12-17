# Lo programamos por vos

Skill para Codex y Claude Code que prepara pruebas reales de recursos con agentes de IA y convierte los resultados en el diálogo y plan de grabación de un reel de Aurelio.

## Instalación

Desde una copia de este repositorio:

```powershell
node install-skills.mjs lo-programamos-por-vos          # Claude Code
node install-skills.mjs lo-programamos-por-vos --codex  # Codex
```

También podés pasarle este pedido al agente:

```text
Instalá la skill lo-programamos-por-vos desde https://github.com/aurelioagency/skills.
Descargá sólo esa carpeta y el instalador si usás un checkout disperso.
Instalala en el directorio personal de skills de este agente y verificá que SKILL.md y references/flujo.md estén disponibles.
No instales ni ejecutes el recurso que vamos a evaluar todavía.
```

## Uso

En Codex: `$lo-programamos-por-vos` seguido de la URL del recurso.
En Claude Code: `/lo-programamos-por-vos` seguido de la URL del recurso.

1. Recibís un pantallazo: promesa, uso documentado, requisitos y aspectos de seguridad a observar, más un prompt común adaptado a un objetivo real.
2. Probás con el agente siguiendo la documentación. Grabás pantalla desde antes de pegar el prompt hasta mostrar/verificar el resultado y guardar el informe. Una variación o intento de solución como máximo dentro del tiempo acordado.
3. Volvés con el informe o chat, tu experiencia y tiempo real. Video o capturas son opcionales; para recortes exactos se necesita poder inspeccionar el video.
4. Recibís veredicto, nota justificada, guion técnico con tiempos y textos separados para cámara y narración sobre pantalla. La voz del resultado se puede grabar mirando la compu, sólo audio o filmándote mientras leés y comentás.

Presupuesto orientativo: hasta 30 minutos de trabajo activo del usuario, sin edición ni esperas largas. Seguridad se informa aparte del puntaje; la skill no certifica seguridad y no presenta prospectos como ventas ni ofertas como empleo conseguido.

## Requisitos

Un agente con acceso de lectura a la web/repositorios y archivos aportados. La skill no necesita paquetes ni API keys propios. OBS es opcional para capturar la prueba; las dependencias del recurso se evalúan por separado antes de ejecutarlo. La instalación de esta skill no instala los recursos evaluados.

Entrada de instrucciones: [SKILL.md](SKILL.md). Prompts reutilizables: [references/flujo.md](references/flujo.md).
