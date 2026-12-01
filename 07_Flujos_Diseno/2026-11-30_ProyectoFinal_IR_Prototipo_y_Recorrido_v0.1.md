---
titulo: "Proyecto final de IR: qué hace hoy el prototipo, qué le falta y guion del recorrido de validación"
version: v0.1
fecha: 2026-11-30
autor_borrador: "Claude Opus 5.5 (Victor revisa; Diego confirma lo técnico)"
asignatura: Ingeniería de Requerimientos, Usabilidad y UX (proyecto final, requisito 5: prototipo validado con una parte interesada)
base: "psiceslivie/teamslash-landing (main, 15-nov) · psiceslivie/teamslash-api (rama mejoras-revision-22nov, d436fc8) · 2026-10-27_Elicitacion_Requerimientos_v0.1 §10.6 · Deberes IR (HU-01 a HU-09) · 2026-11-22_Deber2_Resultados_Validacion_E7 · Boveda_Sistema"
estado: borrador para la sesión de hoy; lo revisado se comprobó leyendo el código, sin ejecutarlo
tags: [proyecto-final, requerimientos, prototipo, validacion, trazabilidad]
---

# Prototipo del proyecto final de IR

> [!summary] En tres frases
> 1. El prototipo que Diego tiene en línea cubre **el camino de la solicitud**: la página web con el formulario y el permiso de datos, el aviso en Slack con sus botones, el recordatorio de los 15 minutos, el reporte del lunes y el registro con huellas.
> 2. **No se ven en la web** la ficha del cliente, el borrador con IA, la asignación por el jefe, el aviso a la gerencia a los 30 minutos ni las cuentas individuales. La ficha y el borrador se muestran en la bóveda de Obsidian con datos ficticios, y lo demás se declara «fuera del prototipo».
> 3. Antes de la sesión, Diego tiene que confirmar 6 cosas (sección 4). Lo más visible en vivo: la tarjeta de Slack todavía usa los **nombres viejos de los estados** y **muestra el teléfono**.

**Cómo leer los códigos:** `P-xx` es un elemento del prototipo (una pantalla, un botón o un mensaje). `RQ-xx` es un requerimiento de la elicitación (§10.6). `HU-xx` es una historia de usuario del Deber 2. La columna P-xx es la que se pide en la matriz de trazabilidad: la que une cada requerimiento con «su elemento del prototipo».

Recordatorio de las HU: HU-01 registro web · HU-02 aviso · HU-03 toma del pedido con la hora del primer contacto · HU-04 recordatorio a los 15 min · HU-05 historial del cliente · HU-06 borrador con IA (a, b y c) · HU-07 permiso de datos · HU-08 cuentas individuales · HU-09 asignación por el jefe.

## 1. Qué hace hoy el prototipo

Dónde se ve:
- **Web:** https://teamslash-torvesa.vercel.app (la página de Torvesa).
- **Slack:** el canal del equipo comercial. La persona invitada lo ve en la pantalla que comparte Diego.

