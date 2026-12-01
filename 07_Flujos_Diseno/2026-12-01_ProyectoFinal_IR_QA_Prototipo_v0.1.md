---
tipo: informe-qa
version: v0.1
fecha: 2026-12-01
autor: Claude (revisión QA, sin cambios en el código)
contra: 07_Flujos_Diseno/2026-11-30_ProyectoFinal_IR_SRS_v0.1.md
---

# QA del prototipo TEAMSLASH / landing Torvesa (v0.1, 1-dic-2026)

**Qué se revisó:** el sitio público `teamslash-torvesa.vercel.app` (escritorio y ancho de 390 px), la API en Railway (solo pruebas que no guardan datos, más un envío de prueba) y el código de los dos repositorios privados:
- landing: rama `main` (último commit del 15-nov). **No existe** la rama `mejoras-revision-22nov` en este repositorio;
- API: rama `mejoras-revision-22nov` (último commit del 22-nov). La rama `main` de la API es del **23-jul** y no tiene ninguna de las mejoras de noviembre.

Lo publicado en Vercel es idéntico, byte a byte (salvo los saltos de línea), a la rama `main` de la landing.

**Envío de prueba:** se envió **un solo** formulario con datos ficticios (nombre «Prueba QA», correo qa@example.com, teléfono 0990000000, tipo Remodelación, descripción «Prueba QA del prototipo… ignorar», casilla marcada). Respondió bien en 732 ms. **Ese envío llegó a la base de datos y al Slack del equipo**: hay que borrarlo o marcarlo como prueba. La empresa no se pudo indicar porque el formulario no tiene ese campo.

## 1. Resumen en 5 líneas

1. El sitio carga rápido (unos 0,26 s hasta el primer byte y 0,66 s hasta la carga completa), no tiene errores de consola ni enlaces internos rotos, y se ve bien a 390 px, sin desplazamiento horizontal.
2. El consentimiento LOPDP (RQ-18), la clave pública que solo crea solicitudes, CORS cerrado, la firma de Slack y la cadena de huellas (RQ-15/16) **funcionan**.
3. Se confirman los 5 defectos conocidos: la tarjeta de Slack muestra el teléfono **y también el correo**, «Ver ficha» lleva a una página que no existe, siguen los estados viejos, el chatbot y la portada prometen «48 h» y «precio cerrado», y la SC-05 no está hecha.
4. Lo más grave nuevo es esto: una clave de la API quedó publicada en el historial de git de la landing y no se sabe si se rotó; además, no hay límite de envíos, el aviso de Slack se pierde sin reintento, y el evento de Google Calendar lleva el teléfono y el correo a un tercer servicio que el aviso de privacidad no nombra.
5. Faltan por completo los Must RQ-20 (cuentas individuales) y la parte de RQ-24 del canal de contacto, y la RQ-06 menciona a la gerencia a los 15 min en vez de a los 30.

## 2. Tabla de hallazgos

Gravedad: **A** = bloquea la entrega o expone datos; **M** = incumple un RQ o confunde al usuario; **B** = mejora menor.
Quién lo arregla: **Téc.** = responsable técnico del equipo (código); **Neg.** = responsable de la tesis y del negocio (textos, SRS); **Ger.** = la gerencia de Torvesa tiene que dar el dato.

