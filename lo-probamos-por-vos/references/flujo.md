# Prompts y entrega de resultados

## Prompt común para el agente de prueba

Reutilizar este bloque tal cual: sustituir únicamente [URL]. No agregar metadatos ni convertirlo en una especificación técnica del episodio. Contexto, sugerencias y advertencias particulares van fuera del bloque. Usa datos reales porque el usuario pidió casos reales; no imponer datos ficticios. El límite de 15 minutos es de producción, no prueba de imposibilidad.

```text
Vamos a probar este recurso: [URL].

1. Leé el README y las instrucciones enlazadas. Explicame brevemente qué promete, qué necesita y cómo indica usarlo.
2. Antes de instalar, revisá los scripts de instalación, permisos, manejo de credenciales y avisos de seguridad conocidos. Diferenciá problemas comprobados de dudas. Si encontrás un riesgo grave, detenete y explicalo.
3. Elegí el recorrido documentado más sencillo que demuestre su función principal. Seguí esas instrucciones sin modificar el código para hacerlo funcionar. Registrá cualquier paso faltante o intervención adicional. Pedime los datos necesarios para un caso real si todavía no los tenés.
4. Tenemos 15 minutos de ejecución. Usá los datos reales que te proporcione y no expongas credenciales. No publiques, envíes mensajes, postulaciones ni hagas compras. Si funciona, verificá el resultado; si falla, intentá una sola solución documentada dentro del tiempo disponible.
5. Al terminar, resumí: qué probamos, qué funcionó, qué falló, ayuda necesaria, costos y dudas de seguridad. Indicá qué promesas quedaron sin comprobar.
```

## Pedido de cierre en el mismo chat

```text
Cerrá la prueba y prepará este informe para el guion del reel. Usá sólo hechos de esta sesión y fuentes consultadas; marcá lo no medido o no comprobado. No incluyas credenciales ni datos privados innecesarios.

1. Recurso, URL, fecha y versión/commit.
2. Promesa evaluada, uso documentado y objetivo/criterio de éxito definidos.
3. Pedido exacto ejecutado y datos de entrada relevantes, con información sensible ocultada.
4. Qué entregó el primer intento: cantidades, ejemplos, enlaces y archivos de salida que podamos comprobar.
5. Verificación realizada: qué resultados sirven y por qué; qué no sirve y por qué. Distinguir observaciones de afirmaciones no verificadas.
6. Única corrección o variación, si hubo, y su resultado. Incluir errores textuales relevantes y pasos adicionales no documentados.
7. Tiempo activo y esperas, costos/requisitos y ayuda necesaria. Marcar estimaciones y desconocidos.
8. Seguridad: problemas confirmados / riesgos condicionados / dudas sin resolver, con fuentes y versiones. Qué se revisó y qué no.
9. Qué promesas se comprobaron y cuáles quedaron pendientes. No equiparar ofertas a empleo ni prospectos a ventas.
10. Tres momentos que conviene mostrar: pedido, resultado y principal acierto o problema. Describirlos; dar marcas de tiempo sólo si las conocemos.

No propongas un relato de éxito si el resultado no lo sostiene. Entregá el informe en texto copiable.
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

Con informe y experiencia alcanza para comenzar. No exigir video para redactar; sin inspeccionarlo, no prometer recortes exactos. Pedir evidencia puntual sólo ante un vacío material. La grabación de pantalla empieza antes de pegar el prompt y termina después de mostrar/verificar el resultado y guardar el informe; la cámara se graba después con el guion final.