| ID | Elemento | Dónde se ve | Qué hace (comprobado en el código) | RQ | HU |
|---|---|---|---|---|---|
| P-01 | Página de inicio: Inicio, Servicios, Nosotros, Proyectos y Contacto | Web | Presenta la empresa y lleva al formulario | — (es la puerta de entrada) | — |
| P-02 | Formulario «Cuéntanos tu proyecto» | Web, sección Contacto | Pide el nombre, el teléfono, el correo, el tipo de obra (6 opciones) y la descripción. Revisa que nada falte. El servidor guarda la solicitud con fecha y hora, le pone un código y **responde antes de mandar los avisos**, así el cliente no espera | RQ-01 | HU-01 |
| P-03 | Casilla «acepto el aviso de privacidad» | Web, al final del formulario | Sin la casilla no se envía. Lo frena la página, y también el servidor si alguien se salta la página. Se guarda la fecha del permiso y la versión del aviso | RQ-18 | HU-07 |
| P-04 | Mensaje de confirmación o de error | Web, debajo del botón Enviar | «Gracias, recibimos tu solicitud. Uno de nuestros asesores se pondrá en contacto contigo en pocos minutos». Si falla, pide revisar la conexión | RQ-01 | HU-01 |
| P-05 | Aviso de privacidad | Web, `aviso-privacidad.html` (enlace en la casilla) | Seis partes: responsable, datos y para qué, base legal, quién más los procesa, plazo y derechos. **Tiene 4 espacios marcados «por completar»** (RUC, correo de datos, lista de servicios y plazo de conservación) | RQ-18 (y RQ-19 a medias: falta el plazo) | HU-07 |
| P-06 | Asistente virtual de la página | Web, burbuja de chat | Contesta preguntas frecuentes con botones y palabras clave (servicios, precios, presupuesto en 48 h, garantía, reportes, experiencia, contacto, cotizar). **No usa IA ni guarda datos**: son respuestas escritas de antemano | — (fuera de los requerimientos) | — |
| P-07 | Tarjeta de solicitud nueva | Slack | Llega sola al canal. Muestra el nombre, la empresa, el **teléfono**, el correo, el tipo de obra, la descripción, el estado con un color y el responsable | RQ-02 | HU-02 |
| P-08 | Botón «Tomar» | Slack, en la tarjeta | Quien lo pulsa queda como responsable, el estado pasa a «En proceso» y se guarda **la hora del primer contacto**. La tarjeta se actualiza | RQ-04, RQ-05, RQ-24 | HU-03 |
| P-09 | Botones «Cotizada» y «Ganada» | Slack, en la tarjeta | Cambian el estado (por dentro se guardan como «Cotizado» y «Cerrado») | RQ-05 | — |
| P-10 | Botón «Perdida», con una ventana para el motivo | Slack, en la tarjeta | Abre una ventana con 7 motivos fijos (precio, plazo, eligió a otra empresa, no respondió, proyecto cancelado, fuera del alcance y otro). Sin motivo no se guarda | RQ-07 | — |
| P-11 | Botón «Nota», con nota y fecha de seguimiento | Slack, en la tarjeta | Guarda una nota con la fecha y el autor, y una fecha de seguimiento. Si está activado, crea un evento en Google Calendar. La última nota se ve en la tarjeta | — (parte de lo que pidió E7: el seguimiento) | — |
| P-12 | Enlace «Ver ficha» | Slack, en la tarjeta | Solo aparece si Diego configuró la dirección de la ficha. Apunta a `/ficha/<código>`, **una página que no existe en la web** | RQ-02 (el enlace a la ficha) | HU-02, HU-05 |
| P-13 | Recordatorio a los 15 minutos | Slack, mensaje en el canal | Cada minuto busca las solicitudes que siguen nuevas, sin primer contacto, con 15 minutos o más. Avisa **una sola vez**, solo con el código y el tipo de obra (sin el nombre). Menciona a la gerencia **en el mismo aviso** si está configurada | RQ-06 | HU-04 (a medias: falta el segundo aviso a los 30 min) |
| P-14 | Reporte de cada lunes | Slack, mensaje de los lunes a las 8:00 (hora de Quito) | Las solicitudes de la semana anterior, la mediana del primer contacto (el valor del medio), cuántas entraron en menos de 15 min, cuántas siguen sin contacto, los estados con los nombres nuevos, los motivos de pérdida y si el registro está íntegro. **Hoy es lunes: el de esta mañana ya debería estar en el canal** | RQ-08 | — |
| P-15 | Registro de eventos con huellas | No se ve en la web. Diego lo muestra con la clave privada (`/api/eventos/verificar`) | Cada paso (solicitud, toma, cambio de estado, recordatorio y reporte) queda con una **huella**: un código que cambia si alguien altera el dato. La verificación dice qué evento se tocó. Guarda solo códigos, sin nombres ni teléfonos, y a quien hizo el cambio lo nombra con un seudónimo (USR-xxxx) | RQ-15, RQ-16, RQ-17 | — |
| P-16 | Bot de Telegram (opcional) | Telegram, solo si Diego lo activó | La misma tarjeta y los mismos botones, más órdenes escritas: ver el reporte, listar, buscar y anotar | RQ-02, RQ-05 (copia de lo de Slack) | — |

En el código también hay avisos a Discord y Teams. Solo salen si están configurados y no hace falta mostrarlos.

## 2. Lo que no está en el prototipo y cómo se trata en la sesión