| ID | Dónde | Qué pasa | Cómo se reproduce | Grav. | RQ | Mejora propuesta | Quién |
|---|---|---|---|---|---|---|---|
| QA-01 | Repo landing, historial de `js/main.js` | La clave que usó el formulario entre el 8 y el 15-nov (una clave hexadecimal de 64 caracteres) sigue en el historial de git. Antes del 15-nov había una sola clave, así que esa era la que lee y modifica. **No se comprobó** si hoy sigue valiendo (no se usó, a propósito) | `git log -p -- "landing torvesa/js/main.js"` en el commit del 8-nov | **A** (si no se rotó) | RQ-20, RQ-17, LOPDP | Confirmar en Railway que la clave privada actual **no** es la del 8-nov; si lo es, regenerarla. Decidir si se limpia el historial | Téc. |
| QA-02 | API, `services/slack.js` y `notify.js` (Discord, Teams y Telegram igual) | La tarjeta del aviso muestra **Teléfono** y **Email** del prospecto, y la descripción completa | Código, líneas 65-71 de `construirBlocks`; envío de prueba QA | **A** | RQ-02, HU-02, SC-03 (rechazada), CON-08 | Quitar teléfono y correo de todas las tarjetas; dejar nombre, empresa, tipo de obra, si está asignada y el enlace | Téc. |
| QA-03 | API, `services/calendar.js` | El evento de seguimiento en Google Calendar incluye el nombre, el teléfono y el correo del cliente. Google no figura en el aviso de privacidad | Código, líneas 38-43 | **M** | RQ-17 (minimización), RQ-18 (aviso) | Poner solo el código del cliente y el enlace a la ficha; o nombrar a Google en el aviso | Téc. y Neg. |
| QA-04 | API, `POST /api/leads` | No hay límite de envíos por IP ni captcha. La clave pública está en el navegador (es lo esperado), así que cualquiera puede crear miles de solicitudes falsas con un script y llenar el canal de Slack. CORS no lo impide porque solo frena a los navegadores | Código: no existe ningún limitador; `curl` con la clave pública llega a la API desde fuera del sitio | **M** | RQ-02 (el canal se vuelve inútil) | Límite por IP (por ejemplo 5 por minuto con `express-rate-limit`) y un campo trampa (honeypot) en el formulario | Téc. |
| QA-05 | API, `notify.js` | Si Slack falla, el aviso **se pierde**: no hay reintento y el fallo solo queda en la consola de Railway, no en la base ni en el registro de eventos. El recordatorio de los 15 min sí reintenta | Código, `notificarNuevoLead` | **M** | RQ-02, HU-02 («el fallo queda registrado») | Guardar `aviso_enviado` en la tabla y reintentar en la vuelta de cada minuto, como el recordatorio; registrar un evento `aviso_fallido` | Téc. |
| QA-06 | API, `services/slack.js` | La descripción y la empresa van sin escapar en texto *mrkdwn* de Slack y sin límite de largo. Un texto de más de 3000 caracteres supera el máximo de Slack para un bloque y el aviso entero falla (y con QA-05 se pierde). Un texto como `<!channel>` o un enlace con formato podría notificar a todo el canal o disfrazar un enlace. **No se probó en vivo** (habría sido un segundo envío) | Código, líneas 65-71; límite documentado por Slack | **M** | RQ-02 | Cortar los campos (por ejemplo 500 caracteres), escapar `<`, `>` y `&` en *mrkdwn* y poner `maxlength` en el formulario | Téc. |
| QA-07 | API, validación del servidor | No hay largo máximo en ningún campo (nombre, correo, descripción). Solo frena el límite de 100 KB del cuerpo de Express | Código, `validarLead` | B | RQ-01 | Largo máximo por campo y lista cerrada para `servicio` | Téc. |
| QA-08 | Landing, formulario | El teléfono con letras («abcdefg») pasa la validación del navegador; la API lo rechaza (400), pero el usuario ve «No pudimos enviar tu solicitud. **Revisa tu conexión**», un mensaje falso. Lo mismo pasa con cualquier 400 | Probado: el navegador no marca error en el teléfono; `curl` con «abcdefg» devuelve 400 «telefono invalido» | **M** | RQ-01, HU-01 («me dice cuál falta») | Validar el teléfono en el navegador (7 a 15 dígitos) y mostrar los `detalles` del 400 junto al campo | Téc. |
| QA-09 | Landing, formulario | La descripción es opcional y no hay campo de empresa. El formulario se envía sin descripción | Probado con el código: `textarea` sin `required` | **M** | **SC-05 (aceptada)**, RQ-01, RQ-02 (empresa) | Descripción obligatoria (mínimo unos 20 caracteres) y campo opcional «Empresa» | Téc. |
| QA-10 | Landing, mensaje de éxito | Dice «se pondrá en contacto contigo **en pocos minutos**»; la RQ-01 pide «en 15 minutos o menos» | Envío de prueba | B | RQ-01, HU-01 | Cambiar el texto por «en 15 minutos o menos» (o lo que valide Torvesa) | Téc. y Neg. |
| QA-11 | API, base de datos | No se guarda el **canal de origen** de la solicitud (no hay columna; solo el evento dice «formulario») | `db.js`, `SCHEMA` | **M** | RQ-01 (Must) | Columna `canal` (formulario, mensajería, teléfono), necesaria también para RQ-03 | Téc. |
| QA-12 | API, botón «Tomar» de Slack | «Tomar» no pide el canal del contacto (llamada, mensajería o correo) ni permite registrar un intento sin respuesta. Además, «Cotizada» y «Ganada» también cuentan como primer contacto | `routes/slack.js` y `ESTADOS_CONTACTO` en `db.js` | **M** | **RQ-24 (Must)**, HU-03 | Modal al tomar, con el canal obligatorio, y un botón «Intento sin respuesta» que solo deje historial | Téc. |
| QA-13 | API, botón «Tomar» | Si otra persona ya tomó la solicitud, el responsable no cambia (bien), pero no se le dice a quien pulsa quién la tiene, y cualquiera del canal puede marcar Ganada o Perdida una solicitud ajena | `actualizarEstado` en `db.js` | **M** | RQ-04 (Must), HU-03 | Responder con un mensaje efímero «La tiene USR-…» y permitir cambios de estado solo al responsable o a la gerencia | Téc. |
| QA-14 | API, identidad | No hay cuentas individuales aprobadas por la gerencia: quien está en el canal de Slack puede operar, y se identifica por su nombre de usuario de Slack. No hay lista de cuentas ni desactivación. No existe asignar ni reasignar | Código completo; no hay tabla de usuarios | **M** | **RQ-20 (Must)**, RQ-25, HU-08, HU-09 | Tabla de cuentas autorizadas (ID de Slack y rol), verificación en cada clic y botones de asignar y reasignar solo para la gerencia | Téc. |
| QA-15 | API, `services/recordatorios.js` | A los 15 min se avisa al canal y **en el mismo mensaje se menciona a la gerencia**. No existe el segundo aviso a los 30 min | Código, función `mensaje` y comentario «atajo» | **M** | RQ-06, HU-04, SC-02 (aprobada) | Dos pasos: a los 15 min, solo el equipo; a los 30, la gerencia, una vez | Téc. |
| QA-16 | API, `services/slack.js` y página de documentación | Estados viejos: el código guarda Nuevo, En proceso, Cotizado, Cerrado y Archivado; la tarjeta dice «Estado: *Cerrado*» o «*Archivado*», aunque los botones ya dicen «Ganada» y «Perdida». La documentación pública también usa los nombres viejos | Código, `ESTADOS` y `EMOJI`; `documentacion-teamslash.html` | **M** | RQ-05, CON-01, HT-01 | Hacer la HT-01: mapa de nombres para mostrar (Nueva, En contacto, Cotizada, Ganada, Perdida) o migrar los valores | Téc. |
| QA-17 | API, `linkFicha` | «Ver ficha» arma `FICHA_BASE_URL/ficha/CLI-xxxx`. Esa ruta no existe en el sitio: `/ficha/CLI-0001` responde 404. No hay ninguna pantalla de ficha publicada | `curl` a `/ficha/CLI-0001` → 404 | **M** | RQ-02, RQ-09, RQ-13, HU-02, HU-05 | Mientras no haya ficha, quitar el enlace o apuntarlo al prototipo navegable; después, una página de ficha con acceso | Téc. |
| QA-18 | Landing, portada, meta descripción y chatbot | Promesas sin respaldo: «Presupuesto en 48 horas», «Precio cerrado: los imprevistos los asumimos nosotros», «garantía de 12 meses», «reporte cada viernes», «14 años», «327 proyectos», «96 % de clientes que repiten», «Potenciado por IA» y «agentes de IA analizan planos». No hay ninguna IA en el código y las cifras no están en la bóveda. Además, «precio cerrado» choca con la RQ-11 (el borrador va sin precios) | Texto de la portada y `js/chatbot.js` | **M** | RQ-11, RQ-12; regla de fuentes de la tesis | Quitar o marcar como «texto de demostración» hasta que Torvesa confirme cada cifra | Neg. y Ger. |
| QA-19 | Aviso de privacidad | Versión v0.1 «borrador» publicada con marcadores visibles («[Por completar con la gerencia: RUC…]», «[plazo de conservación…]», «[correo de contacto…]»). Faltan el responsable con RUC, el correo para ejercer derechos y el plazo. No nombra a Vercel, Google Calendar ni Telegram, Discord o Teams, que el código puede usar | `aviso-privacidad.html` | **M** | RQ-18, RQ-19, LOPDP | Completar con la gerencia antes de recibir datos reales; listar todos los encargados del tratamiento | Neg. y Ger. |
| QA-20 | API | No hay borrado ni anonimización de prospectos perdidos | No existe en el código | B (Should) | RQ-19 | Tarea programada que anonimice al vencer el plazo (cuando la gerencia lo fije, PEN-04) | Téc. |
| QA-21 | Repos | La rama `main` de la API es del 23-jul; todo lo de noviembre vive en ramas sin fusionar (`rq18-consentimiento`, `mejoras-revision-22nov`). No se sabe qué rama corre en Railway | `git log` de las ramas | **M** | RQ-22/23 (proyecto) | Fusionar en `main` por PR, y que Railway despliegue solo desde `main` | Téc. |
| QA-22 | Landing, formulario | El ejemplo del teléfono, «33 1234 5678», tiene un formato que no es de Ecuador | Ver el formulario | B | RQ-01 | «099 123 4567» | Téc. |
| QA-23 | Landing, accesibilidad | Los mensajes de error no están unidos a su campo (`aria-describedby`, `aria-invalid`) ni se anuncian (`aria-live`); un lector de pantalla no los lee al enviar. Faltan `autocomplete` (name, tel, email) | Inspección del DOM | B | Capacidad de interacción | Agregar esos atributos | Téc. |
| QA-24 | Landing, contraste | Las etiquetas «Teléfono / Correo / Oficina» de la columna de contacto tienen un contraste de 1,9:1 (gris claro sobre crema) y el texto blanco del botón naranja, de 3,9:1, ambos bajo el 4,5:1 de WCAG AA. El anillo de foco de los campos es muy tenue (sombra al 14 %) | Medido con estilos calculados | B | Capacidad de interacción | Oscurecer el gris de las etiquetas y el naranja del botón, y un foco más visible | Téc. |
| QA-25 | Chatbot, `js/chatbot.js` | El texto que escribe el usuario se pinta con `innerHTML`; solo se afecta a sí mismo (no se guarda ni se envía), pero es una mala práctica. El lanzador no tiene `aria-expanded` | Código, función `addMsg` | B | — | Usar `textContent` para los mensajes del usuario | Téc. |
| QA-26 | API, `eventos.js` | El seudónimo del actor es SHA-256 del usuario sin «sal»: con la lista de usuarios del canal se puede revertir. Si el registro de un evento falla, la acción sigue y solo queda en la consola | Código, `seudonimo` y `registrarSeguro` | B | RQ-15, RQ-17 | Agregar una sal secreta (variable de entorno) y alertar si falla un registro | Téc. |
| QA-27 | API, `db.js` | Sin `DATABASE_CA`, la conexión a PostgreSQL se cifra pero no verifica el certificado (marcado como «atajo» por el propio equipo) | Código, `sslConfig` | B | Seguridad | Cargar el certificado antes de usar datos reales | Téc. |
| QA-28 | Sitio y API | La API envía `X-Powered-By: Express`; el sitio no tiene cabeceras CSP, `X-Content-Type-Options` ni `Referrer-Policy` (sí HSTS). La página de documentación pública describe las rutas y las variables de la API | `curl -I` | B | Seguridad | `app.disable('x-powered-by')`, `helmet`, cabeceras en `vercel.json`; documentación técnica detrás de acceso o en el repo | Téc. |
| QA-29 | Sitio, metadatos | El inicio y la documentación tienen título, descripción e ícono. El aviso de privacidad no tiene ícono ni descripción; no hay `robots.txt` (404) ni etiquetas Open Graph | `curl` | B | — | Agregarlos | Téc. |

