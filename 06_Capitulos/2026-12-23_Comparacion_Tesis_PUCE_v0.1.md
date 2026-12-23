---
titulo: "Qué nos sirve de la tesis de la Católica"
fecha: 2026-12-23
---

# Qué nos sirve de la tesis de la Católica

## La respuesta corta

Se revisaron las 166 páginas de la tesis de Santiago Avila Lita (PUCE Ibarra, 2026). De ahí salen estas decisiones para la nuestra:

| Tema | Decisión |
|---|---|
| Fragmentos de código | No van. Se explica con palabras y figuras qué hace cada parte |
| Cuadro de recursos y herramientas | Sí va. Es la Tabla 11 de la versión 0.8 |
| Casos de uso | Sí van, cuatro explicados. La tesis de la Católica no tiene ninguno |
| Casos de prueba | Sí van, con lo esperado, lo obtenido y si cumple |
| Capturas del sistema | Pocas y con una razón. Tenemos dos nuevas, no diecinueve |
| Encuestas y entrevistas | Los resultados van en el texto y la evidencia en un anexo |
| Subtemas de tecnología uno por uno | No van. Una tabla alcanza |

## Qué contiene, parte por parte

Las páginas son las impresas en esa tesis.

| Parte | Qué trae | ¿Nos sirve? |
|---|---|---|
| Introducción y objetivos (1 a 5) | Problema, pregunta, un objetivo general y cinco específicos | Ya lo tenemos |
| Capítulo I, conceptos (6 en adelante) | Once temas, desde transformación digital hasta protección de datos | No. Repite ideas y nuestra teoría ya dice para qué se usa cada modelo |
| Capítulo I, tecnologías (hasta la 39) | Una sección para cada programa y una tabla con lo que aporta, lo que limita y la decisión | Solo la idea de la tabla. La nuestra es la matriz de decisión |
| Capítulo II, materiales (40 a 42) | Cuadro de herramientas por categoría y uso | Sí, adaptado |
| Capítulo II, método y requisitos (42 a 54) | Fases, 15 requisitos funcionales, 10 no funcionales y 3 roles | Los roles sí. Los requisitos ya los teníamos, con prioridad y meta |
| Capítulo II, arquitectura (54 a 59) | Figura de componentes, flujo y modelo de datos | Ya lo tenemos |
| Capítulo II, código (59 a 77) | WhatsApp, permisos, base de datos, extracción con IA y voz a texto | No |
| Capítulo II, pruebas e indicadores | 12 casos con acción, resultado esperado y resultado obtenido | Sí, la forma de presentarlos |
| Capítulo III, resultados (88 a 126) | 19 capturas, 23 clientes casi todos de prueba y discusión | La honestidad al decir cuántos casos se midieron |
| Conclusiones y recomendaciones (127 a 130) | Siete conclusiones | Ya lo tenemos, por objetivo |
| Anexos (137 y 138) | Certificado de la empresa y carta de aceptación | Sí. Es lo que nos falta de Torvesa |

## Por qué no ponemos código

Tenías razón, no es lo óptimo. Son tres motivos:

- Esa tesis es de Tecnologías de la Información. La nuestra es de Negocios Digitales y se evalúa la solución para la empresa.
- De las 89 tesis medidas, encontramos código en unas diez. En las cinco de Negocios Digitales de Quito que tomamos como modelo no apareció. El conteo es automático, así que es aproximado.
- Son unas 17 páginas que alguien sin formación técnica no lee, y la tutora pidió un documento más corto.

Tampoco tenemos transcripción de voz ni conexión directa con WhatsApp, así que no hay que mencionarlas como propias. Lo que llega por WhatsApp se registraría a mano, y esa función quedó para una versión posterior. Si el tribunal pide ver código, Diego abre el repositorio en la defensa. Si la tutora lo pide por escrito, se agregan uno o dos fragmentos cortos en un anexo, explicados línea por línea.

## Caso de uso y caso de prueba no son lo mismo

Un **caso de uso** cuenta qué hace una persona con el sistema. Un **caso de prueba** comprueba si eso funciona. La tesis de la Católica tiene casos de prueba, pero no de uso. La nuestra une los dos:

| Caso de uso | Quién | Con qué se comprueba |
|---|---|---|
| Recibir y atender una solicitud | Cliente y asesor | Prueba de uso con 6 a 8 personas |
| Preparar una cotización | Asesor y gerencia | Caso 1, con y sin el asistente |
| Consultar el historial de un cliente | Asesor y gerencia | Caso 2, con y sin la bóveda |
| Verificar el registro | Gerencia | Caso 3, veinte alteraciones |

El diagrama tiene doce casos de uso. Los otros ocho se quedan en el anexo.

**Cómo se anota cada prueba.** Fecha, quién la hizo, qué se ingresó, qué se esperaba, qué salió y si cumple. Es la hoja de Excel que ya tiene Diego. En la tesis de la Católica todo dice "Cumplido", pero no dice cuándo se probó, cuántas veces ni quién lo hizo. Ahí la nuestra puede quedar mejor.

## Encuestas, entrevistas y capturas

| Evidencia | En el texto | En el anexo |
|---|---|---|
| Encuesta Kano (siete personas) | La tabla de resultados, que ya está | Una captura del resumen del formulario, sin nombres |
| Dos entrevistas | Qué dijo cada una y qué cambió en el diseño, que ya está | Un resumen, solo con el cargo |
| Censo de la empresa (cinco personas) | La tabla, que ya está | El informe del proyecto integrador |
| Prueba de uso | El puntaje, cuántas personas y qué tareas costaron | El cuestionario en blanco y las respuestas con código |
| Encuestas dentro de Torvesa | Nada todavía | El instrumento listo. No hay resultados que mostrar |
| Sistema | Tres figuras con pantallas del prototipo | El resto de las pantallas |

No van fotos de personas, firmas, teléfonos ni correos en el texto.

## Subtemas que dejamos afuera

- Qué es cada programa (Docker, FastAPI, React y similares). Con una línea en la tabla alcanza.
- Conceptos generales como transformación digital o mensajería, si no explican una decisión.
- Una sección para cada pantalla del sistema.
- La misma justificación repetida en cada capítulo.

## Errores que vimos y no vamos a repetir

- En la página 122 quedó pegada una instrucción que parece venir de un chat ("Ahora debemos mantener la misma…"). Es el error más grave que tiene.
- Hay textos que mandan a una tabla con el número equivocado, un pie de figura repetido y números de página que se repiten.
- Dice "implementado" y "validado", pero casi todos los datos son de prueba.

La herramienta con la que revisamos nuestra tesis ahora también busca estos errores.

## Qué cambió en la versión 0.8

| Cambio | Página |
|---|---|
| Tabla 5, cuatro casos de uso explicados con su prueba | 30 |
| Tabla 6, qué puede hacer el asesor y qué la gerencia | 30 |
| Tabla 11, recursos y herramientas | 37 |
| Figura 11, la oficina con la imagen actual | 39 |
| Figura 13, el borrador del asistente y la revisión de la gerencia | 49 |
| Figura 14, un agente que se niega a dar un teléfono | 50 |
| Se corrigió quién atiende al cliente de otro asesor | 30 y 32 |
| La tabla larga de trazabilidad salió del texto y pasó al Anexo 2 | 33 |
| Anexo 14, evidencias | 67 |

El documento pasó de 70 a 73 páginas. La versión 0.7 queda igual.

**Lo que se corrigió.** El texto decía que cualquier persona podía atender al cliente de otro asesor. En el sistema de Diego un asesor solo ve sus clientes, y es la gerencia la que consulta o reasigna. Por eso el caso 2 se debe hacer con la cuenta de gerencia o reasignando primero al cliente.

## Lo que falta de nuestro lado

- Correr los casos de prueba y la prueba de uso hasta el 28 de diciembre.
- Conseguir de Torvesa una carta como la que tiene esa tesis en sus anexos. Es la evidencia que más peso daría.
- Preguntar a la tutora el sábado si la tabla de los 24 requisitos también pasa al anexo. Eso acortaría el documento.
- Armar el Anexo 14 cuando estén los resultados.
