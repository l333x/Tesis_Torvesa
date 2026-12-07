# Reporte de Diego · prototipo TEAMSLASH, fases 1 a 5 (6 y 7-dic-2026)

**Para:** Víctor · **De:** Diego (con Claude) · **Estado:** propuesta; el Cap. IV no se tocó (IA_DIEGO.md §1 y §7).

## En cinco líneas

1. Entre el 6 y el 7 de diciembre el prototipo pasó de «prueba de concepto del 8-nov» a un sistema que funciona en línea con datos ficticios: formulario, API, Slack con roles, bóveda sincronizada y asistente de IA con aprobación.
2. Quedan funcionando en la prueba de concepto 27 de los 32 requisitos de la SRS v0.2: 19 vistos en el Slack real, 6 solo con pruebas automáticas, 1 con un cambio (RQ-13) y 1 sin prueba registrada (RQ-31). El detalle está en la tabla de la sección 2.
3. No están programados RQ-03 (registro desde el celular), RQ-14 (sin conexión, Won't) ni RQ-19 (borrado al vencer el plazo). RQ-22 y RQ-23 son de la validación.
4. Para el Cap. IV propongo cambiar la Tabla 10, la Tabla 11, la columna de estado de la Tabla 12, dos filas de la Tabla 17 y la nota de la Figura 7 (sección 3).
5. Hay 5 decisiones para ti o la tutora (sección 5). La más urgente es el plan de Railway: la prueba gratuita se acaba el 9-dic, más o menos.

Todo usa datos ficticios.

**Horas de Diego (estimadas): unas 5 horas en total.** No hay un registro de tiempo. La estimación sale de la hora de los commits en los tres repositorios del prototipo y en este:

| Día | Desde · hasta | Horas | Qué se hizo |
|---|---|---|---|
| 6-dic | ≈ 18:40 · 22:00 | ≈ 3,5 h | Plan de las 6 fases y revisión de la página (desde ≈ 1 h antes del primer commit, a las 19:40). Fases 1 a 4: los commits van de las 19:40 a las 21:41. Después, la configuración de Slack y Railway y las pruebas con dos cuentas; el bot de la Bóveda funcionó hasta las 21:54 |
| 7-dic | ≈ 12:10 · 13:15 | ≈ 1,25 h | Cierre de la fase 4 y fase 5 (commits de 12:21 a 13:11), pruebas de Diego en Slack (borradores y aprobaciones) y este reporte (13:06) |

*Nota.* La hora de inicio de cada día es la estimada, no la del primer commit: antes de ese commit hubo planificación y revisión. [VERIFICAR-DIEGO: confirmar o corregir las horas antes de pasarlas al registro de contribuciones]

## 1. Qué se construyó (fases del plan «Prototipo» del 6-dic)

| Fase | Qué quedó funcionando | Evidencia |
|---|---|---|
| 1. Página | La página del formulario se revisó y se publicó (`teamslash-torvesa.vercel.app`). Tiene la página «Cómo funciona TEAMSLASH» y el aviso de privacidad v0.2. Se quitaron el teléfono, el correo y la dirección de Torvesa porque `torvesa.ec` no existe | Repo `teamslash-landing`, `main` (6-dic) |
| 2. API ordenada y segura | Los estados usan los nombres de la tesis (Nueva, En contacto, Cotizada, Ganada, Perdida). Hay validación con lista blanca, límite de peticiones por IP y errores sin detalle técnico. Telegram queda cerrado por defecto, el aviso a Slack se reintenta (RQ-32) y el calendario no lleva datos personales | `teamslash-api` PR #2, en Railway |
| 3. Slack con roles | Con el comando `/teamslash`, la gerencia da de alta y de baja las cuentas, asigna y reasigna. Hay un canal privado de gerencia. Un asesor no puede reasignar | PR #3. Prueba en el Slack real con dos cuentas el 7-dic (CLI-0009) |
| 4. Bóveda en la PC | La bóveda de Obsidian se sincroniza cada minuto desde la API. Un segundo bot de Slack («TEAMSLASH Bóveda», privado, por mensaje directo) consulta la bóveda con los mismos roles y nunca muestra datos de contacto | `teamslash-api` PR #4 y #5; `teamslash-poc` PR #1 |
| 5. Agentes de IA | Desde Slack: `borrador SOL-xxxx` arma el borrador de cotización con el asistente, sin precios y citando los documentos. La gerencia lo aprueba con un botón y queda quién y cuándo. `historial CLI-xxxx` muestra todo lo del cliente | `teamslash-poc` PR #2. Prueba en el Slack real el 7-dic: 3 borradores en 14 a 22 s y 2 aprobaciones de la gerencia |

**Cómo se probó:**
- La API tiene 13 grupos de pruebas automáticas, con 63 comprobaciones. La bóveda tiene 4 programas de prueba: sincronización, bot, agentes y privacidad. Todos pasan.
- Las pruebas en Slack se hicieron con dos cuentas: gerencia (Diego) y asesor (Vash Rockstar, cuenta de prueba), más una tercera cuenta sin rol.
- **No se probó en el Slack real** que la cuenta de asesor reciba la negativa del bot de la Bóveda (por ejemplo, al pedir `pendientes` o una ficha ajena). Las pruebas automáticas sí lo cubren.

## 2. Estado de los 32 requisitos de la SRS v0.2 al 7-dic

Leyenda:
- **Real:** funciona en la prueba de concepto y se vio en el Slack real.
- **Automática:** funciona; solo se comprobó con pruebas automáticas.
- **No programado.**
- **N/A:** no es una función.

| RQ | Qué pide (resumen) | Estado | Nota |
|---|---|---|---|
| RQ-01 | Registrar la solicitud con fecha y hora | Real | Falta medir los 5 segundos en el servidor |
| RQ-02 | Alerta al equipo | Real | Tarjeta en Slack; falta medir los 5 segundos |
| RQ-03 | Registrar desde el celular lo que llega por WhatsApp o teléfono | No programado | La API ya acepta los canales «mensajería» y «teléfono», pero falta la pantalla |
| RQ-04 | Responsable único | Real | En 10 pruebas con dos personas pulsando «Tomar» a la vez, ninguna quedó con dos responsables |
| RQ-05 | Cinco estados con historial | Real | |
| RQ-06 | Recordatorio a los 15 min y aviso a la gerencia | Real | Los avisos aparecieron en el canal de gerencia. Hoy avisa las 24 horas, sin horario laboral |
| RQ-07 | Motivo obligatorio al perder | Real | La lista de motivos es provisional (PEN-07) |
| RQ-08 | Reporte de cada lunes | Automática | Falta ver uno en el Slack real |
| RQ-09 | Ficha por cliente en la bóveda | Real | Sincronización cada 60 s |
| RQ-10 | Plantilla por tipo de obra | Real | Solo hay 2, provisionales (PEN-12) |
| RQ-11 | Borrador del asistente con sus documentos | Real | Sin precios; si no hay cotizaciones anteriores, lo dice |
| RQ-12 | Aprobación humana antes de enviar | Real | Solo la gerencia aprueba. Aprobar no envía nada |
| RQ-13 | Buscar al cliente y ver su historial | Real, con un cambio | Busca por código o por tipo de obra, **no por nombre** (ver la decisión 2) |
| RQ-14 | Fichas sin conexión | No programado | Won't en la SRS v0.2 |
| RQ-15 y RQ-16 | Registro con huellas y su verificación | Automática | 3 de 3 alteraciones detectadas (8-nov) |
| RQ-17 | Solo huellas y códigos en el registro | Automática | Las 37 acciones de la prueba guardan la cuenta seudonimizada |
| RQ-18 | Consentimiento en el formulario | Real | Aviso v0.2 |
| RQ-19 | Borrar o anonimizar al vencer el plazo | No programado | Falta que la gerencia fije el plazo |
| RQ-20 | Cuentas individuales autorizadas | Real | Una cuenta sin alta recibe «no autorizada» en el bot de la Bóveda (Slack real) y en `/teamslash` (prueba automática) |
| RQ-21 | Solo códigos al servicio de IA | Automática y real | Antes de cada llamada se revisa el texto. Si hay un nombre, un teléfono o un correo, se detiene |
| RQ-22 | Usabilidad aceptable | N/A | Se mide en la validación |
| RQ-23 | Validación de dos semanas | N/A | Depende de Torvesa y de la DEC-21 |
| RQ-24 | Hora del primer contacto | Real | |
| RQ-25 y RQ-28 | La gerencia asigna y reasigna, con quién y cuándo | Real | 5 y 5 en las pruebas automáticas; también en el Slack real |
| RQ-26 | Mensaje de «lo contactamos en 15 minutos» | Real | En la página publicada |
| RQ-27 | Quién aprobó el borrador y cuándo | Real | COT-0002 y COT-0003, aprobadas por la gerencia el 7-dic |
| RQ-29 | Un asesor no reasigna | Real | |
| RQ-30 | Baja de una cuenta → sus solicitudes pasan a «por reasignar» | Automática | 3 de 3 en la prueba |
| RQ-31 | El formulario exige el tipo de obra y la descripción | Programado, sin prueba registrada | Está en la página y en la validación de la API; falta registrar una prueba |
| RQ-32 | Reintentar el aviso y dejar una lista de pendientes | Automática | |

*Cuentas* (RQ-15, RQ-16, RQ-25 y RQ-28 se cuentan por separado):
- **Real: 19.** RQ-21 se cuenta aquí, porque también se comprobó en el Slack real.
- **Automática: 6.**
- **Con un cambio: 1** (RQ-13).
- **Sin prueba registrada: 1** (RQ-31).
- **No programados: 3** (RQ-03, RQ-14 y RQ-19).
- **N/A: 2** (RQ-22 y RQ-23).
- **Total: 32.**

## 3. Texto propuesto para el Cap. IV (v0.7 → v0.8, lo decides tú)

### 3.1 Tabla 10 (reemplazo completo)

**Tabla 10.** *Estado de las funciones del sistema al 7 de diciembre de 2026*

| Función | Estado |
|---|---|
| Formulario web con consentimiento y aviso de privacidad (RQ-18, RQ-26, RQ-31) | Funciona en la prueba de concepto |
| Aviso al equipo con reintentos si el canal falla (RQ-02, RQ-32) | Funciona en la prueba de concepto |
| Cinco estados, motivo de pérdida obligatorio, recordatorio a los 15 minutos y reporte semanal (RQ-05 a RQ-08) | Funcionan en la prueba de concepto; el reporte semanal solo se probó con pruebas automáticas |
| Cuentas con rol: la gerencia da de alta, asigna y reasigna; un asesor no puede reasignar (RQ-04, RQ-20, RQ-25, RQ-28 a RQ-30) | Funciona en la prueba de concepto |
| Hora del primer contacto (RQ-24) | Funciona en la prueba de concepto |
| Registro con huellas SHA-256 encadenadas y su verificación (RQ-15 a RQ-17) | Funciona; en la prueba detectó tres de tres alteraciones |
| Bóveda sincronizada con el registro de solicitudes y consulta por Slack según el rol (RQ-09, RQ-13) | Funciona en la prueba de concepto |
| Borrador de cotización con el asistente, sin precios y con los documentos citados (RQ-10, RQ-11, RQ-21) | Funciona en la prueba de concepto; tarda entre 14 y 22 segundos |
| Aprobación de la gerencia, con quién y cuándo, antes de enviar (RQ-12, RQ-27) | Funciona en la prueba de concepto |
| Registro desde el celular de lo que llega por WhatsApp o teléfono (RQ-03) | Diseñado; no programado |
| Borrado o anonimización al vencer el plazo de conservación (RQ-19) | Diseñado; falta que la gerencia fije el plazo |

*Nota.* Elaboración propia a partir de las pruebas automáticas y de las pruebas en Slack del 6 y 7 de diciembre de 2026, con datos ficticios.

### 3.2 Párrafo antes de la Tabla 10 (reemplaza «El 8 de noviembre el sistema volvió a estar en línea…»)

> El 8 de noviembre el sistema volvió a estar en línea y la prueba de concepto recorrió el flujo completo con datos ficticios (Figura 11). Entre el 6 y el 7 de diciembre se completó en cinco pasos: la página del formulario, una API con validación y límites, cuentas con rol en Slack, la bóveda sincronizada con el registro de solicitudes y el asistente que prepara borradores que la gerencia aprueba. La Tabla 10 resume el estado de cada función.

### 3.3 Componentes del sistema (agregar al final de la sección)

> La bóveda y el asistente corren en un computador de la empresa y no en el servidor. Así, las fichas y los borradores no salen de la empresa, salvo el texto que se envía al servicio de IA, que lleva solo códigos (RQ-21). El equipo los consulta desde Slack con un segundo bot privado, que conecta desde ese computador y no necesita una dirección pública. Responde según el rol: un asesor ve solo sus clientes y la gerencia ve todos y aprueba los borradores. La contrapartida es que la consulta funciona solo mientras ese computador está encendido. [DECIDIR-VÍCTOR: si esta limitación va en el capítulo V]

### 3.4 Tabla 11, la bóveda (dos filas cambian)

| Carpeta | Qué guarda | Requisito |
|---|---|---|
| Cotizaciones | Cada borrador del asistente con sus versiones, los documentos que usó, quién lo aprobó y cuándo, y su huella al enviarse | RQ-11, RQ-12, RQ-27, RQ-15 |
| Tableros | Pendientes por vendedor, clientes por responsable, borradores por revisar, cotizaciones aprobadas por enviar y cotizaciones que esperan respuesta | RQ-08, RQ-12 |

### 3.5 Tabla 12, LOPDP (columna «Estado al 7-dic»)

| Obligación | Estado al 7-dic |
|---|---|
| Base legal / consentimiento | Funciona en la prueba de concepto (aviso v0.2) |
| Informar al titular | Aviso v0.2 publicado. Siguen faltando el RUC, el correo de contacto y el plazo de conservación de Torvesa |
| Medidas de seguridad | Cuentas individuales con rol, límite de peticiones, claves del servidor separadas (16-nov) y huellas. Parcial: la conexión a la base cifra, pero todavía no verifica el certificado del servidor (anotado en el código como atajo) |
| Transferencia a otro país | Funciona en la prueba de concepto. Antes de cada llamada al asistente se revisa que no vaya un nombre, un teléfono ni un correo; si aparece uno, no se envía nada |

### 3.6 Tabla 17, riesgos

- **Fila «La clave del servidor está visible…»:** nivel actual 5, medio. Las claves se separaron el 16-nov: la del formulario solo crea solicitudes. Diego mantiene abierto el hallazgo QA-01 (la clave vieja en el historial del repositorio), así que **no** se marca como resuelto.
- **Fila nueva:** «El servidor de prueba se apaga al terminar el plan gratuito». Railway mostraba el 7-dic «2 days or $3.88 left». Si se acaba antes de la validación o de la defensa, la API y la base se apagan. Mitigación: decidir el plan o el proveedor (decisión 1). [DECIDIR-VÍCTOR: nivel del riesgo]

### 3.7 Nota de la Figura 7

Hoy dice que la aprobación de la gerencia está «dibujada como opcional hasta confirmar si existe en la empresa». La prueba de concepto ya la exige (RQ-12 y RQ-27 de la SRS v0.2). Propongo:

> *Nota.* Elaboración propia. En la prueba de concepto solo la gerencia aprueba los borradores (RQ-12 y RQ-27); falta confirmar con la empresa si esa práctica existe hoy [FALTA-DATO: si la gerencia aprueba las cotizaciones antes de enviarlas].

## 4. Atajos del código (insumo para las limitaciones del cap. V)

Salen de `grep -rn "atajo:"` en la API al 7-dic. Son 15. Los que pesan para la tesis:

- Los recordatorios avisan las 24 horas, sin horario laboral, hasta que Torvesa lo fije.
- Los tipos de obra y los motivos de pérdida son listas provisionales (PEN-12 y PEN-07).
- Con dos o más copias del servidor, el recordatorio podría salir doble. Hoy hay una sola copia.
- La conexión a la base cifra, pero todavía no verifica el certificado.
- La ficha pública del cliente (`/ficha/CLI-xxxx`) todavía no existe (QA-17). La consulta se hace por el bot de la Bóveda.
- Bóveda y asistente:
  - funcionan solo con la PC encendida;
  - el asistente usa por ahora la suscripción de Claude de Diego (`claude -p`) y no la API por consumo que supone el estudio de costos (ver la decisión 3).

## 5. Decisiones

1. **Railway** (Diego y tú): pagar el plan Hobby o pasar a otro proveedor antes de que se acabe la prueba. Sin esto, la demostración del 15-dic queda en riesgo.
2. **RQ-13** (tú y la tutora): la SRS pide buscar «por código, nombre o tipo de obra». El bot no busca por nombre a propósito: el nombre vive solo en la carpeta de contactos, que el bot y el asistente no leen (RQ-09 y RQ-21). Propongo cambiar el criterio a «por código o tipo de obra; por nombre, solo desde la PC con acceso a contactos».
3. **Costo del asistente** (tú): el estudio de costos supone la API por consumo. La prueba de concepto usa `claude -p` con la suscripción de Diego. En operación habría que cambiar a la API; el código ya está preparado para eso (cambia una sola función).
4. **Modelo** (tú): Claude Sonnet 5.5 (A36) sigue esperando tu visto bueno.
5. **Cap. IV v0.8** (tú): si aplicas las propuestas de la sección 3 o prefieres que las redacte tu IA con tu voz.