## 3. Estado de los 5 defectos conocidos

| Defecto conocido | Estado en la versión actual | Evidencia |
|---|---|---|
| La tarjeta de Slack muestra el teléfono | **Confirmado**, y además muestra el correo; pasa igual en Discord, Teams y Telegram | QA-02 |
| «Ver ficha» lleva a una página que no existe | **Confirmado**: `/ficha/CLI-…` responde 404 | QA-17 |
| Nombres viejos de estado («Cerrado», «Archivado») | **Confirmado** en el código, en la línea de estado de la tarjeta y en la documentación pública. Los botones ya dicen «Ganada» y «Perdida» | QA-16 |
| El chatbot promete «48 h» y «precio cerrado» | **Confirmado**, y también la portada y la meta descripción | QA-18 |
| Falta pedir los detalles mínimos (SC-05) | **Confirmado**: la descripción es opcional y no hay campo de empresa | QA-09 |

## 4. Qué está bien (cumple con la SRS)

- **RQ-18 (Must):** la casilla es obligatoria en el navegador y en el servidor (sin ella, 400 «consentimiento requerido»); se guardan la fecha y la versión del aviso; el enlace al aviso abre.
- **RQ-01 (en parte):** la solicitud se guarda con fecha, hora y código `CLI-xxxx`; el envío de prueba respondió en 0,73 s (meta ≤ 5 s); los campos vacíos se marcan uno por uno y el foco va al primero.
- **RQ-02 (tiempo):** la API responde al formulario **antes** de mandar los avisos, y cada aviso tiene un límite de 4 s; un canal caído no hace esperar al cliente.
- **Claves separadas:** con la clave pública, `GET /api/leads/reporte` devuelve 401; solo sirve para crear. Las comparaciones de claves son en tiempo constante.
- **CORS:** solo acepta el origen de Vercel; un origen ajeno no recibe el permiso.
- **Slack y Telegram:** sin firma o sin secreto, las rutas responden 401 (probado).
- **RQ-07:** «Perdida» abre un modal con el motivo obligatorio de una lista cerrada, y el servidor también lo exige.
- **RQ-15/16/17:** registro de solo agregar (un disparador de PostgreSQL bloquea UPDATE y DELETE), huella SHA-256 propia y del evento anterior, `/api/eventos/verificar` que señala «contenido alterado» o «cadena rota», y en los eventos solo hay códigos, seudónimos y huellas (la nota se guarda como huella).
- **RQ-06 (en parte):** recordatorio una sola vez, sin nombre ni teléfono, y con reintento si Slack falla.
- **RQ-08:** reporte semanal del lunes y ruta `/api/leads/reporte-semanal`.
- **RQ-24 (en parte):** la hora del primer contacto se guarda una sola vez y no se pisa.
- **Textos:** no aparecen «piloto» ni «implementado». El pie aclara que las fotos son de referencia, con su licencia.
- **Celular (390 px):** sin desplazamiento horizontal, menú de hamburguesa, formulario en una columna y botones de 48 px.
- **Carga:** HTML de 17 KB, fotos con carga diferida (70 a 230 KB cada una) y cero errores de consola.
- **Secretos en el código actual:** `env.example` solo tiene marcadores; en el historial de la API no se encontraron tokens de Slack, URLs de webhooks, llaves privadas ni cadenas de conexión con contraseña. La clave del formulario en `main.js` es la pública, que se ve en el navegador por diseño.

