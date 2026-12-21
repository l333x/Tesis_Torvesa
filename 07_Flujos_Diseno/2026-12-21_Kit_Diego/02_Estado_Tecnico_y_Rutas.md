---
titulo: "Estado técnico y rutas del prototipo (lo que existe en GitHub al 21-dic)"
version: v0.1
fecha: 2026-12-21
para: "Diego y su IA · Victor"
autor_borrador: "Claude, a pedido de Victor"
fuente: "GitHub psiceslivie leído el 21-dic, solo lectura"
tags: [diego, estado-tecnico, rutas, github, railway, vercel, kit]
---

# Estado técnico y rutas · 21-dic-2026

**Cómo se hizo:** se leyeron con la cuenta `l333x` (Victor) los repos de `psiceslivie` (ramas, PR, commits, despliegues y código), sin ejecutar nada ni cambiar nada en GitHub. Se probaron con un GET las URL públicas. Lo que no se pudo comprobar va marcado **[NO VERIFICADO]**. Ningún valor de clave aparece en este documento.

## 1. En cinco líneas

1. Diego tiene 3 repos: `teamslash-api` y `teamslash-landing` (privados, legibles) y `Til-n` (público, de 2025, ajeno a la tesis). **`teamslash-poc` (bóveda, agentes y oficina) da 404 para Victor: no se puede ver.**
2. **El último push en GitHub es del 7-dic** (PR #5 de la API, 12:33). Desde el 10-dic no hay ningún commit, rama ni PR nuevo en lo que se puede ver.
3. **La API en Railway no existe:** `https://teamslash-api-production-772d.up.railway.app/health` responde 404 «Application not found» el 21-dic; GitHub marca el despliegue como `inactive` desde el 9-dic 21:06 UTC. La landing pública sigue apuntando a esa API, así que **el formulario publicado no puede guardar solicitudes**.
4. La API está ordenada: Express + PostgreSQL, 11 rutas, 13 suites de prueba con `pg-mem` (`npm test`), 15 atajos marcados y 31 variables de entorno documentadas en `env.example` (sin valores reales).
5. Riesgo de secretos: el historial de `teamslash-landing` guarda **dos claves anteriores de la API** (jul y 8-nov; la del 8-nov era la única clave, con permiso total). No se puede saber si se rotaron **[NO VERIFICADO]**. La clave pública actual está en el navegador a propósito (solo crea).

## 2. Mapa: qué corre dónde

| Dónde | Qué corre | URL o ruta | Estado al 21-dic |
|---|---|---|---|
| **Vercel** (cuenta/equipo `tin-lines`) | `teamslash-landing`: página de Torvesa, formulario, aviso de privacidad, «Cómo funciona TEAMSLASH» y chatbot estático | `https://teamslash-torvesa.vercel.app` (la del reporte del 7-dic) · `https://teamslash-landing.vercel.app` · último despliegue `https://teamslash-landing-2rku6nfpr-tin-lines.vercel.app` (302, protegido) | Responde 200. Último despliegue de producción: 7-dic 01:30 UTC (commit `2b183e2`) |
| **Railway** (proyecto «amusing-peace», entorno production) | `teamslash-api` (Node/Express) + PostgreSQL (plugin de Railway) | `https://teamslash-api-production-772d.up.railway.app` (URL que usa la landing). La anterior, `https://teamslash-api-production.up.railway.app`, también da 404 | **Caída.** 404 «Application not found». Despliegue `inactive` desde el 9-dic 21:06 UTC. Si la base de datos sigue existiendo o se perdió: **[NO VERIFICADO]** |
| **PC de Diego** | Bóveda de Obsidian del sistema (fichas CLI, SOL, COT, `_Contactos`, plantillas, tableros), sincronización cada 60 s desde la API, bot de Slack «TEAMSLASH Bóveda» (Tomás), oficina de agentes (`panel/`, en `127.0.0.1`), agentes con `claude -p` (Haiku 5.5 y Sonnet 5.5) con la suscripción de Diego | Repo `psiceslivie/teamslash-poc`, carpeta `panel/`, rama local `panel-fase1` | **[NO VERIFICADO]**: todo sale de los reportes del 7 y del 10-dic. Con Railway caído, la sincronización no recibe nada nuevo |
| **Slack** (espacio de trabajo de Diego) | App de la API (tarjetas, botón Tomar, `/teamslash`) y bot de la Bóveda | Endpoints `/api/slack/interactions` y `/api/slack/comandos` | La parte de la API no funciona mientras Railway esté caído. El bot de la Bóveda depende de la PC **[NO VERIFICADO]** |
| **Google Calendar** (opcional) | Evento por solicitud, solo con código, tipo de obra y responsable | Variables `GOOGLE_SERVICE_ACCOUNT`, `CALENDAR_ID` | Si está configurado: **[NO VERIFICADO]** |
| **Telegram, Discord, Teams** (opcionales) | Avisos extra | Ver §3.1 variables | Telegram cerrado por defecto (sin secreto → 401) |

## 3. Por repo

### 3.1 `psiceslivie/teamslash-api` (privado, rama por defecto `main`)

**Ramas** (todas ya contenidas en `main`, 0 commits por delante): `fase2-api`, `fase3-roles`, `fase4-cuentas`, `fase4-nombres`, `mejoras-revision-22nov`, `rq18-consentimiento`. Se pueden borrar cuando Diego quiera; no hay trabajo sin integrar en GitHub.

**PR:**

| # | Título | Rama | Abierto | Fusionado |
|---|---|---|---|---|
| 1 | Revisión 22-nov: avisos sin bloquear el formulario (DT-01), código muerto, atajos marcados y guía para la IA | `mejoras-revision-22nov` | 22-nov | **Sigue ABIERTO**, pero sus commits ya están en `main` (entraron con la fase 2). Hay que cerrarlo |
| 2 | Fase 2: API ordenada y segura (estados, validación, límites, Telegram cerrado, RQ-32) | `fase2-api` | 7-dic 01:20 UTC | 7-dic 01:34 |
| 3 | Fase 3: Slack con roles (la gerencia asigna) | `fase3-roles` | 7-dic 01:54 | 7-dic 02:10 |
| 4 | Fase 4: GET /api/cuentas para el bot de la bóveda | `fase4-cuentas` | 7-dic 02:27 | 7-dic 02:41 |
| 5 | Fase 4: el responsable siempre sale con su nombre | `fase4-nombres` | 7-dic 17:21 | 7-dic 17:33 |

**Commits recientes** (hora de Ecuador):

| Fecha | Commit | Qué |
|---|---|---|
| 7-dic 12:33 | `bdd86cd` | Merge PR #5 (último commit del repo) |
| 7-dic 12:21 | `df90e63` | El nombre de la cuenta pasa a sus solicitudes |
| 6-dic 21:27 | `dfe7448` | Fase 4: `GET /api/cuentas` (solo lectura) para el bot de la bóveda |
| 6-dic 20:52–20:53 | `e209d3a`, `cb93019` | Fase 3: Slack con roles (RQ-04, 06, 20, 24, 25, 28–30) y su documentación |
| 6-dic 19:57–20:17 | `749f2c4` … `a8d1724` | Fase 2: estados RQ-05 con migración, lista blanca (A3), límite de peticiones y errores genéricos (A2/B3), Telegram cerrado (A6), reintento del aviso (RQ-32), Calendar sin datos personales (QA-03) |
| 1-dic | `3cd174a`, `191c3e4` | Tarjeta sin teléfono ni correo; el contacto va en privado a quien toma (RQ-02, RQ-04) |
| 22-nov | `d990b63` … `d436fc8` | Autor «Victor» (revisión con IA): DT-01, DT-03, atajos marcados, `AGENTS.md`, `CLAUDE.md`, `docs/TAREAS_DIEGO.md` |
| 8 y 15-nov | `fb4a3c1` … `8c6a406` | RQ-18 consentimiento, RQ-24, RQ-15/16 huellas SHA-256, RQ-05 a 08, claves separadas |
| jul-2026 | varios | «Add files via upload» (versión inicial subida a mano) |

**Árbol relevante:**

```
AGENTS.md                         instrucciones para la IA que trabaje en el repo (estructura, pruebas, reglas, §8 de IA_DIEGO)
CLAUDE.md                         una línea: «Lee AGENTS.md»
docs/TAREAS_DIEGO.md              pendientes priorizados del 22-nov (A1–A6, B1–B4, listas §8.1 y §8.4, Strix)
teamslash-api/
  package.json                    v2.0.0, Node >= 18
  env.example                     nombres de variables con valores de ejemplo
  README.md                       endpoints, Railway, Slack, Telegram, Calendar, pruebas
  scripts/telegram-setup.js       registra el webhook de Telegram
  src/index.js                    arranque, CORS, rutas, tareas cada 60 s (recordatorios, reporte, reintentos)
  src/db.js                       PostgreSQL (pg) y consultas
  src/estados.js                  Nueva, En contacto, Cotizada, Ganada, Perdida (+ nombres viejos)
  src/eventos.js                  registro con huellas SHA-256 encadenadas (RQ-15 a 17)
  src/cuentas.js                  roles «gerencia» y «asesor» (fase 3)
  src/motivos.js · src/tiposObra.js · src/validacion.js
  src/middleware/auth.js          clave pública/privada, firma de Slack, secreto de Telegram
  src/middleware/limitePeticiones.js
  src/routes/  leads.js · eventos.js · cuentas.js · slack.js · slackComandos.js · telegram.js
  src/services/ asignacion · avisos · calendar · limite · notify · recordatorios · reporte · slack · telegram
  test/        13 suites *.smoke.js (ver abajo)
```

**Stack:** Node.js ≥ 18, Express 4, `pg` 8 (PostgreSQL), `googleapis` 140, `dotenv`; pruebas con `pg-mem`. No hay `railway.json`, `Procfile` ni `Dockerfile`: Railway arranca con `npm start` (`node src/index.js`) por detección automática **[NO VERIFICADO en la consola de Railway]**.

**Endpoints** (leídos en `src/index.js` y `src/routes/`):

| Método y ruta | Protección | Qué hace |
|---|---|---|
| `GET /health` | pública | monitoreo |
| `POST /api/leads` | clave pública o privada (`x-api-key`) + límite 5/min por IP | crea la solicitud (`nombre, empresa, telefono, email, servicio, descripcion, consentimiento`), responde `{success, codigo}` |
| `GET /api/leads` | clave privada | lista (filtro `?estado=`) |
| `GET /api/leads/:codigo` | clave privada | ficha CLI-xxxx |
| `PATCH /api/leads/:codigo` | clave privada | `{estado, responsable, motivo_perdida}` |
| `GET /api/leads/reporte` | clave privada | conteo por estado |
| `GET /api/leads/reporte-semanal` | clave privada | RQ-08 (`?desde=&hasta=`) |
| `GET /api/leads/avisos-pendientes` | clave privada | avisos a Slack sin salir (RQ-32) |
| `GET /api/eventos` · `GET /api/eventos/verificar` | clave privada | registro con huellas y su verificación |
| `GET /api/cuentas` | clave privada | cuentas y roles (solo lectura, para el bot de la Bóveda) |
| `POST /api/slack/interactions` | firma de Slack | botones de la tarjeta |
| `POST /api/slack/comandos` | firma de Slack | `/teamslash`: `ayuda`, `alta`, `baja`, `cuentas`, `asignar`, `por-reasignar`, `mias` |
| `POST /api/telegram/webhook` | secreto de Telegram | comandos y botones (cerrado si falta el secreto) |

**Variables de entorno que espera** (solo nombres): `PORT`, `TEAMSLASH_API_KEY`, `TEAMSLASH_API_KEY_PUBLICA`, `DATABASE_URL`, `DATABASE_SSL`, `DATABASE_CA`, `CORS_ORIGIN`, `SLACK_WEBHOOK_URL`, `SLACK_BOT_TOKEN`, `SLACK_SIGNING_SECRET`, `SLACK_GERENCIA_IDS`, `SLACK_GERENCIA_CANAL`, `GOOGLE_SERVICE_ACCOUNT`, `CALENDAR_ID`, `FICHA_BASE_URL`, `FICHA_PUBLICADA`, `DISCORD_WEBHOOK_URL`, `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, `TELEGRAM_WEBHOOK_SECRET`, `TELEGRAM_ALLOWED_CHATS`, `PUBLIC_URL`, `TEAMS_WEBHOOK_URL`, `AVISO_PRIVACIDAD_VERSION`, `TIPOS_OBRA`, `MOTIVOS_PERDIDA`, `RECORDATORIO_MINUTOS`, `AVISO_GERENCIA_MINUTOS`, `REPORTE_DIA`, `REPORTE_HORA`, `AVISO_REINTENTO_MS`, y en `env.example` también `LIMITE_FORMULARIO_POR_MIN`, `LIMITE_API_POR_MIN`, `LIMITE_WEBHOOKS_POR_MIN`.

**Pruebas y cómo correrlas:**

```bash
cd teamslash-api
npm ci
npm test     # 13 suites, PostgreSQL en memoria (pg-mem), sin Slack ni internet; «aviso» tarda ~15 s a propósito
```

Suites: `smoke`, `claves`, `telegram`, `eventos`, `funciones`, `aviso`, `tarjeta`, `estados`, `validacion`, `seguridad`, `reintentos`, `roles`, `cuentas` (todas en `teamslash-api/test/`). El reporte del 7-dic dice 63 comprobaciones y todas en verde; **no se corrieron para este documento** (regla de solo lectura) **[NO VERIFICADO]**. No hay CI en GitHub (no existe `.github/workflows/`).

**Atajos marcados (`// atajo:`), 15 en `src/`:**

| Archivo:línea | Límite |
|---|---|
| `src/db.js:17` | sin `DATABASE_CA` la conexión cifra pero no verifica el certificado |
| `src/db.js:313` | lista todas las solicitudes sin paginar |
| `src/estados.js:42` | en Telegram «Tomar» deja «En contacto» sin canal |
| `src/eventos.js:65` | cola en memoria de un solo proceso |
| `src/index.js:110` | `setInterval` de 60 s: con 2+ instancias el recordatorio sale doble |
| `src/middleware/auth.js:35` | si falta la clave pública, el formulario puede crear con la privada |
| `src/middleware/limitePeticiones.js:5` | contadores en memoria, se reinician con cada deploy |
| `src/motivos.js:4` | motivos de pérdida provisionales (PEN-07) |
| `src/routes/telegram.js:154` | trae todas y muestra 15 |
| `src/services/avisos.js:12` | respuesta lenta de Slack puede duplicar la tarjeta |
| `src/services/limite.js:6` | 4 s fijos por canal |
| `src/services/recordatorios.js:13` | avisa las 24 h, sin horario laboral |
| `src/services/reporte.js:78` | zona horaria UTC-5 fija |
| `src/services/slack.js:61` | no hay página de ficha (QA-17) |
| `src/tiposObra.js:5` | tipos de obra provisionales (PEN-12) |

**Despliegue:** Railway por integración con GitHub (cada merge a `main` dispara un deploy; el último, 7-dic 17:33 UTC, terminó en `success` y pasó a `inactive` el 9-dic 21:06 UTC).

### 3.2 `psiceslivie/teamslash-landing` (privado, rama `main`)

**Ramas:** `fase2-mensajes`, `rq18-consentimiento` (ambas ya en `main`).

**PR:** #1 «Formulario: errores nuevos del servidor junto a su campo» (`fase2-mensajes`), abierto y fusionado el 7-dic 01:20–01:27 UTC. No hay otros.

**Commits recientes:**

| Fecha | Commit | Qué |
|---|---|---|
| 6-dic 20:30 | `2b183e2` | «Publicar en Vercel» (último commit) |
| 6-dic 19:40–20:00 | `50f6e93`, `cdb55d0`, `0d1c50f`, `cec48b2` | Página sin datos de contacto sin fuente, formulario según RQ-31, «Cómo funciona TEAMSLASH», alineada con la tesis, errores junto al campo |
| 1-dic | `934e41c`, `255ca0e` | Sin promesas sin respaldo; vuelven cifras y chatbot con datos reales (QA-18, QA-10) |
| 15-nov | `7aade8f` | Formulario con la clave pública nueva |
| 8-nov | `2af25b9`, `7a948a6`, `7ec0299`, `6351c0f` | Consentimiento RQ-18 y aviso v0.1, nueva URL de Railway y clave regenerada, fotos de Wikimedia |

**Árbol** (todo dentro de una carpeta con espacio en el nombre):

```
landing torvesa/
  index.html                      página principal
  aviso-privacidad.html           aviso de privacidad (v0.2 según el reporte)
  documentacion-teamslash.html    «Cómo funciona TEAMSLASH» para personas
  css/styles.css · css/chatbot.css
  js/main.js                      menú, validación y envío del formulario (API_URL y API_KEY en las líneas 17–18)
  js/chatbot.js                   chatbot de respuestas fijas
  img/obra-*.jpg                  5 fotos (Wikimedia Commons)
  README.md                       desactualizado (habla de picsum y de «simulación de envío»)
```

**Stack:** HTML, CSS y JavaScript sin framework ni dependencias; no hay `package.json` ni `vercel.json` (Vercel la sirve como sitio estático). **Endpoints que usa:** solo `POST https://teamslash-api-production-772d.up.railway.app/api/leads` con la cabecera `x-api-key` (clave pública). **Pruebas:** no tiene.

### 3.3 `psiceslivie/Til-n` (público)

Último push 27-may-2025. No tiene relación con la tesis. No se revisó más.

## 4. Lo que no se pudo ver

| Qué | Por qué | Qué hacer |
|---|---|---|
| `psiceslivie/teamslash-poc` (bóveda del sistema, sincronización, bot de la Bóveda, agentes, `panel/`, `prueba_panel.py`, `prueba_cp05.py`, `modelos.py`, `arrancar_demo.cmd`, PR #1 y #2 que cita el reporte del 7-dic) | Repo privado sin acceso para `l333x` (404) | **Diego:** GitHub → `teamslash-poc` → Settings → Collaborators → Add people → `l333x` con permiso **Read**. Hoy. |
| Rama `panel-fase1` (la oficina de agentes) | Según el reporte del 10-dic es **local, sin subir** | **Diego:** subirla y abrir un PR a `main` sin claves (revisar `.gitignore`, sin `.env` ni sesiones). Es el único respaldo del aporte de la tesis |
| La lista de las **12 tareas cerradas** que la IA puede elegir | Vive en el código de `panel/` | Pegarla en `Flujos_Oficina_Agentes_v0.2.md` §7 |
| Estado de la base de datos de Railway, plan contratado y variables cargadas | Solo se ve en la consola de Railway | Diego: captura de la consola (sin valores) en su próximo reporte |
| Si las pruebas de la API siguen en verde | No se ejecutó nada (solo lectura) | Diego: `npm test` y pegar el resumen en el reporte |

## 5. Actividad desde el 10-dic

**En GitHub (lo que se puede ver): ninguna.** Último push de `teamslash-api`: 7-dic 17:33 UTC; de `teamslash-landing`: 7-dic 01:30 UTC. Ningún commit, rama, PR ni despliegue después del 9-dic.

Lo único fechado después del 7-dic:

| Fecha | Qué | Fuente |
|---|---|---|
| 9-dic 21:06 UTC | El despliegue de Railway pasa a `inactive` (fin de la prueba gratuita prevista «≈ 9-dic» en el reporte del 7-dic) | API de despliegues de GitHub |
| 10-dic | Oficina de agentes fases 1 a 4, CP-05 ensayos 1 a 3, 7 capturas | Reporte del 10-dic y archivos en la bóveda de la tesis (`2026-12-10_Panel_Agentes_capturas/`, `2026-12-10_CP-05_ensayo3_respuestas.csv`). El código **no está en GitHub** |
| 11 al 21-dic | Nada visible | — |

## 6. Discrepancias entre los reportes y el código

| # | Lo que dice el reporte | Lo que muestra GitHub |
|---|---|---|
| 1 | 7-dic: «la fase 4 y 5 están en `teamslash-poc` PR #1 y #2» | No se puede ver; el repo da 404 para Victor **[NO VERIFICADO]** |
| 2 | 10-dic: la oficina «ya existe y funciona» | No hay ni una línea de `panel/` en GitHub. Si la PC de Diego falla, el aporte de la tesis se pierde |
| 3 | 7-dic: «13 grupos de pruebas» | `package.json` y `AGENTS.md` dicen 13; **el `README.md` de la API sigue diciendo 12** (falta `cuentas`) |
| 4 | 7-dic: la página está en `teamslash-torvesa.vercel.app` | Es cierto (200), pero hay además `teamslash-landing.vercel.app` (200). Hay que decidir cuál es la oficial |
| 5 | 7-dic: decisión 1, «pagar Railway antes del 9-dic» | No se tomó: Railway está caído desde el 9-dic y la landing pública **sigue enviando el formulario a una API que no existe** |
| 6 | 22-nov (TAREAS_DIEGO §F): «antes de hacer merge de `mejoras-revision-22nov`» | Su contenido ya está en `main`, pero el **PR #1 sigue abierto** |
| 7 | 7-dic: «QA-01, la clave vieja en el historial, queda abierto» | Confirmado: hay 2 claves anteriores en el historial de la landing (ver §7). Sin evidencia de rotación |
| 8 | Reportes: modelos Haiku 5.5 y Sonnet 5.5 con `claude -p` | El repo de la API no llama a ningún modelo; todo eso está en `teamslash-poc` **[NO VERIFICADO]** |
| 9 | Landing `README.md` | Describe la versión de julio (picsum, «simulación de envío»); no la actual |

## 7. Riesgos

| Riesgo | Detalle | Nivel | Qué hacer |
|---|---|---|---|
| **Railway caído** | API y PostgreSQL fuera desde el 9-dic. Sin entrada (flujo C), sin avisos, sin M1/M3, sin CP-01 a CP-03 reales. Si la base se borró con el fin de la prueba, se perdió el registro con huellas **[NO VERIFICADO]** | Alto | Decidir hoy: plan Hobby (USD 5/mes según el reporte del 10-dic) o servidor alternativo. Antes de mover nada, respaldo de la base si aún existe |
| **Landing pública con formulario roto** | Cualquiera que llene el formulario en `teamslash-torvesa.vercel.app` recibe error | Medio | Mientras no haya API: aviso visible «formulario en mantenimiento» o quitar el envío. No usar la landing en pruebas con usuarios hasta reactivar la API |
| **Claves en el historial de `teamslash-landing`** | `landing torvesa/js/main.js` en los commits `fbe9fbd` (jul, URL vieja de Railway) y `7a948a6` (8-nov, clave «regenerada», que entonces era la única y con permiso total). La actual (`7aade8f` en adelante) es la pública y es intencional | Medio (bajo si se rotaron) | Diego confirma que la clave privada vigente **no** es la del 8-nov; si lo es, se rota al reactivar Railway |
| `env.example` en el historial de la API | Los commits de julio (`b74b8a2`, `8b9ea3d`, `62a5318`) tienen `SLACK_*` y `GOOGLE_SERVICE_ACCOUNT` con **valores de ejemplo** (forma de marcador, no de clave real). No se halló ningún token de Slack, clave privada de Google, URL de base con contraseña ni token de Telegram reales en el historial de los dos repos | Bajo | Ninguna |
| Oficina sin respaldo | `panel-fase1` solo en la PC de Diego | **Alto** | Subirla hoy (§4) |
| Dependencia de la suscripción de Diego | `claude -p` con su cuenta; nadie más puede correr la demo ni las pruebas con usuarios sin su PC | Medio | Para las pruebas con usuarios, sesiones guiadas en la PC de Diego o clave de API con límite (decisión 6 del 10-dic) |
| Atajos de escala | Recordatorio doble, contadores en memoria, sin paginar | Bajo (una sola instancia) | Van como limitaciones del Cap. V |
| Certificado de la base sin verificar | `src/db.js:17` | Bajo con datos ficticios; medio con datos reales de Torvesa | Cargar `DATABASE_CA` antes de cualquier dato real |
| Sin CI | Las pruebas solo corren si alguien las corre a mano | Bajo | `npm test` obligatorio antes de cada PR (regla del kit) |

## 8. Rutas de la bóveda de la tesis que la IA de Diego debe conocer

Raíz: `F:\Obsidian\Tesis_Torvesa\` en la PC de Victor (repo privado de la tesis). Diego las recibe por el kit.

| Ruta | Qué es |
|---|---|
| `06_Capitulos/2026-12-18_Tesis_Borrador5_v0.4.pdf` (y `.docx`) | **Documento vigente de la tesis**: Cap. IV (agentes, oficina, bóveda, candados) y Cap. V (casos de prueba) son lo que se defiende |
| `07_Flujos_Diseno/2026-12-21_Flujos_Oficina_Agentes_v0.2.md` | Flujos, roles, análisis crítico; §7 espera la lista de las 12 tareas |
| `07_Flujos_Diseno/2026-12-18_Flujos_Oficina_Agentes_v0.1.md` | Versión anterior de los flujos (A a E); no se toca |
| `07_Flujos_Diseno/2026-12-10_Oficina_Agentes_v0.2.md` | Diseño de la oficina de Victor (candados, §6 piezas, §10 metas CP-05) |
| `07_Flujos_Diseno/2026-11-14_Casos_Prueba_v0.1.md` | Casos de prueba CP-01 a CP-0x |
| `07_Flujos_Diseno/2026-12-10_CP-05_ensayo3_respuestas.csv` | Respuestas del ensayo 3 de la CP-05 |
| `07_Flujos_Diseno/2026-12-10_Panel_Agentes_capturas/` | 7 capturas de la oficina (01_entrada … 07_hugo) |
| `07_Flujos_Diseno/2026-12-01_SRS_TEAMSLASH_v0.2.pdf` (y `Hojas_SRS_TEAMSLASH_v0.2.xlsx`) | Requisitos RQ-01 a RQ-32 |
| `00_Inbox/2026-12-07_reporte_Diego_prototipo.md` | Reporte del prototipo, fases 1 a 5 |
| `00_Inbox/2026-12-10_reporte_Diego_panel_agentes.md` | Reporte de la oficina y del ensayo CP-05 |
| `00_Inbox/2026-12-18_Mensaje_a_Diego_BORRADOR.md` | Último mensaje de Victor a Diego |
| `IA_DIEGO.md` (v0.3) | Reglas para la IA de Diego; §3 y §8 (seguridad, revisión, atajos) siguen valiendo |
| `MANUAL_TESIS.md` | Estructura UPS, APA 7 y marcadores `[FALTA-DATO]`, `[DECIDIR-TUTORA]` |
| `Glosario.md` | Términos de la tesis (usar «validación del diseño en operación experimental controlada», nunca «piloto») |
| `11_Planificacion/2026-12-18_Replan_Cierre_4ene_v0.2.md` | Plan día por día hasta la entrega del 4-ene |
| `07_Flujos_Diseno/2026-12-21_Kit_Diego/00_LEEME_PRIMERO.md` | Reglas obligatorias del kit y orden de lectura |
| `07_Flujos_Diseno/2026-12-21_Kit_Diego/01_Norte_y_Aporte.md` | Qué se demuestra: la oficina de agentes, no TEAMSLASH |
| `07_Flujos_Diseno/2026-12-21_Kit_Diego/02_Estado_Tecnico_y_Rutas.md` | Este documento |
| `07_Flujos_Diseno/2026-12-21_Kit_Diego/03_Guia_Visual_Oficina_v0.1.md` · `04_Plantilla_Reporte.md` · `05_Metodo_Estudio.md` · `06_Protocolo_Pruebas_Usuarios_v0.1.md` · `07_CP-05_v2.md` | Resto del kit (en preparación el 21-dic; confirmar que existan antes de citarlos) |
| `07_Flujos_Diseno/2026-12-21_Guia_Defensa_Tecnica_Diego_v0.1.md` | Guía de estudio para la defensa técnica |
| `00_Inbox/AAAA-MM-DD_reporte_Diego.md` | Dónde va cada reporte diario de Diego (regla R12 del kit) |

Rutas en GitHub que la IA de Diego debe tener abiertas: `teamslash-api/AGENTS.md`, `teamslash-api/docs/TAREAS_DIEGO.md`, `teamslash-api/teamslash-api/README.md`, `teamslash-landing/landing torvesa/js/main.js` y, cuando se suba, `teamslash-poc/panel/`.

---
*No se revisó:* el contenido de `teamslash-poc`, la consola de Railway y Vercel, el espacio de Slack y si las pruebas pasan hoy. El análisis de secretos fue por patrones conocidos (Slack, Google, Telegram, Discord, Teams, PostgreSQL, claves hexadecimales); un secreto con otro formato podría escaparse.
