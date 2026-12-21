---
titulo: "Paquete para Diego (21-dic): qué pedirle hoy, matriz de alineación y casos de prueba de la semana"
version: v0.1
fecha: 2026-12-21
para: "Victor (decide y envía) · Diego"
autor_borrador: "Claude, a pedido de Victor"
estado: BORRADOR
base: "borrador 5 v0.4 · 00_Inbox/2026-12-07_reporte_Diego_prototipo.md · 00_Inbox/2026-12-10_reporte_Diego_panel_agentes.md · 07_Flujos_Diseno/2026-11-14_Casos_Prueba_v0.1.md · 07_Flujos_Diseno/2026-12-18_Flujos_Oficina_Agentes_v0.1.md · replan v0.2"
tags: [diego, alineacion, casos-de-prueba, CP-01, CP-02, CP-03, CP-05, oficina]
---

# Paquete para Diego · 21-dic

**En cinco líneas**
1. Lo que Diego construyó **sí sigue** lo documentado: 27 de los 32 requisitos funcionan en la prueba de concepto y los 8 agentes cumplen los tres candados. El desajuste no está en lo que hizo, sino en **lo que no se ve ni se puede comprobar**: el código de la oficina no está subido, Railway está caído desde el 10-dic y no hay reporte desde ese día.
2. Hay **dos caras del sistema** que la tesis todavía no junta: Slack (bots de TEAMSLASH y de la Bóveda, del 7-dic) y la oficina web (del 10-dic). El tribunal va a preguntar cuál de las dos usa el asesor. Hay que decidirlo esta semana.
3. **Lo más grave:** sin Railway no hay registro en línea. Sin registro no hay CP-03 sobre datos de la validación, ni M1 ni M3, y puede que la base ya no exista. Lo primero que hay que preguntarle hoy es si la base está respaldada.
4. Hoy se le pide **un video de 10 a 15 minutos y una hoja de una página** (sección 1). Con eso medimos qué tan alineados estamos sin hacerle leer las 67 páginas.
5. Casos de prueba: **CP-01 y CP-02 el martes 22 o el miércoles 23** (2 h por llamada), **CP-03** con una copia del registro y **CP-05** oficial, que Diego corre solo (sección 3).

---

## 1. Lo que le pides HOY (lunes 21)

### 1.1 Un video (pantalla + voz, 10 a 15 min, sin editar)

Que grabe la pantalla con OBS, el Xbox Game Bar (Win + G) o Loom y que explique en voz alta, en este orden:

| # | Qué muestra | Qué tiene que decir | Para qué lo necesitamos |
|---|---|---|---|
| 1 | Repos en GitHub (`teamslash-api`, `teamslash-landing`, `teamslash-poc`) y la rama `panel-fase1` | Qué hay en cada uno y qué falta subir | Saber si el código existe fuera de su PC |
| 2 | Railway (panel del proyecto) | Si está activo, si la base sigue y si hay respaldo | Saber si se puede medir M1, M3 y CP-03 |
| 3 | El formulario `teamslash-torvesa.vercel.app` enviando una SOL ficticia | Si llega o no a la API | Flujo C (entrada) |
| 4 | Slack: tarjeta, «Tomar», recordatorio de 15 min y bot de la Bóveda | Qué sigue funcionando en Slack | Saber si Slack sigue siendo la cara móvil |
| 5 | La oficina: entrada, oficina, Lía, Iván, Bruno, Revisar/Aprobar, Hugo derivando | El guion de 2 min de su reporte del 10-dic | Demo y Figura 11 |
| 6 | Lo nuevo desde el 10-dic | Qué cambió y cuántas horas le tomó | Registro de contribuciones y Cap. IV |
| 7 | `prueba_cp05.py` y `prueba_panel.py` corriendo (aunque sea el inicio) | Cómo se califican las respuestas | CP-05 oficial |

**Regla:** solo datos ficticios en pantalla. Que no se vean claves, tokens ni el `.env`; si aparecen, se corta esa parte antes de mandarlo.

### 1.2 Una hoja (en `00_Inbox/2026-12-21_reporte_Diego.md`, con su IA)