**No aplica o no se puede verificar en código:** RQ-21. No hay ninguna llamada a un LLM en la API (ni OpenAI, ni Anthropic, ni Gemini); el borrador con IA (RQ-10/11/12/21) no está construido. Hoy no sale ningún dato a un LLM, pero tampoco hay un filtro que probar.

## 5. Infraestructura actual y lista para migrar a un VPS

### Lo que corre hoy (según el código y las respuestas HTTP)

| Pieza | Servicio | Detalle |
|---|---|---|
| Landing estática (HTML, CSS y JS sin compilación) | **Vercel** (cabecera `Server: Vercel`, HSTS) | Carpeta `landing torvesa/` del repo `teamslash-landing`, rama `main` |
| API Node.js 18+ con Express 4 | **Railway** (cabecera `railway-hikari`, dominio `*.up.railway.app`) | `npm start` → `node src/index.js`; una sola instancia con un `setInterval` de 60 s para el recordatorio y el reporte |
| Base de datos | **PostgreSQL en Railway** (plugin; inyecta `DATABASE_URL`) | Tablas `leads` y `eventos`, más una función y un disparador PL/pgSQL; el esquema se crea solo al arrancar |
| Avisos | **Slack** (webhook entrante, bot token y firma); opcionales: Discord, Telegram (bot y webhook) y Microsoft Teams (Workflows) | Cada canal se activa con su variable |
| Calendario | **Google Calendar** con una cuenta de servicio (`googleapis`) | Opcional |
| Fuentes | Google Fonts | Desde el navegador |
| Dependencias | `express`, `pg`, `dotenv`, `googleapis`; para pruebas, `pg-mem` | Sin `Dockerfile`, sin `Procfile`, sin `vercel.json` |

