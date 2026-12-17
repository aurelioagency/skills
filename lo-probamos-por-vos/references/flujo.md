# Prompts y entrega de resultados

## Prompt común para el agente de prueba

Reutilizar este bloque tal cual, sustituyendo únicamente [URL]. Contexto y advertencias particulares van fuera del bloque. El prompt inicia el uso real del recurso: no incluir límite de tiempo, tope de intentos, prohibiciones generales de envíos/publicaciones ni pedido de resumen. Usar datos reales aportados por el usuario. Las acciones reales propias de la prueba están autorizadas; concretar con él cuenta, contenido o destinatarios cuando falten y no extenderlo a acciones ajenas al caso.

```text
Vamos a probar este recurso: [URL].

1. Leé el README y las instrucciones enlazadas. Explicame brevemente qué promete, qué necesita y cómo indica usarlo.
2. Antes de instalar, revisá los scripts de instalación, permisos, manejo de credenciales y avisos de seguridad conocidos. Diferenciá problemas comprobados de dudas. Si encontrás un riesgo grave, detenete y explicalo.
3. Instalá y usá el recurso siguiendo el recorrido documentado más sencillo para comprobar si cumple lo que promete, sin modificar su código para hacerlo funcionar. Usá los datos reales que te proporcione; pedime los que falten. Realizá las acciones propias de ese uso, incluidos envíos o publicaciones si corresponden al caso que probamos. Cuidá mis archivos, cuentas y credenciales. Mostrá el resultado y comprobá que funcione. Registrá cualquier paso faltante o intervención adicional.
```

## Pedido de cierre en el mismo chat

Pegar sólo cuando el usuario decida terminar, DESPUÉS de detener la grabación. No incluir este pedido en el prompt de inicio.

```text
Resumí qué probamos, qué resultado obtuvimos, qué funcionó, qué falló y qué dificultades, costos o riesgos encontramos. Usá sólo lo que ocurrió en esta prueba. Incluí el enlace y la versión si los conocemos, ejemplos o archivos que permitan comprobar el resultado y qué promesas quedaron sin verificar. No expongas credenciales ni inventes datos o tiempos.
```

## Lo que el usuario trae a la skill

```text
Usá $lo-probamos-por-vos para convertir esta prueba en el guion final y el plan de grabación.
Recurso: [URL]
Informe o chat: [PEGAR]
Mi experiencia: [QUÉ ME RESULTÓ FÁCIL, DIFÍCIL, ÚTIL O SORPRENDENTE]
Tiempo real: [ACTIVO Y ESPERAS; SI NO LO MEDÍ, INDICARLO]
Grabación/capturas: [ADJUNTAR SI HAY]
```

Con informe y experiencia alcanza para comenzar. No exigir video para redactar; sin inspeccionarlo, no prometer recortes exactos. Pedir evidencia puntual sólo ante un vacío material. La grabación de pantalla empieza antes de pegar el prompt y termina después de mostrar y verificar el resultado, ANTES de pedir el informe; la cámara se graba después con el guion final.