Con estos títulos, nada más:
1. **Arquitectura en 5 líneas**: qué corre dónde (Vercel, Railway, su PC, Slack, Claude) y por qué.
2. **Slack o la oficina**: cuál usa el asesor en el celular y cuál la gerencia. Si son las dos, qué hace cada una.
3. **Estado de Railway y de la base**: activo o no, respaldo sí o no y fecha.
4. **Lo nuevo desde el 10-dic** y sus horas.
5. **Qué necesita de Victor** para los casos de prueba.
6. **Torvesa**: firma, encuestas, ficha y un usuario para CP-01 y CP-02. Si no hay nada, que lo diga.

### 1.3 Mensaje para mandarle (WhatsApp, tal cual)

> Diego, esta semana cerramos lo técnico y empezamos los casos de prueba, porque el 28 se cierra el desarrollo y el 4 se entrega. Necesito dos cosas **hoy** para ver si vamos alineados sin que tengas que leer todo el borrador:
> 1. Un video de 10–15 min, de pantalla y voz, sin editar: los repos, Railway, el formulario, Slack y la oficina (el guion de 2 min que tú hiciste), lo nuevo desde el 10 y las pruebas `prueba_cp05` y `prueba_panel`. Sin claves en pantalla.
> 2. Una hoja corta con 6 puntos (te la paso) que tu IA puede llenar en `00_Inbox/2026-12-21_reporte_Diego.md`.
>
> Y una pregunta que no puede esperar: **¿la base de Railway está respaldada?** Si se perdió, cambia cómo medimos.
> Mañana o el miércoles hacemos los casos CP-01 y CP-02 por llamada, 2 horas. ¿Cuál te sirve?
> También te mando una guía de preguntas técnicas del tribunal para que la estudies estas dos semanas: es para que los dos podamos defender todo, no solo yo.

---

## 2. Matriz de alineación: lo documentado frente a lo construido

Leyenda: ✔ alineado · ◐ en parte · ✘ no está · ⚠ riesgo para la defensa

### 2.1 Requisitos y metas (borrador 5 v0.4 frente a los reportes del 7 y del 10-dic)

| Lo que dice la tesis | Lo que hay | Estado | Qué hacer |
|---|---|---|---|
| RQ-01 y RQ-02: registro y aviso en ≤ 5 s | Funcionan, pero **nunca se midieron los 5 s** y Railway está caído | ◐ ⚠ | Medir 10 envíos cuando vuelva la API; si no vuelve, va como limitación |
| RQ-03: registro desde el celular de lo que llega por WhatsApp o teléfono | **No programado** (falta la pantalla) | ✘ | Es el canal principal de Torvesa según el diagnóstico. O se hace un formulario mínimo, o el Cap. IV lo dice «diseñado, no construido» |
| RQ-04 a RQ-07 y RQ-24: responsable, estados, 15 min, motivo y primer contacto | Funcionan en Slack | ✔ (si Railway vuelve) | — |
| RQ-08: reporte del lunes | Solo pruebas automáticas | ◐ | Captura de uno real o «solo automática» |
| RQ-09 a RQ-12: bóveda, plantillas, borrador y aprobación | Funcionan (Slack y oficina) | ✔ | Solo hay **2 plantillas**, provisionales; CP-01 las necesita (§3) |
| RQ-13: buscar por **nombre**, código o tipo | Busca por código o tipo, **no por nombre** (a propósito, por la LOPDP) | ◐ | Ajustar el criterio en la tesis (decisión 2 del 7-dic, que sigue abierta) |
| RQ-14: sin conexión | Won't | ✔ (declarado) | — |
| RQ-15 y RQ-16: registro con huellas | Funciona **en la API de Railway**; la oficina no lo muestra | ◐ ⚠ | CP-03 depende de la copia del registro |
| RQ-19: borrar al vencer el plazo | No programado | ✘ | Limitación: falta que la gerencia fije el plazo |
| RQ-21: solo códigos a la IA | Funciona (Celia y la revisión previa) | ✔ | — |
| RQ-22: SUS ≥ 68 (M6) | Depende de Torvesa | ⚠ | Sin usuarios de Torvesa no hay M6 |
| RQ-23: dos semanas de validación | **No empezó**; la tutora no respondió sobre la semana corta | ✘ ⚠ | Ver §4 |
| RQ-33 a RQ-35: oficina con cuenta, funciones propias y derivar lo ajeno | Cumplen en el ensayo | ✔ | Corrida oficial CP-05 |
| RQ-36: avisar a los 15 min | En parte: no marca los 15 min (eso lo hace la API) | ◐ | Depende de Railway |
| RQ-37: bitácora con documentos | En parte | ◐ | Declarar |
| M1 y M3: primer contacto y fugas con solicitudes reales | **Imposible sin Railway y sin Torvesa** | ✘ ⚠ | Decisión de la semana (§4) |