### Variables de entorno que hay que llevar (los nombres, no los valores)

`PORT`, `DATABASE_URL`, `DATABASE_SSL`, `DATABASE_CA`, `TEAMSLASH_API_KEY`, `TEAMSLASH_API_KEY_PUBLICA`, `CORS_ORIGIN`, `FICHA_BASE_URL`, `PUBLIC_URL`, `AVISO_PRIVACIDAD_VERSION`, `SLACK_WEBHOOK_URL`, `SLACK_BOT_TOKEN`, `SLACK_SIGNING_SECRET`, `SLACK_GERENCIA_IDS`, `RECORDATORIO_MINUTOS`, `GOOGLE_SERVICE_ACCOUNT`, `CALENDAR_ID`, `DISCORD_WEBHOOK_URL`, `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, `TELEGRAM_WEBHOOK_SECRET`, `TELEGRAM_ALLOWED_CHATS`, `TEAMS_WEBHOOK_URL`, más las que use `services/reporte.js` para el reporte del lunes.

### Lista para migrar a un VPS

1. **Servidor:** Ubuntu LTS con 1 vCPU y 1-2 GB de RAM alcanza; usuario sin root, firewall abierto solo en 22, 80 y 443, acceso SSH por llave y actualizaciones automáticas.
2. **Node.js 18 o 20 LTS** y un gestor de procesos (**systemd** o **pm2**) que reinicie la API si se cae. **Una sola instancia**: el recordatorio y la cadena de eventos dependen de eso (está marcado como «atajo» en el código).
3. **PostgreSQL 15 o 16** en el mismo VPS (escuchando solo en localhost) o gestionado aparte. Migrar con `pg_dump` desde Railway y `pg_restore`; comprobar que el disparador `eventos_no_modificar` quedó y correr `/api/eventos/verificar` antes y después (la cadena de huellas tiene que seguir íntegra).
4. **Respaldos** diarios de la base (`pg_dump` con cron, guardado fuera del VPS y cifrado), porque contiene datos personales (LOPDP).
5. **Variables de entorno** en un archivo `.env` con permisos 600, fuera del repositorio; regenerar las claves al migrar (sobre todo si QA-01 se confirma).
6. **Dominio y HTTPS:** un subdominio para la API (por ejemplo `api.<dominio>`), con **Nginx o Caddy** como proxy inverso y un certificado de Let's Encrypt con renovación automática.
7. **Volver a apuntar los servicios externos a la nueva URL:** la Request URL de interactividad de la app de Slack, el webhook de Telegram (`npm run telegram:setup` con `PUBLIC_URL`), `API_ENDPOINT` en `js/main.js` de la landing, `CORS_ORIGIN` y `FICHA_BASE_URL`.
8. **Landing:** puede seguir en Vercel, o servirse como archivos estáticos desde el mismo Nginx o Caddy (no necesita compilación).
9. **Registros:** hoy los fallos solo van a `console.error`. En el VPS, rotar los logs con `journald` o `logrotate`, y conviene llevar los fallos de aviso a la base (QA-05).
10. **Seguridad mínima:** `fail2ban`, límite de tasa en Nginx o en Express (QA-04) y `app.disable('x-powered-by')`.
11. **Aviso de privacidad:** cambiar «Railway» por el proveedor del VPS como encargado del tratamiento (QA-19).

## 6. Lo que no se pudo revisar

- **Qué rama de la API está desplegada en Railway:** no hay acceso al panel; no se puede saber desde fuera.
- **Si la clave del historial (QA-01) sigue válida:** no se probó a propósito, para no usar una credencial filtrada.
- **El aviso real en Slack del envío de prueba:** no hay acceso al canal desde aquí; se dedujo del código. Tampoco se vio el código `CLI-xxxx` que se asignó.
- **Textos muy largos y `<!channel>` en vivo (QA-06):** habrían requerido un segundo envío, y el límite era uno.
- **Recordatorio de 15 min, reporte del lunes, botones y modales de Slack, Telegram y Calendar:** solo se revisó el código; no se ejecutaron.
- **Las pruebas automáticas del repositorio (`npm test`):** no se ejecutó nada del repositorio, por la regla de solo leer.
- **El prototipo navegable de Figma o HTML (pantallas V-01 a V-09):** no está en estos repositorios.
- **Accesibilidad completa:** solo una revisión básica (etiquetas, contraste de muestra y foco). No se usó un lector de pantalla ni una herramienta como axe o Lighthouse. Las pruebas a 390 px se hicieron dentro de un marco del mismo sitio, porque no se pudo achicar la ventana del navegador.
