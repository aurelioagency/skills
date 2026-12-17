# Prompts y entrega de resultados

## Prompt común para el agente de prueba

Reutilizar este bloque tal cual, sustituyendo únicamente [URL]. Contexto y advertencias particulares van fuera del bloque. El prompt inicia el uso real del recurso: no incluir límite de tiempo, tope de intentos, prohibiciones generales de envíos/publicaciones ni pedido de resumen. Usar datos reales aportados por el usuario. Las acciones reales propias de la prueba están autorizadas; concretar con él cuenta, contenido o destinatarios cuando falten y no extenderlo a acciones ajenas al caso.

```text
Vamos a probar este recurso: [URL].

1. Leé el README y las instrucciones enlazadas. Explicame brevemente qué promete, qué necesita y cómo indica usarlo.
2. Antes de instalar, revisá los scripts de instalación, permisos, manejo de credenciales y avisos de seguridad conocidos. Diferenciá problemas comprobados de dudas. Si encontrás un riesgo grave, detenete y explicalo.
3. Instalá y usá el recurso siguiendo el recorrido documentado más sencillo para comprobar si cumple lo que promete, sin modificar su código para hacerlo funcionar. Usá los datos reales que te proporcione; pedime los que falten. Realizá las acciones propias de ese uso, incluidos envíos o publicaciones si corresponden al caso que probamos. Cuidá mis archivos, cuentas y credenciales. Mostrá el resultado y comprobá que funcione. Si falta un paso o necesitás intervenir, decímelo en el chat. No crees un registro ni un informe de la prueba; ahora sólo estamos usando el recurso.
```

## Pedido de cierre en el mismo chat

Alternativa sólo si el chat de planificación no puede leer el chat de prueba. En el circuito normal no pedir este informe: el usuario vuelve al chat de planificación y solicita revisar los resultados directamente. Si hace falta usarlo, pegarlo en el chat de prueba sólo cuando el usuario decida terminar, DESPUÉS de detener la grabación. No incluir este pedido en el prompt de inicio. Mantener los cinco puntos y el máximo de 120 palabras: no sustituirlos por la antigua ficha extensa de diez apartados. Conservar cualquier hallazgo de seguridad material de forma breve y sin ocultarlo para cumplir la extensión.

```text
Resumí esta prueba en cinco puntos, máximo 120 palabras en total:
1. Qué probamos y qué resultado concreto obtuvimos.
2. Qué funcionó y qué falló o quedó sin comprobar.
3. Qué ayuda o correcciones hicieron falta.
4. Costos, tiempo y requisitos relevantes, sólo si los conocemos.
5. Seguridad: problema confirmado o duda importante; si no se revisó, decilo.
Usá sólo lo ocurrido, sin inventar. Respondé acá, sin crear archivos ni registros. Agregá únicamente el enlace al resultado si existe. Es material para un reel, no un informe técnico.
```

## Lo que el usuario trae a la skill

Mensaje normal, en el MISMO chat de planificación donde invocó la skill al inicio, sin invocarla de nuevo:

```text
Ya terminé de probarlo en el otro chat. Andá y revisá los resultados y armame el diálogo completo con las indicaciones para grabar.
```

La skill busca la prueba por el recurso ya conocido. No exigir informe ni ID si puede localizarla. El diálogo y la entrega se completan en este chat de planificación, no en el de prueba.

Sólo si no se puede leer la conversación, admitir esta entrada alternativa:

```text
Usá $lo-probamos-por-vos para convertir esta prueba en el guion final y el plan de grabación.
Recurso: [URL]
Informe o chat: [PEGAR]
Mi experiencia: [QUÉ ME RESULTÓ FÁCIL, DIFÍCIL, ÚTIL O SORPRENDENTE]
Tiempo real: [ACTIVO Y ESPERAS; SI NO LO MEDÍ, INDICARLO]
Grabación/capturas: [ADJUNTAR SI HAY]
```

Con informe y experiencia alcanza para comenzar. No exigir video para redactar; sin inspeccionarlo, no prometer recortes exactos. Pedir evidencia puntual sólo ante un vacío material. La grabación de pantalla empieza antes de pegar el prompt y termina después de mostrar y verificar el resultado, ANTES de pedir el informe; la cámara se graba después con el guion final.