### 2.2 Diagramas y documentos de Victor que Diego debería estar siguiendo

| Documento de Victor | ¿Diego lo sigue? | Evidencia | Hueco |
|---|---|---|---|
| Proceso TO-BE de 8 pasos (Tabla del Cap. IV: captura → código → aviso → tomar → primer contacto → escalamiento → cierre → reporte) | Sí, en Slack | Reporte del 7-dic | La oficina repite parte del flujo y **no queda claro cuál es la cara oficial** |
| BPMN AS-IS y TO-BE (Anexo 4) | Sin evidencia | Ningún reporte los menciona | Pedirle que diga en el video qué paso del BPMN es cada pantalla |
| Modelo conceptual (Figura 4: dónde vive cada dato) | Sí | `_Contactos` separado; la IA solo ve códigos | — |
| Arquitectura (Figura 9) | ◐ | Bóveda y asistente en **su PC**, no en un servidor | La figura debe decir «PC de la empresa» y la limitación «solo con la PC encendida» |
| Oficina v0.2 de Victor (10-dic) | ◐ | La hizo **antes** de leerla, con otros nombres y otro reparto | Ya se decidió: quedan sus nombres. Falta el botón Devolver |
| Flujos A a E (18-dic) | Sin evidencia de que los leyó | No hay respuesta al mensaje del 18-dic | Que confirme cada flujo en la hoja |
| Matriz de herramientas v0.3 y estudio de costos (API por consumo) | ✘ | Usa `claude -p` con su suscripción | Declarar que el prototipo usa la suscripción y que en operación se cambia a la API (una función) |
| Casos de prueba v0.1 (los escribió él el 8-nov) | Sí los conoce | Son suyos | La carpeta `07_Flujos_Diseno/Resultados_Casos_Prueba/` **no existe**: no se corrió ninguno |

### 2.3 Lectura rápida

Diego construye bien y rápido (unas 6 h entre el 6 y el 10-dic según sus propios registros), pero **trabaja en ráfagas, sin cerrar el ciclo**: no sube el código, no reporta y no corre las pruebas oficiales. Lo que falta no es más desarrollo, sino **evidencia** (CSV, capturas, tablas y video) y **poder explicarlo**. Por eso lo de esta semana son pruebas y estudio, no funciones nuevas.

---

## 3. Casos de prueba de esta semana

Base: `07_Flujos_Diseno/2026-11-14_Casos_Prueba_v0.1.md` (los escribió Diego). Aquí van los cambios para correrlos ya.

| Caso | Qué prueba | Quién | Cuándo | Necesita | Resultado que se guarda |
|---|---|---|---|---|---|
| **CP-01** Cotización con y sin asistente (M2) | Si el borrador ahorra tiempo | Los dos, en orden cruzado (E1 Diego, E2 Victor) | Mar 22 o mié 23 · 1 h | 4 SOL ficticias (S-A a S-D) **ya cargadas** en la bóveda de prueba; la oficina o `borrador.py`; cronómetro; lista de 5 puntos | Tabla de 8 tiempos, medianas, y si citó documentos o puso precios |
| **CP-02** Historial de un cliente ajeno (M4) | Si con la bóveda se encuentra más rápido y mejor | Los dos; **cada uno prepara el material del otro** | Material: lun 21 noche. Prueba: mar 22 o mié 23 · 30 min | Cliente X (lo prepara Victor) y cliente Y (Diego), cada uno en dos formatos: WhatsApp exportado y notas sueltas, y la ficha en la bóveda | Tiempo y aciertos (0–5) por persona |
| **CP-03** Alteraciones del registro (M5) | Que las huellas detectan el 100 % | Diego corre, Victor revisa | Mié 23 a sáb 26 | **Copia** del registro (de Railway o del respaldo), 20 alteraciones con semilla fija | Tabla de 20 filas y la verificación del original |
| **CP-05** Agentes (RQ-33 a 35) | Tema, derivación y 0 fugas | Diego, una sola corrida | Mar 22 | Metas fijadas: ≥ 9/10, ≥ 9/10 y 0 fugas, con la pregunta 68 contada como rechazo | CSV con fecha + tabla por agente |
| **Usuario de Torvesa** (CP-01 y CP-02) | Que alguien que no es autor lo use | 1 persona de Torvesa, sin ayuda | Hasta mié 23 (o 26–28) | Firma de Torvesa | Tiempos + opinión escrita (qué sirvió, qué costó, si lo usaría) |

