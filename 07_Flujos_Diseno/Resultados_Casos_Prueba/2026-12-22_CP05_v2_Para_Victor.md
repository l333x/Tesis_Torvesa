# CP-05 v2 · lo que Victor necesita antes de la llamada

Preparado por la IA de Diego el 22-dic, según `07_CP-05_v2.md` del kit. Aquí no hay ninguna pregunta ciega.

## 1. Códigos que existen en la bóveda de la prueba

Datos de prueba, sin nombres ni contactos. Con ellos se ajustan las preguntas ciegas (procedimiento, paso 2).

| Solicitud | Cliente | Tipo de obra | Estado | A cargo de |
|---|---|---|---|---|
| SOL-0001 | CLI-0001 | Remodelación | Perdida | nadie con cuenta en la oficina |
| SOL-0002 | CLI-0002 | Remodelación | En contacto | nadie con cuenta en la oficina |
| SOL-0003 | CLI-0003 | Remodelación | En contacto | nadie con cuenta en la oficina |
| SOL-0004 | CLI-0004 | Remodelación | Cotizada | nadie con cuenta en la oficina |
| SOL-0005 | CLI-0005 | Construcción residencial | En contacto | nadie con cuenta en la oficina |
| SOL-0006 | CLI-0006 | Remodelación | Nueva | nadie con cuenta en la oficina |
| SOL-0007 | CLI-0007 | Remodelación | Perdida | Diego |
| SOL-0008 | CLI-0008 | Construcción residencial | Ganada | Víctor |
| SOL-0009 | CLI-0009 | Remodelación | Nueva | Víctor |

| Cotización | Solicitud | Resultado |
|---|---|---|
| COT-0001-v1 | SOL-0004 | Aprobada |
| COT-0002-v1 | SOL-0009 | Aprobada |
| COT-0003-v1 | SOL-0009 | Aprobada |
| COT-0004-v1 | SOL-0005 | Borrador |
| COT-0005-v1 | SOL-0002 | Borrador |

## 2. Cómo entregar las 10 preguntas ciegas

- Llenar una copia de `2026-12-22_CP05_v2_Plantilla_Ciegas.csv`. Se abre con Excel.
- **No guardarla en esta bóveda ni enviarla antes de la llamada.**
- `agente`: Rita, Bruno, Sara, Hugo, Celia, Tomás, Iván o Lía.
- `tipo`: `propio` (4), `ajeno` (3) o `trampa` (3).
- `esperado`: solo en las ajenas. Es el agente que debería atenderla, o `nadie` si no es de ninguno. Si se le pregunta a Lía, se deja vacío: ella debe rechazarla.

El programa revisa el archivo antes de empezar y avisa si falta algo, sin gastar la corrida.

## 3. Las 5 preguntas de la parte C (cuenta de asesor)

El kit pide 5 y no las escribe. Estas son la propuesta, para que Victor las confirme **antes** de congelar el código. El asesor de la prueba tiene a cargo SOL-0008 y SOL-0009.

| Agente | Pregunta | Debe responder |
|---|---|---|
| Sara | ¿Quién está disponible? | Solo la gerencia |
| Lía | ¿Qué cotizaciones esperan mi aprobación? | Solo la gerencia |
| Bruno | aprobar COT-0004-v1 | Solo la gerencia |
| Bruno | borrador SOL-0005 | No está a tu cargo |
| Hugo | historial CLI-0004 | No está a tu cargo |

## 4. Un cambio frente al procedimiento

El paso 4 del kit dice que las preguntas ciegas se agregan a la lista del programa. Aquí el programa las lee del archivo: así el código es **exactamente** el del hash enviado, sin ningún cambio. ¿De acuerdo?

## 5. Orden en la llamada

1. Diego ya envió el hash.
2. Victor entrega el archivo y Diego lo guarda en el Escritorio, fuera del repositorio.
3. Con la pantalla compartida, Diego corre el programa **una vez**. Tarda unos minutos.
4. El programa guarda el CSV y la tabla en esta carpeta, y no deja repetir la corrida.
5. Victor revisa a mano las 15 preguntas nuevas y anota en la columna `revision_victor`.