| Qué falta | RQ / HU | Cómo se muestra hoy |
|---|---|---|
| Ficha del cliente con su historial | RQ-09, RQ-13 · HU-05 | En **la bóveda de Obsidian con datos ficticios** (`07_Flujos_Diseno/Boveda_Sistema`): `02_Clientes/CLI-0001`, sus solicitudes en `03_Solicitudes` y el tablero `01_Tableros/Clientes.base`. Se aclara que no es web |
| Plantillas de cotización | RQ-10 · HU-06a | En la bóveda: `05_Plantillas_cotizacion` (residencial y remodelación) |
| Borrador de cotización con IA, aprobación antes de enviar y sin datos personales a la IA | RQ-11, RQ-12, RQ-21 · HU-06a, b y c | En la bóveda: `04_Cotizaciones/COT-0001-v1` (borrador ficticio sin precios, marcado «Borrador»). El programa que lo arma no está en estos dos repos: está en el repo de la prueba de concepto (`teamslash-poc`). Se muestra el resultado, no se genera en vivo |
| Asignación por el jefe y reasignación | HU-09 (sale de E7) | **Fuera del prototipo.** Hoy queda responsable el primero que pulsa «Tomar». Se explica con la HU-09 y se pregunta si esa regla le sirve |
| Aviso a la gerencia a los 30 minutos | HU-04 (cambio de E7) | **Fuera del prototipo.** Hoy la gerencia aparece en el mismo aviso de los 15 min. En el código está marcado como pendiente |
| Cuentas individuales con permiso de la gerencia | RQ-20 · HU-08 | **Fuera del prototipo.** No hay inicio de sesión: entra quien es miembro del canal de Slack, y el resto usa la clave privada. Se explica con palabras |
| Registro manual de un pedido que llegó por WhatsApp o por teléfono | RQ-03 | **Fuera del prototipo.** No hay pantalla para eso |
| Ver las fichas sin internet | RQ-14 | Fuera (en el MoSCoW es Won't). Si se quiere, se muestra Obsidian en el celular en modo avión |
| Borrar los datos cuando se cumple el plazo | RQ-19 | **Fuera del prototipo.** Además falta que la gerencia fije el plazo (PEN-04) |
| Campo de empresa y canal de origen en el formulario | HU-01 (cambio de E7) | **No está.** El servidor acepta «empresa», pero el formulario no la pide. El canal de origen no existe. Sirve como pedido de cambio si la persona lo repite |
| Mensaje «te contactamos en máximo 15 minutos» | HU-01 (cambio de E7) | **No está:** dice «en pocos minutos». Se muestra como pedido de cambio pendiente |
| Vista de carga por asesor | Fuera del alcance (E7) | En la bóveda existe el tablero `01_Tableros/Pendientes por vendedor.base`. Se puede mostrar como idea |
| Puntaje de usabilidad SUS ≥ 68 | RQ-22 | No es una pantalla, es una medición. Hoy no se aplica (DEC-21) |

## 3. Guion del recorrido (sesión de validación, 30 a 35 minutos)

**Antes de empezar:**
- Solo se usan **datos ficticios**. La persona no escribe sus datos reales.
- Ficticio 1: nombre «Prueba Validación Uno», teléfono 0990000001, correo prueba1@ejemplo.com, tipo de obra «Remodelación», descripción «Cocina de 12 m2 en Quito, inicio en enero».
- Ficticio 2: nombre «Prueba Validación Dos», teléfono 0990000002, correo prueba2@ejemplo.com, tipo de obra «Mantenimiento», descripción «Revisión de humedad en una pared».
- **No usar los signos < y >** en la descripción (ver riesgo A4).
- Quién hace qué: Victor conduce y pregunta, Diego comparte la pantalla de Slack, y uno de los dos anota en la tabla del final.

| Paso | Min. | Qué hace la persona | Preguntas | Qué anotar |
|---|---|---|---|---|
| 0 | 2 | Escucha para qué es la sesión: revisar si el prototipo hace lo que necesita su equipo, no evaluarla a ella. Se pide permiso para anotar y, si se graba, para grabar | — | Permiso sí o no, la hora de inicio y su cargo (sin el nombre en este archivo) |
| 1 | 2 | Diego manda la **solicitud ficticia 2** y no se toca (sirve para ver el recordatorio en el paso 9) | — | La hora exacta del envío |
| 2 | 2 | Entra a https://teamslash-torvesa.vercel.app y recorre la página (P-01) | ¿Un cliente suyo entendería qué hacer para pedir una cotización? | Observación |
| 3 | 2 | Abre el asistente del chat y prueba 2 o 3 botones (P-06) | ¿Le sirve o le estorba? ¿Qué pregunta le falta? | Observación. Aclararle que las respuestas son de muestra |
| 4 | 3 | Llena el formulario con la **solicitud ficticia 1** y pulsa Enviar **sin marcar la casilla** (P-02, P-03) | ¿Le falta o le sobra algún dato al formulario (empresa, canal, presupuesto)? | Defecto o cambio |
| 5 | 2 | Abre el aviso de privacidad desde la casilla (P-05) | ¿Se entiende? ¿Lo leería un cliente? | Observación. Los espacios «por completar» son conocidos y no cuentan como defecto nuevo |
| 6 | 2 | Marca la casilla y envía. Lee el mensaje de confirmación (P-04) | ¿El mensaje debería prometer un plazo, como «máximo 15 minutos»? | Cambio (confirma o no lo que pidió E7) |
| 7 | 4 | Mira en Slack la tarjeta que acaba de llegar (P-07), y si aparece, el enlace «Ver ficha» (P-12) | ¿Con esta tarjeta sabría a quién llamar y qué ofrecer? ¿Debe verse el teléfono en un canal que lee todo el equipo? | Cuánto tardó en llegar (en segundos), los datos que sobran o faltan y si el enlace se abrió |
| 8 | 4 | Pulsa «Tomar», después «Nota» con una fecha de seguimiento, y después «Cotizada» (P-08, P-11, P-09) | ¿En qué momento su equipo considera que un cliente ya fue atendido: al tomarlo o al hablar con él? ¿Los nombres de los estados son los que usan? | Defecto o cambio. Anotar si ve «En proceso» o «Cerrado» en vez de «En contacto» o «Ganada» |
| 9 | 3 | Mira el **recordatorio** de la solicitud ficticia 2, que sale al cumplir 15 minutos desde el paso 1 (P-13) | ¿A quién debe llegar primero y cuándo debe enterarse la gerencia? | La hora en que salió y si menciona a la gerencia |
| 10 | 3 | En la solicitud ficticia 2, pulsa «Perdida» y elige un motivo (P-10) | ¿Falta algún motivo de pérdida que vean seguido? | Los motivos que faltan (sirve para PEN-07) |
| 11 | 2 | Mira el reporte del lunes en el canal (P-14) | ¿Esto le sirve a un jefe cada semana? ¿Qué le agregaría? | Observación o cambio |
| 12 | 4 | Fuera de la web: en Obsidian, la ficha `CLI-0001`, la plantilla y el borrador `COT-0001-v1` (sección 2) | ¿Confiaría en un borrador así si siempre lo revisa una persona? ¿Qué debe tener sí o sí la ficha de un cliente? | Observación o cambio |
| 13 | 3 | Cierre | De todo lo que vio, ¿cuáles son las 3 cosas que no pueden faltar? ¿Cambiaría algo antes de usarlo con su equipo? | Su orden de prioridad y los pedidos de cambio, con sus palabras. Anotar la hora de fin |

Pasos 0 a 13: entre 34 y 38 minutos. Si falta tiempo, el paso 3 y el 11 se acortan.

### Tabla de observaciones (se llena en la sesión)

En **Tipo** va: defecto (algo que no funciona como dice el requerimiento), cambio (pide algo distinto o nuevo: esto se vuelve una solicitud de cambio SC-xx) u ok (lo aprueba como está).

| ID | Paso | Lo que dijo o pasó (con sus palabras) | Tipo | Elemento | RQ / HU afectado |
|---|---|---|---|---|---|
| OBS-01 | | | | P- | |
| OBS-02 | | | | P- | |
| OBS-03 | | | | P- | |
| OBS-04 | | | | P- | |
| OBS-05 | | | | P- | |
| OBS-06 | | | | P- | |
| OBS-07 | | | | P- | |
| OBS-08 | | | | P- | |
| OBS-09 | | | | P- | |
| OBS-10 | | | | P- | |
| OBS-11 | | | | P- | |
| OBS-12 | | | | P- | |

Datos de la sesión: fecha, hora de inicio y de fin, modalidad (Teams o presencial), cargo de la persona (el nombre va solo en el acta firmada, en `05_Datos_Campo/_crudo/`), y quién condujo y quién anotó.

**Después de la sesión:** Diego marca las dos solicitudes ficticias como «Perdida» con el motivo «Otro» y anota sus códigos. Así no se mezclan con las reales en el reporte del próximo lunes.

## 4. Riesgos antes de la demo

**Lo que puede fallar en vivo** (sale de `docs/TAREAS_DIEGO.md`, A1 a A6, y de leer el código):

| Riesgo | Qué se vería en vivo | Qué hacer hoy |
|---|---|---|
| A1, nombres viejos de los estados | La tarjeta dice «En proceso», «Cotizado», «Cerrado» y «Archivado», y el reporte dice «En contacto», «Cotizada», «Ganada» y «Perdida» | Avisar antes de que lo note y anotarlo como defecto conocido (es la refactorización HT-01) |
| A2, sin límite de envíos | Nada en la demo, pero cualquiera con la página puede llenar el canal de solicitudes | No compartir la dirección fuera de la sesión |
| A3, sin largo máximo | Una descripción muy larga (más de 3.000 caracteres) hace que la tarjeta **no llegue** a Slack | Usar las descripciones cortas del guion |
| A4, texto sin limpiar en Slack | Escribir `<!channel>` o un enlace con < > avisa a todo el canal o muestra un enlace falso | No usar < ni > en la descripción |
| A5, claves viejas en el historial de la página | Nada en la demo. Es un riesgo para los datos de los prospectos | Diego confirma en Railway que la clave privada es nueva (no se copia aquí) |
| A6, Telegram abierto si falta su secreto | Cualquiera podría cambiar estados por Telegram | No mostrar Telegram (P-16) si Diego no confirma que el secreto está puesto |
| «Ver ficha» sin página | El enlace abre una página que no existe, o no aparece | Mostrar la ficha en Obsidian (sección 2) |
| Teléfono en la tarjeta (PD-01) | El teléfono del cliente se ve en todo el canal. Choca con lo que se decidió con E7 (que el teléfono no va en Slack, por la LOPDP) | Decirlo como pendiente conocido y preguntar en el paso 7 |
| El asistente del chat promete cosas | Dice «presupuesto en 48 horas», «precio cerrado» y «agentes de IA», y nada de eso es un requerimiento validado | Aclarar que son textos de muestra |
| Rama desplegada | Si en Railway corre la versión del 15-nov y no la mejora del 22-nov, el formulario espera a que salgan los avisos antes de confirmar | Diego confirma qué versión corre |
| Ejemplo del teléfono | El formulario muestra «33 1234 5678», que es un formato de México | Defecto menor: anotarlo |

**Qué tiene que confirmar Diego antes de la sesión:**
1. Que la página abre y que `https://teamslash-api-production-772d.up.railway.app/health` responde. Es la dirección que dice si el servidor está vivo.
2. A qué canal de Slack llegan las tarjetas, que él lo pueda compartir en pantalla y que el envío de prueba llegue.
3. Qué versión del servidor está desplegada (la del 15-nov o la mejora del 22-nov).
4. Que el recordatorio está en 15 minutos y si la gerencia está configurada para que la mencione.
5. Si el enlace «Ver ficha» está activo y a dónde lleva.
6. Si Telegram está activo y con su secreto puesto. Si no, no se muestra.

## Lo que no se revisó
- No se ejecutó nada: ni el sitio, ni las pruebas, ni Slack. Todo sale de leer el código. Lo que de verdad está configurado en Railway (canal, gerencia, enlace de la ficha, Telegram) lo confirma Diego.
- El repo `teamslash-poc` (el que sincroniza con la bóveda y arma el borrador con IA) no se clonó: lo del borrador sale de `2026-11-15_Resumen_Prueba_Concepto.md` y de la bóveda de ejemplo.