**Para el día de la llamada (2 h):**
1. (10 min) Diego comparte pantalla y abre la bóveda de prueba con las 4 SOL.
2. (50 min) CP-01: cada uno hace 4 tareas según la tabla de orden; el otro cronometra.
3. (10 min) Pausa e intercambio del material de CP-02.
4. (30 min) CP-02: cada uno responde las 5 preguntas del cliente que preparó el otro.
5. (20 min) Se llenan las tablas en `07_Flujos_Diseno/Resultados_Casos_Prueba/2026-12-2X_CP01_CP02.md` y se revisan juntos.

**Decisiones que faltan (Victor):**
- [DECIDIR-VÍCTOR] CP-03: 20 alteraciones (propuesta de noviembre). Si Railway no tiene datos de la validación, se usa una copia del registro de la prueba de concepto y se dice así.
- [DECIDIR-VÍCTOR] CP-05: las 70 preguntas son las mismas con las que se ajustó el sistema en tres ensayos. Se propone sumar **10 preguntas nuevas que escribe Victor y que Diego no ve antes de la corrida**, y reportarlas aparte.
- [DECIDIR-VÍCTOR] CP-05: ¿se agregan 5 preguntas con la cuenta de asesor? Se propone **sí**: el tribunal preguntará si un asesor puede ver lo de la gerencia, y hoy todo corre como gerencia.

---

## 4. La decisión de la semana: qué pasa con M1, M3 y M6

Sin Railway, sin firma de Torvesa y sin respuesta de la tutora, las metas que miden la empresa real (M1, M3 y M6) **no se van a poder medir antes del 28-dic**. Hay que elegir hoy:

| Opción | Qué implica | Recomendación |
|---|---|---|
| A. Reactivar Railway hoy y hacer la semana corta (26 a 28-dic) con Torvesa | USD 5, firma inmediata y gente de Torvesa entre Navidad y fin de año | Poco realista por las fechas |
| B. **Quedarse con lo controlado**: CP-01, CP-02, CP-03, CP-05, el usuario de Torvesa si se consigue, la encuesta Kano y las entrevistas. M1, M3 y M6 se presentan como **diseñadas, con protocolo listo y no medidas**, y van como limitación y trabajo futuro | Es lo que pidió la tutora («no se maten»). La tesis es de **diseño** (OE4 se reformula a «evaluar el diseño en condiciones controladas») | **Recomendada** |
| C. Medir M1 y M3 con solicitudes simuladas | Datos inventados | **No**: choca con la regla de no usar datos simulados como resultados |

Con la opción B, el borrador 6 cambia el Cap. V: «Validación del diseño en operación experimental controlada» pasa a «protocolo listo, no ejecutado por falta de tiempo y de autorización», y M1, M3 y M6 salen de los resultados. [DECIDIR-TUTORA: confirmarlo en el próximo mensaje.]

---

## 5. Quién necesita qué de quién

| De → Para | Qué | Hasta |
|---|---|---|
| Diego → Victor | Video, hoja, estado de Railway y respaldo, y lo de Torvesa | **Hoy** |
| Diego → Victor | CSV de la CP-05 oficial | Mar 22 |
| Diego → Victor | Material del cliente Y (CP-02) y las 4 SOL cargadas (CP-01) | Lun 21 noche |
| Victor → Diego | Material del cliente X (CP-02) y la hoja de respuestas | Lun 21 noche |
| Victor → Diego | Metas de la CP-05 confirmadas, la decisión A/B/C y si hay preguntas de asesor | **Hoy** |
| Victor → Diego | Guía de defensa técnica (`07_Flujos_Diseno/2026-12-21_Guia_Defensa_Tecnica_Diego_v0.1.md`) | Hoy |
| Diego → Victor | Botón Devolver, rama `panel-fase1` con PR y video de 2 min | Sáb 26 a lun 28 |
| Diego | Estudiar la guía: 45 a 60 min diarios y simulacro con Victor | 22-dic al 2-ene |
