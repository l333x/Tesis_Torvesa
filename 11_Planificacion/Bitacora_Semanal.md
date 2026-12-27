---
titulo: Bitácora semanal (fuente de los informes de avance)
tipo: documento_vivo
tags: [bitacora, informes, planificacion]
---

# Bitácora semanal

> [!info] Cómo se usa
> Una sección `## AAAA-MM-DD · título` por semana (la fecha es el domingo de cierre). El script `99_Scripts/gestion/generar_informe.py` toma la sección más reciente, o la que se le indique, y la cruza con `CRONOGRAMA.md` y con `git log`.
> - **Atención de Víctor:** cada viñeta se convierte en un **comentario de Word** anclado al punto del informe.
> - Se escribe **durante** la semana, no el domingo a última hora.

## 2026-10-11 · Informe 00 — Línea de partida

### Resumen
- Se abrió el proyecto de investigación sobre el **diseño aprobado** («Diseño de un sistema de automatización para la gestión comercial en la Constructora Torvesa», con aval de la tutora y autorización de Torvesa del 29-sep-2026).
- **Fase 0:** lectura completa del borrador; 47 afirmaciones que necesitan fuente; propuesta de estructura y de migración.
- **Fase 0.5:** bóveda de la tesis + repo privado en GitHub + RAG local + respaldos automáticos + lanzadores + instrumentos de campo v0.1.
- **Hallazgo crítico:** los datos del «diagnóstico N = 30» son **simulados**. No se usan. La línea base real se levanta el 15–16 de octubre.

### Decisiones
- **D1** ✅ Lo que el borrador llama «piloto» se denomina «validación del diseño en operación experimental controlada»; nunca «implementación» ni «piloto».
- **D2** ⏳ DSR como marco + Design Thinking en el diseño + Scrum para organizar; «mixto con predominio cuantitativo». **Pendiente de la tutora.**
- **D3** ✅ Se usan los OVA oficiales (4.1–4.3, 5.1/5.3/5.4, 6.1–6.3), mapeados a los objetivos de Víctor.
- **D4** ✅ Dos censos: 30 colaboradores y 33 clientes.
- **D5** ⏳ Escenario B (entrega en enero) como base; escenario A (15-dic) si la tutora lo confirma.
- **D6** ⏳ Proponer retirar OpenTimestamps y reemplazarlo por SHA-256 + log de solo-anexión; justificación de 1 página cuando haya 3 o más fuentes verificadas. **No se borra del documento hasta que la tutora responda.**
- **D7** ✅ VAN/TIR del sistema para Torvesa; el SaaS va como anexo.
- Diagnóstico simulado: **NO se usa** como dato. Se reaplican los instrumentos en campo con protocolo de procedencia.
- El repo no contiene cédulas: el PDF aprobado, las cartas y los documentos históricos quedan solo en local; el `.md` del borrador tiene las cédulas tapadas.

### Hecho
- Bóveda `F:\Obsidian\Tesis_Torvesa`: 37 archivos migrados **por copia** (log con hash); la bóveda 1 no se tocó.
- Repo privado `l333x/Tesis_Torvesa`: invitación a Diego (`PiscesLivie`, escritura); auditoría PII en 0 hallazgos antes de cada push.
- RAG local (e5-base + Chroma), incremental por hash; respuestas con ruta y referencia APA.
- Respaldos: zip diario a las 22:00 y al iniciar sesión; se conservan 30; log.
- Lanzadores en el escritorio (Bóveda 1 / Tesis) con ícono y AUMID propios; aviso si F: no está montada.
- Instrumentos v0.1: I1 colaboradores, I2 clientes, I3 entrevista, C1 consentimiento LOPDP, P1 procedencia, P2 cronometraje (esfuerzo y tiempo transcurrido).
- Cronograma maestro con 53 tareas = 53 issues en 13 milestones.

### Riesgos y bloqueos
- **El diseño firmado por la tutora presenta datos simulados como diagnóstico real.** Si no se aclara antes de la Revisión 1, es un riesgo de integridad académica.
- Las metas **M1, M3, M4 y M6** quedan sin línea base hasta el campo del 15–16 oct. **M2** (30–44 min) no tiene fuente: se mide con cronómetro.
- **Giro del negocio sin confirmar:** el SRI dice vías; el instrumento simulado hablaba de inmuebles. Afecta el vocabulario de los instrumentos.
- El campo depende de permisos de gerencia (cronometraje, muestra documental, lista de clientes) que todavía no están.
- El volumen de solicitudes durante la validación del diseño en operación experimental controlada (2 semanas, 33 clientes) puede ser bajo para las pruebas estadísticas.
- El tablero (Project) de GitHub falta: requiere `gh auth refresh -s project`.

### Atención de Víctor
- Escribir a la tutora **antes** de la Revisión 1: datos simulados, D2, D5 (¿el 15-dic es fecha dura?) y D6.
- Conseguir de gerencia, antes del jueves 15: autorización C1-C, permiso de cronometraje y lista de los 33 clientes (solo a `_crudo/`).
- Confirmar con Torvesa el giro real del negocio y si vende inmuebles.
- Corregir los instrumentos v0.1 → v0.2 el miércoles 14 (cada cambio en un archivo nuevo).
- Ejecutar `gh auth refresh -s project` para crear el tablero kanban.
- Aprobar o ajustar la propuesta de reorganización del repo (renombrados con `git mv`).

### Próxima semana
- **Lun–mié:** fase 1 de fuentes (problema y M2 → metodología → LOPDP → SUS → IA 2023–2026); corte el miércoles en la noche con la matriz afirmación → fuentes → estado.
- **Mié:** instrumentos v0.2 impresos.
- **Jue–vie:** campo (I1, I2, I3, P2-A, P2-B) con el registro de procedencia P1.
- **Fin de semana:** tabulación, anonimización, hashes y auditoría PII.
- **Diego:** aceptar la invitación, clonar, levantar el RAG y hacer el commit de prueba (#10).

## 2026-10-11 · Cambio de enfoque: documentos para personas

### Resumen
- Desde hoy hay dos tipos de documentos: los **.md** son para la IA y los **Word/PDF** son para Víctor y Diego, en lenguaje simple, con diagramas y sin códigos sin explicar.
- Nuevos: **Documento madre** (este, se actualiza cada domingo), **Glosario**, **Auditoría de la bóveda**, **cronograma día a día en Excel** (166 tareas en sprints semanales), **guía de conceptos de negocio**, **scripts de búsqueda de fuentes con Chrome** y su guía de 1 página.
- **Roles corregidos:** Víctor = tesis, fuentes, método, modelo de negocio y finanzas · Diego = todo lo técnico. Diego **no** tendrá acceso a la bóveda 1; esta semana investiga con fuentes (bóvedas, RAG, flujos, CRMs).
- Mañana, lunes 12, conversación con la tutora en la UPS y correo a Torvesa.

### Decisiones
- ✅ Se usa siempre «validación del diseño en operación experimental controlada», nunca «piloto».
- ✅ Reorganización aprobada y hecha: datos simulados marcados «NO USAR», fecha en el nombre de los instrumentos, versiones repetidas fuera del repositorio.
- ✅ Se canceló la copia de la bóveda 1 para Diego (tarea #11 cerrada).
- ✅ La infraestructura queda congelada (la única excepción fueron los scripts de búsqueda).
- ✅ El tablero de GitHub se descarta: el avance se sigue en el Excel del cronograma.
- ✅ «Subasta suiza» queda fuera de la guía de conceptos.
- ✅ Se borró el contenido de la copia cancelada de la bóveda 1 (`F:\Compartir_Diego_PENDIENTE`) y los duplicados se movieron a `_historico`.

### Riesgos y bloqueos
- **El diseño que firmó la tutora presenta datos simulados como si fueran reales.** Hay que contárselo mañana, antes de la primera revisión formal.
- Las metas que dependen de la línea base (la medición del «antes») quedan sin dato hasta que Torvesa autorice el campo: responder en menos de 15 minutos, perder menos clientes antes del primer contacto, encontrar el historial de un cliente ajeno y la usabilidad del sistema.
- El dato «30–44 minutos por cotización» no tiene fuente: se medirá con cronómetro si Torvesa lo permite.
- No sabemos con certeza a qué se dedica Torvesa (en el SRI figura la construcción de vías; las encuestas simuladas hablaban de inmuebles).

### Atención de Víctor
- Mañana: conversar con la tutora usando la hoja de 5 puntos (`08_Reuniones_Tutora/2026-10-12_Puntos_Tutora.pdf`) y escribir el acta ese mismo día.
- Mañana: enviar el correo a Torvesa (borrador en `11_Planificacion/2026-10-12_Correo_Torvesa_borrador.docx`), con respuesta hasta el miércoles 14.
- Borrar la carpeta vacía `F:\Compartir_Diego_PENDIENTE` (la herramienta no me deja borrar carpetas en la raíz de F:).
- Elegir cuál es el Informe Final y cuál es el pitch deck vigentes (hay varias versiones en `10_Antecedentes_Propios`).
- Avisar a Diego que acepte la invitación de GitHub (vence el 18-oct).

### Próxima semana
- Lunes a miércoles: buscar y verificar fuentes (tiempo de respuesta, digitalización de la construcción, metodología, ley de datos, escala de usabilidad en español).
- Miércoles 14: instrumentos corregidos (versión 0.2) y matriz de fuentes.
- Jueves 15 y viernes 16: campo en Torvesa **solo si lo autoriza**; si no, más fuentes.
- Diego: investigar bóvedas de conocimiento, RAG, flujos y CRMs, con un resumen de 1 página para Víctor.
- Domingo 18: revisión de la semana con «explícame lo tuyo».


## 2026-10-18 · Revisión del sprint 1 (12–18 oct)

### Resumen
- **Qué se hizo:**
  - lunes 12: 22 fuentes verificadas, base de fuentes, manual de redacción y app;
  - martes 13: formatos oficiales UPS y MANUAL_TESIS v0.2;
  - domingo 18: corte de la fase 1, con 8 verificadas más (30 en total), matriz afirmación–fuente–estado, C1 v0.2 (LOPDP), I1 v0.2 (SUS validada en español), resumen del problema para Diego e instrucciones para la IA de Diego (`IA_DIEGO.md`).
- **Qué no se hizo:**
  - del martes 13 al mediodía al sábado 17 no hubo trabajo (dos días de retraso, según Víctor);
  - el campo en Torvesa no se hizo;
  - Diego no empezó su parte.
- **Qué aprendimos:**
  - la evidencia no respalda la ventana de 5–15 min (A10), que pasa a ser una decisión de diseño;
  - la ley no fija los 12 meses de archivo (A45): es un plazo que fija la tesis;
  - las editoriales grandes bloquean la descarga automática, así que hace falta un rato de descarga a mano.

### Decisiones
- ✅ Tutora: Víctor conversó con ella el 12-oct y no hubo objeciones a los 5 puntos. El acta se hará más adelante (decisión de Víctor).
- ✅ Antecedentes vigentes: **Informe Final del 22-jul** y **pitch decks del 22-jul b y c** (una mezcla de los dos). Los demás pasaron a `_versiones/`; `2026-07-16_teamslash.pdf` se queda.
- ✅ Diego se encarga de conseguir la información y los permisos de Torvesa.
- ✅ Las tareas de Diego se organizan en bloques dobles del 19 al 24 oct, guiadas por su IA con `IA_DIEGO.md`.
- ✅ La carpeta vacía `F:\Compartir_Diego_PENDIENTE` ya se borró (lo hizo Víctor).

### Riesgos y bloqueos
- **El campo depende de Torvesa:** sin línea base no hay análisis de datos (S2-T02, S2-T04) ni proceso AS-IS completo.
- 19 de 42 filas de la matriz siguen sin fuente; el capítulo 2 (CRM, A21–A27) es lo más urgente para Víctor.
- La fecha de entrega (D5: 15-dic o enero) sigue sin confirmar.

### Atención de Víctor
- Bajar a mano los PDF de la lista de `F1_reporte_2026-10-18.md`.
- Revisar la matriz, C1 v0.2, I1 v0.2, el resumen del problema y `IA_DIEGO.md`.
- Confirmar con la tutora la fecha de entrega (D5).
- Llamada de 20 min con Diego: «explícame lo tuyo».

### Próxima semana (sprint 2, 19–25 oct)
- **Víctor (bloques dobles):**
  - lun: cap. 1 parte 1 + PDF a mano;
  - mar: cap. 1 parte 2 + fuentes de CRM A21–A27;
  - mié: cap. 2 parte 1 + censo y métodos (biblioteca);
  - jue: cap. 2 parte 2 + A44 y A30;
  - vie: fuentes de IA + lienzo del modelo de negocio;
  - sáb: cap. 3 parte 1 + resumen para Diego;
  - dom: cap. 3 parte 2 + revisión del sprint.
- **Diego:** bloques A–H de `IA_DIEGO.md` (arranque, bóvedas y RAG, documentación oficial y precios, BPMN, herramientas) y el campo cuando Torvesa autorice.

### Decisiones (18-oct, noche)
- ✅ **D5 — Escenario B:** la fecha límite es el **lunes 4-ene-2027**, con el documento final completo y listo para la revisión de la tutora. El cronograma ya estaba armado así (Entrega-T01), así que no se comprime nada.
- ✅ `ejemploInformeTesis.docx` y `ejemploInformeTesisArticulo.docx` (cédulas de terceros) salen del repositorio y quedan solo en local (`.gitignore`).

### Análisis de avance y metas del sprint 2 (18-oct, noche)
- **Avance:** 7 de 166 tareas (4 %); faltan 11 semanas para el 4-ene-2027.
  - Fuentes: 30 verificadas de 60–100.
  - Matriz: 16 de 42 con algo verificado; lo más débil es el cap. 2 (CRM, A21–A27).
  - Instrumentos: C1 e I1 en v0.2.
  - Capítulos: ninguno empezado.
- **Ruta crítica:** caps. 1–3 → Revisión 1 (26–30 oct); campo → línea base → diseño (2–8 nov) → prueba de concepto (9–15 nov) → validación del diseño en operación experimental controlada (23 nov–6 dic) → medición posterior (7–13 dic) → tesis al 90 % (18 dic) → 4 de enero.
- **Riesgo principal:** la autorización de Torvesa. El campo debería hacerse a más tardar la semana del 2-nov.
  - Si Torvesa no responde hasta el **viernes 24-oct**, se escala: llamada de Víctor al Ing. Torres o carta de respaldo de la tutora. Se decide ese día.
- **Metas al 25-oct:**
  - caps. 1, 2 y 3 en v0.1, editados por Víctor;
  - unas 55 fuentes verificadas;
  - menos de 10 afirmaciones sin fuente;
  - lienzo del modelo de negocio en borrador.
- **Seguimiento a Diego:** el mensaje con su tabla se envió por WhatsApp el 18-oct. Si el martes 20 no ha hecho el bloque A (repo clonado), hay que hablar con él.

## 2026-10-19 · Sprint 2, día 1 (lunes)

### Resumen
- **Qué se hizo (Víctor pidió adelantar la semana):**
  - cap. I v0.1 en dos partes (contexto, empresa, problema, evidencias, delimitación, pregunta; justificación, objetivos, preguntas, metas y alcance), con control de cambios frente al diseño aprobado;
  - cap. II v0.1 (marco teórico) con lo verificado y cap. III v0.1 completo (metodología);
  - lienzo del modelo de negocio v0.1 (propuesta de valor para Torvesa + TEAMSLASH como anexo, D7);
  - resumen del cap. I para Diego;
  - 7 fuentes verificadas (37 en total) y matriz v0.2 (15 afirmaciones sin fuente; A30 y A35 salen por D6).
- **Correcciones al diseño aprobado:** fuera los datos simulados, los «30–44 min», el «60 veces» y la ventana de «5–15 min» atribuida a Oldroyd; índice de digitalización atribuido a Manyika et al. (2015).
- Detalle en `11_Planificacion/F1_reporte_2026-10-19.md`.

### Atención de Víctor
- Revisar en Word los caps. I, II y III y el lienzo (control de cambios activado).
- Bajar los PDF de la lista del reporte del 19-oct (ya no hace falta Lewis y Sauro).
- Decidir: plan de precios de la bóveda y la IA; TEAMSLASH como antecedente propio.

## 2026-10-20 · Sprint 2, día 2 (martes)

### Resumen
- **Víctor aprobó en el chat:** las v0.1 de los caps. I, II y III y del lienzo; las frases nuevas de A28 y A29; DEC-16 (bóveda en el plan Estándar, asistente de IA solo en el Premium); y DEC-17 (TEAMSLASH como antecedente propio, sin cifras).
- **Salió la v0.2** de los capítulos y del lienzo. Solo lo de hoy va marcado con control de cambios.
- **NotebookLM:** cuaderno con 29 fuentes, resumen de audio, mapa mental y resumen en video para Diego. Reglas en `11_Planificacion/NotebookLM_Flujo.md`.
- **Fuentes:** 40 verificadas (norma SHA-256, Peña-Ramírez 2024, Bakiyalakshmi 2026). Búsqueda documentada de A28 y A29. Matriz v0.3.
- Detalle en `11_Planificacion/F1_reporte_2026-10-20.md`.

### Atención
- **Diego:** confirmar si TEAMSLASH guarda los datos en Google Sheets (lo que dice el Informe Final) o en PostgreSQL (lo que dice el pitch).
- **Víctor:** bajar a mano los PDF de la lista del 19-oct y la revisión de *Infrastructures* (2025).

## 2026-10-21 · Sprint 2, día 3 (miércoles)

### Resumen
- **Gemini Deep Research no sirvió:** falló otra vez y ya no aparece en el menú. Claude buscó con las APIs y Consensus.
- **Fuentes:** 49 verificadas (+9). Ahora tienen respaldo RAG (Lewis, 2020), *local-first* (Kleppmann, 2019), Obsidian (licencia, precios y permisos), el plugin de Git en el móvil, la Ley de Comercio Electrónico, y el CRM en pymes (AlQershi, 2020; Gil-Gomez, 2020).
- **Matriz v0.4:** 7 afirmaciones sin fuente (antes 15) y 17 respaldadas (antes 10).
- **NotebookLM:** 37 fuentes.
- Detalle en `11_Planificacion/F1_reporte_2026-10-21.md`.

### Atención
- **Contradicción en A23:** AlQershi et al. (2020) no dice que «solo» las dimensiones tecnológica y organizativa afecten el desempeño. Hay que reformular (frase propuesta en el reporte).
- **A25:** Gil-Gomez et al. (2020) es una propuesta conceptual; no prueba nada.
- **Víctor:** bajar Agag (2023), de Haan (2015) y Gil-Gomez (2020), que son abiertos pero con CAPTCHA; y pedir a la biblioteca UPS Ohiomah (2019), Habel (2025) y Rodriguez y Boyer (2020).

## 2026-10-22 a 2026-10-27 · Cierre del sprint 2 y arranque del sprint 3

### Qué pasó del 22 al 27
- **Víctor:** del 22 al 26 no hubo sesiones de trabajo, así que no hay bitácora ni reportes F1 de esos días. Los capítulos siguen en la v0.2 del 20-oct y la v0.3 espera su revisión.
- **Diego (25-oct, domingo):** subió los bloques C a H de una vez, en 5 commits. Detalle en `00_Inbox/2026-10-25_reporte_Diego.md`.
  - Unió la base de fuentes con la del 21-oct. Hay **93 verificadas**, contando las suyas.
  - Tabla de precios de 3 proveedores de LLM; propone **Claude Sonnet 5.5** para A36, pero falta el visto bueno de Víctor.
  - 6 fichas de BPMN, entre ellas la especificación oficial de la OMG, con lo que **CTX-PROC queda propuesta como respaldada**.
  - **AS-IS v0.1** (`07_Flujos_Diseno/2026-10-25_AS-IS_v0.1.*`): borrador hecho con el Informe Final del 22-jul y sin validar en campo; marca 5 puntos donde se pierde tiempo.
  - **Inventario de herramientas v0.1 y v0.2:** 13 herramientas, criterios C1–C8 con pesos y puntuación.
  - Resúmenes de 1 página: bóvedas y RAG, y CRM y flujos.
- **Torvesa:** sigue sin autorizar el campo. El escalamiento previsto para el 24-oct no quedó registrado.

### Revisión del sprint 2 (19–25 oct), que quedó pendiente
- **Qué se hizo:**
  - **Víctor (con Claude):** caps. I, II y III y el lienzo en v0.2 (adelantados al 19 y 20-oct); 49 fuentes verificadas hasta el 21-oct; matriz v0.4 con 7 afirmaciones sin fuente.
  - **Diego:** bloques A a H completos, con retraso, más el AS-IS v0.1 y el inventario v0.2.
- **Qué no se hizo:**
  - **campo y línea base:** S2-T02, T04 y T17 están bloqueadas porque Torvesa no autorizó;
  - el resumen de 1 página del AS-IS (S2-T15);
  - la confirmación de TEAMSLASH (Google Sheets o PostgreSQL);
  - la llamada de revisión (S2-T18);
  - la v0.3 de los capítulos, que espera a que Víctor revise la v0.2;
  - las respuestas a las dudas 1 a 10 de Diego.
- **Qué aprendimos:**
  - Diego rinde mejor con bloques largos. El trabajo de una semana lo subió en un solo día, el domingo. Desde ahora el retraso se avisa el mismo día y se sube al cerrar cada bloque, sin esperar al domingo.
  - El campo es la ruta crítica y depende de una sola persona en Torvesa. Hace falta un plan B: carta de respaldo de la tutora.
  - Cuando el cronograma y `IA_DIEGO.md` dicen cosas distintas, Diego pierde tiempo preguntando (duda 1 del 19-oct). Desde el 27-oct manda `IA_DIEGO.md` §5b, que ya coincide con el Excel.

### Replanificación (27-oct)
- **En el cronograma:**
  - las tareas de Diego hechas se marcaron con su fecha real;
  - las bloqueadas quedan como «Movido», con una copia en el día nuevo (nota «reprogramada 27-oct»);
  - tareas nuevas: S3-T15 a S3-T19 y S4-T16 y S4-T17.
- **Fechas de Diego:**
  - TEAMSLASH hoy;
  - respuesta de Torvesa el 28-oct;
  - elicitación de requerimientos el 30 y 31-oct;
  - resumen del AS-IS el 1-nov;
  - campo el 3-nov (si Torvesa autoriza);
  - análisis de la línea base el 8-nov.
- **Carga:** el 3-nov se pasa del límite (campo de 4 h más el TO-BE parte 2). Si hay campo, el TO-BE parte 2 se termina el 8-nov.
- **Detalle por bloques:** `IA_DIEGO.md` §5b.


## 2026-10-28 a 2026-11-04 · Sprint 3 sin Revisión 1 y sprint 4 adelantado por Diego

### Qué pasó
- **Revisión 1:** no se hizo ni el 28 ni el 29-oct. Con los feriados del 2 y 3-nov no hubo cita. Se busca para el **jueves 5 o el viernes 6-nov**.
- **29-oct (Víctor, con Claude):**
  - versión del 29-oct de la presentación, la hoja de puntos y el guion;
  - guía de puntos de la elicitación (`07_Flujos_Diseno/2026-10-29_Guia_Puntos_Elicitacion.*`).

  Se suben con el commit del 4-nov.
- **Diego (2-nov), bloques L a Q:**
  - revisión técnica de la elicitación: TEAMSLASH v2 usa PostgreSQL y **no está en línea** (RIE-07); requerimiento nuevo RQ-24 (hora del primer contacto);
  - resumen del AS-IS;
  - casos de uso y modelo conceptual;
  - TO-BE v0.1 en 3 partes;
  - bóveda del sistema v0.1;
  - resumen de la bóveda;
  - su parte de la revisión del sprint 4, con el plan del sprint 5.

  Detalle en `00_Inbox/2026-11-02_reporte_Diego.md`.
- **Cambio de método (propuesta de Diego, 2-nov):** según la directora de carrera, recoger datos de personas lleva otra autorización, más larga. Se propone medir sin encuestas, entrevistas, observación, taller ni SUS (`00_Inbox/2026-11-02_aviso_sin_encuestas_ni_entrevistas.md`).
  - **Víctor (4-nov):** se lleva a la tutora como propuesta, no como algo decidido.
  - El Cap. III se reescribe después de su respuesta.

### 4-nov (Víctor, con Claude)
- **Revisión 1, versión del 4-nov** (`08_Reuniones_Tutora/2026-11-04_*`):
  - presentación de 16 diapositivas, con 3 nuevas: la propuesta sin datos de personas, el TO-BE, y los casos de uso con la bóveda;
  - hoja de puntos con una sección nueva y 9 decisiones;
  - guion.
- **Cronograma:**
  - las tareas de Diego del 2-nov quedan como hechas;
  - la Revisión 1 y su acta pasan al 5 o 6-nov;
  - notas en S3-T16, S4-T16 y S4-T17 por el cambio de método.

### Pendiente
- **Víctor:**
  - pedir la cita a la tutora y ensayar con Diego;
  - responder las 11 dudas de Diego del 2-nov: RQ-02, RQ-24, la sincronización de la bóveda, `_Contactos` y el LLM (A36);
  - patrones de la bóveda 1 (S3-04);
  - matriz de decisión de herramientas, CAPEX y OPEX (S4-T08, T10 y T12).
- **Después de la Revisión 1:**
  - acta;
  - Cap. III v0.4;
  - elicitación v0.2;
  - AS-IS v0.2 (bloque K de Diego).

## 2026-11-07 · Primer borrador de la tesis para la tutora

### Qué pasó
- La Revisión 1 **todavía no se hizo**. Víctor decide llevarle a la tutora un **primer borrador completo** para que corrija sobre el documento.
- Torvesa sigue sin responder. El campo de Diego (S4-T16 y S4-T17) queda en espera, por decisión de Víctor.
- **Primer borrador** (`06_Capitulos/2026-11-07_Tesis_Borrador1_v0.1.docx` y `.pdf`, 55 páginas, formato UPS):
  - portada, nota para la tutora con el estado de cada capítulo, índice, resumen provisional;
  - caps. I–III v0.3 con los cambios aceptados y sin comentarios internos;
  - al inicio del Cap. III, un recuadro con la propuesta de medir sin datos de personas (DEC-21 a DEC-23);
  - **Cap. IV Desarrollo técnico v0.1** (nuevo, `2026-11-07_Cap4_Desarrollo_Tecnico_v0.1.md`): AS-IS preliminar, 5 puntos críticos, 24 requisitos, casos de uso, modelo conceptual, TO-BE en 3 partes, componentes, bóveda, protección de datos y riesgos; costos y VAN/TIR quedan para el sprint 5;
  - esquema de los caps. V y VI (`2026-11-07_Cap5_Cap6_Esquema_v0.1.md`);
  - 59 referencias unidas; marcadores: FALTA-FUENTE 16, FALTA-DATO 30, DECIDIR-TUTORA 6, DECIDIR-VÍCTOR 3, VERIFICAR-PÁG 2.
- **Presentación y guion, versión del 7-nov** (`08_Reuniones_Tutora/2026-11-07_*`): portada, diapositiva 2 y cronograma con el borrador; el guion pide entregar el borrador impreso y acordar cómo devuelve las observaciones.

### Para revisar (Víctor)
- Incoherencias que el borrador deja a la vista:
  - el Cap. I dice «cuatro casos de prueba» y el cronograma dice 3;
  - la validación aparece del 23-nov al 5-dic en el Cap. I y del 24-nov al 5-dic en la presentación.
- ¿El censo de 5 personas del Informe Final fue real o era parte de lo simulado? (marcador en el Cap. IV).
- Pedir la cita a la tutora (SOL-09, actualizado en la app).

### Pendiente
- **Víctor:** sprint 4 (requisitos, matriz de herramientas, CAPEX y OPEX), que alimentan la sección de viabilidad del Cap. IV.
- **Después de la Revisión 1:** acta, Cap. III v0.4 y borrador v0.2 con las observaciones.

## 2026-11-10 · Borrador 2, finanzas, FODA y prototipo revisado

### Qué pasó (Víctor, con Claude)
- **Repos del prototipo:** acceso con `l333x` a `teamslash-landing` y `teamslash-api`; `teamslash-poc` da «no encontrado» (falta la invitación de Diego). Servidor y página en línea.
- **Hallazgos del código:** la clave de la API está en la página pública y también permite leer y modificar solicitudes; RQ-05 a RQ-08 ya están programados en la rama `rq18-consentimiento`, sin unir a `main`.
- **Respuestas a las 7 preguntas de Diego:** propuesta en `00_Inbox/2026-11-10_respuestas_Victor_a_Diego_PROPUESTA.md`. **Víctor aún no las aprueba.**
- **Finanzas y herramientas** (`06_Capitulos/Modelo_Negocio/2026-11-10_*`): matriz de 11 alternativas (gana el stack del prototipo, 4,14 de 5) y modelo financiero con supuestos: VAN −10.282 / 11.557 / 66.526 USD (pesimista / base / optimista). El caso depende de recuperar unas 3 obras al año; todos los montos de Torvesa son supuestos.
- **Necesidad, FODA, proceso estrella, guía de negociación y pitch** v0.1 (`06_Capitulos/` y `Modelo_Negocio/`). 18 fichas nuevas en `02_Fuentes/`.
- **Figuras** (`06_Capitulos/Figuras/2026-11-10_*`) y tablero privado de Miro: https://miro.com/app/board/uXjVEP28Oyg=/ (falta revisar a ojo que nada se salga de su marco).
- **Borrador 2 de la tesis** (`06_Capitulos/2026-11-10_Tesis_Borrador2_v0.2.docx` y `.pdf`): Cap. IV v0.2 y Caps. V–VI v0.2; caps. I–III sin cambios. Marcadores: FALTA-FUENTE 19, FALTA-DATO 35, DECIDIR-TUTORA 9, DECIDIR-VÍCTOR 7, VERIFICAR-PÁG 3.

### Pendiente
- **Víctor:** enviar SOL-09 a la tutora; mensaje a Diego (invitación, claves, rama publicada); aprobar o cambiar las respuestas a Diego; revisar el borrador 2.
- **Sin verificar:** IVA 15 % (decreto), aporte IESS, normas ISO, A9 (Oldroyd), uso de WhatsApp en Ecuador, precio de Odoo.
- **Claude:** cronograma (tareas de Diego del sprint 5 como hechas), registro de contribuciones, auditoría PII, commit y push al cerrar el día.

### 10-nov, segunda ronda (tarde)
- **Estudio de costos v0.2** (`06_Capitulos/Modelo_Negocio/2026-11-10_Estudio_Costos_v0.2.*`): TEAMSLASH como negocio (punto de equilibrio: 27, 51 y 126 clientes según el tamaño), Torvesa como cliente (VAN base USD 12.388 por su cuenta y USD 15.832 como servicio), y bóveda, asistente y AWS. Los precios de venta y los sueldos son supuestos.
- **Gantt** (`11_Planificacion/2026-11-10_Gantt_Tesis_v0.1.xlsx`), **revisión del cronograma** con 29 cambios propuestos (sin aplicar) y tablero privado de Trello: https://trello.com/b/VdkwofqC. Avance real: 36 %.
- **Flujos revisados** (`07_Flujos_Diseno/2026-11-10_Revision_Flujos.md`): 6 figuras nuevas con tiempos; `99_Scripts/figuras/Generar_Figuras.bat` las regenera (herramienta nueva, pedida por Víctor).
- **Por qué nosotros** v0.1, **documento maestro para IA** (`11_Planificacion/2026-11-10_Documento_Maestro_Para_IA.*`) y **borrador 2 v0.3** (66 páginas; solo cambia la figura del proceso central; el Cap. IV sigue con las cifras del modelo v0.1).
- Copia de todo en el Escritorio: `REVISION TRAS FABLE` (copias; la bóveda es la fuente).
- **Pendiente de Víctor:** decidir si el Cap. IV pasa a las cifras v0.2, cuál tablero de Trello se queda y los 29 cambios del cronograma.

### 2026-11-15 (domingo) · Modelo de negocio con un solo cliente, datos reales
- **Pedido de Víctor:** partir de una sola empresa (Torvesa), vender primero la idea (necesidad y oportunidad) y después la viabilidad; dos planes (Estándar y Premium, el Premium cubre lo que el Estándar no); cobrar el trabajo de los fundadores; 80 % real; Excel que la directora de carrera (Contabilidad y Auditoría) entienda sin explicación; escalamiento al final con techo de 20 empresas.
- **Modelo financiero v0.2** (`06_Capitulos/Modelo_Negocio/2026-11-15_Modelo_Financiero_v0.2.xlsx`): estructura de estudio financiero (inversión → costos → precio → ingresos → estado de resultados → flujo → evaluación), panel con listas desplegables, 63 supuestos con tipo y fuente, nombres en las fórmulas, glosario y 30 fuentes. Escenario base: Estándar USD 175/mes (VAN negativo: no devuelve el levantamiento); **Premium USD 275/mes + USD 311, VAN USD 427, TIR 26 %, B/C 1,03**; Torvesa VAN USD 13.618, se paga con 1,9 obras al año; el sistema costaría el 56 % de la utilidad de una constructora pequeña típica. Real: 71 % de lo que depende de nosotros; 6 % de lo de Torvesa.
- **Análisis financiero v0.2**, **caso de negocio v0.1**, **Por qué nosotros v0.2**, **exposición de 1 página** (.md/.docx/.pdf) y **matriz de herramientas v0.2** (portada + hoja «Por qué nosotros»). Estudio de costos v0.3 (techo de 20 y precio por tipo de empresa) queda para el escalamiento.
- **Fuentes:** +24 fichas verificadas (sueldos TI, IESS, Código del Trabajo, IR y RIMPE, retenciones, GEM Ecuador 2025, BLS, CB Insights, INEC REEM 2025, Damodaran, Superintendencia de Compañías, SRI, Kommo, Leadsales, Callbell). Tablas: `2026-11-15_Datos_Reales_Frente_A1.md` y `2026-11-15_Datos_Torvesa_Publicos.md`.
- **Hallazgos que contradicen el borrador:** TMAR 12 % no se sostiene (prima de riesgo de Ecuador 17,18 %); margen neto del sector 1,9 %, no 10 %; aporte patronal 12,15 %; Torvesa no está en la Superintendencia de Compañías y el SRI la registra como constructora de **vías** (F4210).
- **Pendiente de Víctor:** confirmar con Diego la actividad y el tipo de sociedad de Torvesa; pedir formularios 101 de 2023–2025; horas reales del levantamiento; decidir independientes o SAS, margen, plazo de recuperación y precios por tipo de empresa.

### 15-nov, segunda ronda · Presentación de 1 minuto, Trello y Gantt
- **Presentación de 1 minuto** (`06_Capitulos/Modelo_Negocio/2026-11-15_Presentacion_1min_v0.1.pptx/.pdf/.md`): 5 diapositivas (necesidad → oportunidad → planes → viabilidad → cierre y pedido), guion en las notas. Cubre S5-T11 y sirve de base para S6-T01.
- **Gantt v0.2** (`11_Planificacion/2026-11-15_Gantt_Tesis_v0.2.xlsx`; la v0.1 queda igual): estado al 15-nov, S4-T08/T10/T12 y S5-T01/T03/T05 apuntan a la v0.2, S5-T11 y S5-T14 por aprobar, y 6 filas NUEVA que salen del modelo de negocio (1 hecha, 5 pendientes). `Cronograma_Tesis.xlsx` no se tocó.
- **Trello** (https://trello.com/b/VdkwofqC, ahora «(15-nov)»): 8 tarjetas actualizadas y 6 nuevas (1 en Hecho y 5 en «Pendiente esta semana»). Nadie lo había tocado desde el 10-nov.

### 15-nov, tercera ronda · Puesta al día: borrador 3, Revisión 2 y paquete para la profe
- **Pedido de Víctor:** terminar lo atrasado, dejar lista la semana siguiente, una carpeta del estudio de costos para presentarle a la profe esta semana y un borrador 3 bien estructurado para la tutora. Se trabajó en 2 frentes en paralelo. Los archivos nuevos van fechados 16-nov, inicio de la semana de presentación.
- **Frente A · Borrador 3** (`06_Capitulos/2026-11-16_Tesis_Borrador3_v0.1.docx/.pdf`, 76 páginas, 78 referencias, 9 anexos), con nota para la tutora (DEC-18 a DEC-23):
  - Cap. I v0.4: 3 casos de prueba; Torvesa con marcador por F4210.
  - Cap. III v0.4.
  - Cap. IV v0.4: cifras del modelo v0.2, LOPDP con 10 obligaciones, trazabilidad (19 requisitos cubiertos, 3 huecos: RQ-08, 16 y 19) y riesgos.
  - Caps. V y VI v0.3 con criterios y conclusiones provisionales.
  - Matriz de riesgos v0.1 en Excel: 18 riesgos.
  - Marcadores: FALTA-FUENTE 21, FALTA-DATO 53, DECIDIR-TUTORA 9, DECIDIR-VÍCTOR 7, VERIFICAR-PÁG 3. Cambios en `06_Capitulos/2026-11-16_Cambios_Borrador3.md`.
- **Frente B:**
  - carpeta del Escritorio `PARA LA PROFE - Estudio de costos` (16 archivos) con guía de lectura (`Modelo_Negocio/2026-11-16_Guia_Lectura_Profe.*`);
  - presentación de la Revisión 2 (10 diapositivas) y guion con 10 preguntas probables (`08_Reuniones_Tutora/2026-11-16_Revision2_*`);
  - protocolo de la validación v0.1 (`11_Planificacion/2026-11-16_Protocolo_Validacion_v0.1.*`);
  - resúmenes de 1 página para Diego (Cap. I y requisitos y costos);
  - agenda de la revisión de sprint S5 y plantilla del acta de la Revisión 2;
  - 3 mensajes **en borrador, sin enviar** (`00_Inbox/2026-11-16_*_BORRADOR.md`): tutora (SOL-09), Torvesa vía Diego y Diego.
- **Carpeta** `PARA LA TUTORA - Borrador 3 y Revision 2` en el Escritorio.
- **Gantt v0.3** (`11_Planificacion/2026-11-15_Gantt_Tesis_v0.3.xlsx`): avance ponderado 43 % frente a 40 % del tiempo, si Víctor aprueba lo entregado (21 tareas por aprobar). Quedan 6 atrasadas: S3-T04 y S3-T09 (bóveda 1, solo Víctor), S3-T10 y S5-T10 (Diego), S3-T13 (sesión de negocio) y S3-T14 (revisión de sprint; su agenda ya está, falta la reunión). Trello: 12 tarjetas actualizadas y 2 nuevas.
- **Pendiente de Víctor:** revisar el borrador 3 y la carpeta de la profe; enviar los 3 mensajes; ensayar la Revisión 2; aprobar los casos de prueba; decidir RQ-25, el margen y el plazo; leer el Reglamento de la LOPDP (Decreto 904).

## 2026-11-18 · Preparación de la Revisión 2 (reunión con la tutora el jueves 19-nov)

### Qué pasó (Víctor, con Claude)
- **Lo que trajo Diego (15 y 16-nov):** horas del levantamiento (≈ 50,5 h con reuniones), claves del servidor separadas y comprobadas en línea (S7-T01), CP-03 con 20 alteraciones al azar, propuesta de que la evaluación heurística sea el CP-04, tres cambios al mensaje a Torvesa y su guion de las diapositivas 4 a 6. Ensayo por llamada previsto para hoy.
- **Presentación v0.2** (`08_Reuniones_Tutora/2026-11-18_Revision2_Presentacion_v0.2.pptx/.pdf`; la v0.1 queda igual):
  - diapositiva 2: «tres casos de prueba listos y un cuarto si acepta la heurística»;
  - diapositiva 6: cuatro tarjetas (CP-04 · M6, condicionado a DEC-23) y CP-03 con 20 alteraciones;
  - diapositiva 9: la validación empieza con la autorización de Torvesa (prevista del 23-nov al 5-dic); avance de 37 a 43 % con el 45 % del tiempo; claves separadas como avance;
  - notas del orador de las diapositivas 5, 6 y 9.
- **Guion v0.2** (`2026-11-18_Revision2_Guion_v0.2.md/.docx/.pdf`): preguntas 4 y 10 al día y pregunta nueva 11 (¿se llega si Torvesa no autoriza?).
- **Mensaje a Torvesa v0.2** (`00_Inbox/2026-11-18_Mensaje_Torvesa_via_Diego_v0.2_BORRADOR.md`): mensaje 1 con los datos de la empresa, listo para enviar; mensaje 2 con las fechas, después de DEC-21.
- Carpeta del Escritorio `PARA LA TUTORA - Borrador 3 y Revision 2` con la presentación y el guion v0.2.

### Pendiente
- **Víctor:** ensayar con Diego hoy; aprobar el mensaje 1 a Torvesa para que Diego lo envíe; en la reunión, anotar DEC-18 a DEC-23 en la plantilla del acta.
- **Después de la reunión:** acta de la Revisión 2, respuestas a la app, Cap. IV (fila del Art. 37 de la LOPDP a cumplido) y borrador 4 con las observaciones.

### 18-nov, segunda ronda · Lo previo a la validación, en Word y PDF
- **Pedido de Víctor:** lo pendiente antes de que arranque la validación y los documentos para la reunión, en Word y PDF.
- **Lista de lo previo** (`11_Planificacion/2026-11-18_Previo_Validacion_v0.1.md/.docx/.pdf`): ruta de 12 pasos con responsable, lugar, fecha y dependencia; lo que da Torvesa, lo que decide la tutora y lo que deja listo Diego. Figura en `11_Planificacion/Informes/_figuras/2026-11-18_Ruta_Previo_Validacion.png`.
- **Resumen para la tutora** (`08_Reuniones_Tutora/2026-11-18_Resumen_Tutora_Revision2_v0.1.*`): qué se trae, lo principal en cuatro líneas, las seis decisiones con nuestra propuesta y dos pedidos.
- **Protocolo v0.2** (`11_Planificacion/2026-11-18_Protocolo_Validacion_v0.2.*`; la v0.1 queda igual): fechas atadas a la autorización, CP-03 con 20 alteraciones, CP-04 condicionado a DEC-23, claves separadas hechas.
- **Mensajes a Torvesa v0.2** en Word y PDF; el adjunto apunta al protocolo v0.2.
- Todo copiado a la carpeta del Escritorio (00, 04, 07 y 08).
- **Por confirmar con Diego:** cuentas individuales, respaldo y unión de la rama `rq18-consentimiento` a la principal.

## 2026-11-20 (viernes) · La Revisión 2 se movió, decisiones de Víctor y trabajo de clase

### Qué pasó (Víctor, con Claude)
- **Revisión 2:** no se hizo el 19-nov. Falta la fecha nueva.
  - Mensaje a la tutora en borrador: `00_Inbox/2026-11-20_Mensaje_Tutora_Reprogramar_Revision2_BORRADOR.md`. Pide fecha desde el lunes 23-nov y pone primero la DEC-21.
  - Quedan bloqueadas el acta (S6-T05) y las observaciones (S6-T10 y S6-T11).
  - DEC-18 a DEC-23 siguen abiertas.
- **Decisiones de Víctor:**
  - aprobó el **mensaje 1 a Torvesa** (datos de la empresa), que envía Diego; el mensaje 2 (fechas) espera la DEC-21;
  - **DEC-24 (S6-N02):** independientes al inicio, margen de 20 % y 36 meses para recuperar el levantamiento, como ya usa el modelo v0.2.
- **Mensaje a Diego** en borrador: `00_Inbox/2026-11-20_Mensaje_a_Diego_BORRADOR.md`. Lleva el envío del mensaje 1, la Revisión 2 movida, lo previo del sistema (RQ-20, respaldo, rama RQ-18, casos de prueba) y sus horas al día.
- **Gantt v0.4** (`11_Planificacion/2026-11-20_Gantt_Tesis_v0.4.xlsx`; la v0.3 queda igual). Cambian 9 filas: S6-N02 hecha; S6-T04, T05, T10 y T11 bloqueadas; S6-T08, N01, N03 y N04 en curso. `Cronograma_Tesis.xlsx` no se tocó.
- **Trabajo de clase, fuera de la tesis:** proyecto final de Procesos para Negocios Digitales (prof. Caiza).
  - Son 14 diapositivas en PDF, en estilo McKinsey, con el proceso estrella, las horas, el costo, la rentabilidad, el Gantt y la captura real del Trello.
  - Está en `Documents\Proyecto_Final_Procesos_Torvesa` y tiene una copia en el Escritorio.
  - El método quedó guardado como skill `diapositivas-pdf`.

### Riesgo
- **La validación del 23-nov ya no es segura.** Depende de la DEC-21 (tutora) y de la autorización de Torvesa. Si la tutora responde la semana del 23, la validación se corre a la semana del 30-nov y se come parte de la holgura del 21-dic. Se decide cuando haya fecha.

### Pendiente hasta el domingo 22-nov
- **Víctor:**
  - enviar el mensaje a la tutora y el mensaje a Diego;
  - anotar sus horas del levantamiento (S6-N03);
  - revisión del sprint 6 con Diego el domingo (S6-T12).
- **Diego:**
  - enviar el mensaje 1 a Torvesa;
  - RQ-20, respaldo y rama RQ-18 (REV2-04);
  - los 3 casos de prueba (S6-T09);
  - sus horas al día.
- **Claude, cuando haya fecha o respuesta:** acta de la Revisión 2, Gantt, app y presentación. El domingo, el informe y el documento madre (tarea automática).

## 2026-11-22 (domingo) · Deberes de Requerimientos, borrador 4 y envío a la tutora

### Qué pasó (Víctor, con Claude)
- **Encuesta Kano (Deber 1 de IR, clase):**
  - el PDF que mandó Diego en la mañana era una **simulación**: tenía fechas del 25 y el 26-nov y una página que decía "simulación", así que no se usó;
  - se armó un Google Forms con un script de Apps Script y respondieron **7 personas reales, ninguna de Torvesa**;
  - resultado: 6 de 10 Indiferente; RF-01 y RF-03 De rendimiento; RF-04 De deleite; RF-06 Básico.
- **Deber 1 entregado** por Víctor en el AVAC. Ese día se hicieron cuatro cambios:
  - MoSCoW con solo 4 Must (23 %);
  - prioridad final de 4 altas, 5 medias y 1 baja;
  - todo el documento en vertical;
  - sin fechas de las respuestas.
- **Skill nueva `voz-victor`:** reglas de la forma de escribir de Víctor, medida en sus libros, más el revisor `revisar_voz.py`.
- **Deber 2, parte de Víctor:** se pasó a Diego para la verificación cruzada, la validación con un stakeholder y sus propias historias. Cierra hoy a las 23:59. Si el recorrido con Torvesa no alcanza por el feriado, se pide una prórroga al profe.
- **Borrador 4 de la tesis** (`06_Capitulos/2026-11-22_Tesis_Borrador4_v0.1`, 77 páginas):
  - redacción revisada;
  - priorización y backlog en el Cap. IV;
  - DEC-24 tomada;
  - validación prevista desde el 30-nov.
  - Detalle en `06_Capitulos/2026-11-22_Cambios_Borrador4.md`.
- **Presentación de la Revisión 2 v0.3** (`08_Reuniones_Tutora/2026-11-22_Revision2_Presentacion_v0.3.pdf`, 13 diapositivas, estilo de la skill `diapositivas-pdf`):
  - resumen ejecutivo al inicio;
  - priorización y backlog;
  - cronograma nuevo;
  - 7 decisiones.
- **Correo a la tutora** en borrador (`00_Inbox/2026-11-22_Correo_Tutora_Avances_BORRADOR.md`):
  - pide reunirse el **lunes 23 y el miércoles 25** y que revise el borrador **hasta el miércoles 25**;
  - lleva un cuadro con 9 dudas (DEC-18 a DEC-23, DEC-25 nueva, carta de respaldo y forma de devolver las observaciones).
- **Mensaje a Diego** en borrador (`00_Inbox/2026-11-22_Mensaje_a_Diego_BORRADOR.md`): el Deber 2, el reenvío del correo y lo que hay que pedirle a Torvesa.
- **Carpeta en el Escritorio** `TESIS - ENVIO TUTORA 23-nov`: borrador 4 (PDF y Word), presentación, correo (txt y html) y nota para Diego.

### Decisión nueva para la tutora
- **DEC-25:** si se cita el Kano exploratorio (7 personas fuera de Torvesa) como antecedente o se deja fuera por la DEC-21.

### Pendiente
- **Víctor:**
  - enviar el correo a la tutora y el mensaje a Diego;
  - verificar las historias de Diego;
  - unir los dos informes del Deber 2 y subirlos.
- **Diego:**
  - verificar las historias de Víctor;
  - hacer el recorrido con una persona de Torvesa;
  - pedirle a Torvesa los datos y la autorización.
- **Claude, cuando haya respuesta de la tutora:** acta, capítulo III según la DEC-21 y Gantt.

### 22-nov, noche: claridad de la tesis, Excel, repositorios y manual
- **Borrador 4 v0.2 (83 páginas):**
  - cada sigla, código y término se explica en su primer uso;
  - al inicio van el control de versiones, la lista de 37 siglas y códigos y el glosario de 17 términos;
  - en la bóveda queda `06_Capitulos/CONTROL_VERSIONES_TESIS.md`.
- **Excel:** la revisión está en `06_Capitulos/Modelo_Negocio/2026-11-22_Revision_Excel_y_Tablero_v0.1.md`. Ningún libro tiene errores de cálculo, pero hay incoherencias:
  - el estudio de costos v0.3 contradice al modelo v0.2;
  - **el "6 % de datos reales de Torvesa" es en realidad 0 datos de Torvesa** (el único "dato" es un promedio del sector);
  - el precio Premium se lleva el 30,8 % del beneficio de Torvesa, sobre el límite del 25 %;
  - la firma electrónica se cuenta dos veces.
  - **Tablero nuevo:** `2026-11-22_Tablero_Costos_v0.1.xlsx` (plan × escenario, 12 tarjetas, 4 gráficos, Datos con origen celda por celda).
- **Repositorios:** se analizaron 9 (solo lectura). El informe está en `11_Planificacion/2026-11-22_Informe_Repositorios_v0.1.md`, con 12 propuestas y 60 reglas.
  - **Se recomienda no adoptar agent-reach** (sin fuentes académicas, copia cookies) **ni los hooks de everything-claude-code** (bloquean los .md).
- **Manual de implementación v1.0** (`11_Planificacion/2026-11-22_Manual_Implementacion_v1.0.pdf`, 23 páginas): 13 secciones, plan de 12 mejoras y anexos.
- **Ninguna propuesta se aplicó:** la infraestructura sigue congelada hasta que Víctor elija.

### 22-nov, cierre: manual aplicado
- Víctor aprobó aplicar el manual y 10 de las 12 mejoras quedaron hechas. El detalle está en `11_Planificacion/2026-11-22_Implementacion_Manual.md`.
- **Skills nuevas:** `diseno-paginas` (con el DESIGN.md único) y `tablero-excel`.
- **Skills ampliadas:** `voz-victor`, con los rasgos de 2.ª generación y el revisor nuevo, y `diapositivas-pdf`, con las reglas de gráficos.
- **IA_DIEGO.md §8:** seguridad, revisión de código, atajos, formulario y el plan de Strix, que está preparado pero no se ejecutó.
- **Documentos actualizados:** `MANUAL_TESIS.md` (regla de claridad) y `CLAUDE.md` (sección "Skills y método de trabajo").
- **Repositorios de referencia:** quedaron en `F:\IA\repos_referencia\`, solo para leer.
- **Manual v1.1:** lleva la columna Estado.

## 2026-11-23 (lunes, madrugada) · Diego, Excel v0.3 y repo
- **Deber 1 de Diego:** comparado con el de Víctor en `07_Flujos_Diseno/2026-11-23_Comparacion_Deber1_Victor_Diego.md`.
  - Coinciden los datos de Kano.
  - Diego tiene 4 errores: APA 2026a/b/c, fechas viejas, códigos OBJ/NEC/CON sin explicar y "23 requisitos".
  - Diferencias para decidir: Must 4 contra 6, 130 h contra 108 h y dos listas de 12 puntos distintas.
- **Mensaje a Diego** en `00_Inbox/2026-11-23_Mensaje_a_Diego_BORRADOR.md`: correcciones, guía del Deber 2, PR, Strix y Torvesa.
- **Excel v0.3:** precio Premium 270, VAN 380, TIR 24,6 % y 4,5 % de datos propios de Torvesa (el censo).
- **Repo de Diego:**
  - PR #1 en borrador hacia `rq18-consentimiento`;
  - **hay claves antiguas en el historial de la landing:** Diego tiene que confirmar o rotar;
  - la seguridad tiene 5 fallas comprobadas, todas en `docs/TAREAS_DIEGO.md`.
- **Skill `investigacion-web`** creada.

### 23-nov, mañana: paquete final para la tutora
- **Borrador 4 v0.3** (`06_Capitulos/2026-11-23_Tesis_Borrador4_v0.3`, 84 páginas):
  - capítulo IV v0.7 y capítulos V–VI v0.6 con las cifras del Excel v0.3 (Premium 270, VAN 380, TIR 25 %, B/C 1,02, VAN Torvesa 13.755, inversión 2.235, matriz con la hora a 9,26);
  - dice que solo 1 de 22 datos es propio de Torvesa y que el Premium se lleva el 30,3 % del beneficio, sobre el límite de 25 %.
- **Presentación v0.4** (`08_Reuniones_Tutora/2026-11-23_Revision2_Presentacion_v0.4.pdf`): mismas cifras y fechas nuevas.
- **Correo** (`00_Inbox/2026-11-23_Correo_Tutora_Avances_BORRADOR.md`), que reemplaza al del 22-nov:
  - reunión el miércoles 25 o el viernes 27 (el lunes 23 ya pasó);
  - DEC-21 en esa reunión y revisión completa hasta el lunes 30;
  - párrafo sobre los mapas AS-IS y TO-BE y el cuadro de 9 dudas en lenguaje simple.
- **Escritorio:** `TESIS\01_Correo_tutora_23-nov (listo para enviar)`, con los 3 adjuntos y el correo en HTML y TXT.
- **Pendiente de Victor:** enviar el correo desde el Outlook de la UPS, con Diego en copia, y borrar el borrador viejo del 22-nov.

### 23-nov, tarde: material para presentar y Escritorio ordenado
- **Tablero para presentar v1.0** (`06_Capitulos/Modelo_Negocio/2026-11-23_Tablero_Presentacion_v1.0.xlsx`, 48 KB, y su PDF de 11 páginas):
  - 7 hojas: Inicio, Finanzas, Metricas, Herramientas, Avance, Datos y origen, y Glosario;
  - solo valores copiados del modelo v0.3, de la matriz v0.3 y de los capítulos, con origen celda por celda;
  - la nota para la IA es `2026-11-23_Tablero_Presentacion_v1.0_nota.md`.
- **Flujo de aprendizaje v0.1** (`08_Reuniones_Tutora/2026-11-23_Flujo_Aprendizaje_Avance_v0.1.pdf`): 11 diapositivas en 6 pasos, con un guion de 1 página.
- **Presentación v0.4 corregida** (sin cambiar de versión, porque no se había enviado): la diapositiva 13 y el cronograma ya dicen las fechas nuevas, y la portada dice "Victor" sin tilde.
- **Escritorio:**
  - quedaron solo `TESIS` y `COMPRAS - CRISFE`;
  - la lista de movimientos está en `Escritorio\TESIS\LEEME_movimientos_23-nov.md`;
  - la carpeta para presentar es `TESIS\00_PARA PRESENTAR - directora y tutora`, y su copia para la laptop está en `OneDrive\TESIS - para presentar 23-nov`.
- **Queda como FALTA:**
  - las líneas base de M1 y M3, que dependen de las fechas y horas que entregue Torvesa;
  - el estado de las tareas en `Cronograma_Tesis.xlsx`, sin actualizar desde el sprint 3.

## 2026-11-27 (viernes) · Puesta al día después de dos semanas
- **Estado:** del 24 al 27-nov no hubo trabajo de tesis. La tutora no respondió el correo del 23-nov y la reunión del 25 o 27 no se hizo. Tampoco hay autorización ni datos de Torvesa.
- **Replan hasta el 4-ene** (`11_Planificacion/2026-11-27_Replan_Cierre_4ene_v0.1.md`), con tres escenarios:
  - **A:** DEC-21 aceptada hasta el viernes 4-dic. La validación arranca el 9-dic y dura 2 semanas, hasta el 22-dic.
  - **B:** respuesta del 7 al 11-dic. La validación es de 1 semana desde el 14-dic.
  - **C:** sin respuesta. Se valida con CP-01 a CP-04 y con los documentos de Torvesa, y se declara como limitación.
  - **Cortes:** el viernes 4-dic y el viernes 11-dic. El borrador 5 va a la tutora el 18-dic y la entrega es el lunes 4-ene.
- **Capítulo III v0.7** (`06_Capitulos/2026-11-27_Cap3_Metodologia_v0.7.md`):
  - aplica la propuesta de DEC-21, 22 y 23: enfoque cuantitativo, la solicitud de cotización como unidad de análisis y M6 con evaluación heurística (CP-04);
  - trae una tabla por cada meta, de M1 a M6;
  - deja 30 marcadores, 13 de ellos DECIDIR-TUTORA.
- **Pedido de datos a Torvesa** (`05_Datos_Campo/2026-11-27_Pedido_Datos_Torvesa_v0.1.md`): 15 columnas sin datos personales, del 1-sep al 29-nov, con un mensaje corto para que Diego lo envíe.
- **Auditoría de citas del borrador 4** (`06_Capitulos/2026-11-27_Auditoria_Citas_Borrador4_v0.1.md`):
  - hay 90 obras citadas: 75 verificadas, 5 con solo resumen y 10 sin ficha;
  - 9 de ellas se citan como si estuvieran verificadas, entre ellas Oldroyd en el Cap. I;
  - hay 11 obras citadas que no están en la lista de referencias y 6 contradicciones de fondo, como el aporte patronal 12,15 % contra 11,15 % y la tasa de 15 % con una prima de 17,18 %.
- **Mensajes nuevos (borradores):**
  - seguimiento a la tutora, en versión corta para WhatsApp y larga por correo: `00_Inbox/2026-11-27_Mensaje_Tutora_Seguimiento_BORRADOR.md`;
  - mensaje a Diego, con 5 confirmaciones: `00_Inbox/2026-11-27_Mensaje_a_Diego_BORRADOR.md`.

### Pendiente
- **Victor:**
  - enviar los dos mensajes;
  - decidir qué cuenta como «primera respuesta» (la hora en que alguien pulsa «Tomar» o la del primer mensaje al cliente);
  - aprobar las 20 alteraciones de CP-03;
  - bajar los PDF de Oldroyd, Rodriguez 2025 (Emerald) y Rodriguez y Boyer.
- **Diego:**
  - enviar a Torvesa el pedido de datos y la autorización;
  - confirmar las claves y el PR #1.
- **Claude:**
  - pasar las correcciones de la auditoría a los capítulos (v0.x nuevas);
  - alinear los caps. I, IV y V con el cap. III v0.7 cuando la tutora responda;
  - actualizar el anexo 5 al modelo v0.3.

## 2026-12-08 (martes) · Paquete para la reunión virtual con la tutora
- **Contexto:** la tutora no pudo reunirse en persona. Victor intenta hoy una reunión por Teams o Zoom. Ya pasó el corte del viernes 4-dic del replan sin respuesta: la validación completa de 2 semanas ya no cabe. Queda el **escenario B** (visto bueno y autorización de Torvesa hasta el **viernes 11-dic** → validación corta del 14 al 18-dic) o el **C** (solo casos de prueba, declarado como limitación).
- **Lo que pasó del 28-nov al 7-dic** (ya en git): proyecto final de IR (SRS v0.2 con 32 requisitos, entregado el 1-dic) y prototipo de Diego del 6 y 7-dic: 27 de 32 requisitos funcionan en la prueba de concepto, con datos ficticios (`00_Inbox/2026-12-07_reporte_Diego_prototipo.md`).
- **Capítulo IV v0.8** (`06_Capitulos/2026-12-08_Cap4_Desarrollo_Tecnico_v0.8.md`): aplica la sección 3 del reporte de Diego (Tabla 10 nueva, párrafo previo, componentes, Tablas 11, 12 y 17, nota de la Figura 7). Los cambios del 23-nov quedan aceptados y los del 8-dic van entre `{+ +}`. Aún no lleva las correcciones de la auditoría de citas ni la alineación con el Cap. III v0.7.
- **Presentación v0.5** para compartir pantalla: `08_Reuniones_Tutora/2026-12-08_Revision2_Presentacion_v0.5.pdf` (fuente HTML en `08_Reuniones_Tutora/fuentes_presentacion/`).
- **Mensaje a la tutora** (WhatsApp y correo, borrador): `00_Inbox/2026-12-08_Mensaje_Tutora_Reunion_Virtual_BORRADOR.md`. Reemplaza al del 27-nov.
- **El borrador 4 v0.3 sigue siendo el documento base** para la tutora. El borrador 5 sale el 18-dic, como en el replan.

### Pendiente
- **Victor:** enviar el WhatsApp hoy; si no hay respuesta el miércoles 9, el correo largo con la presentación v0.5; confirmar si se enviaron el correo del 23-nov y el seguimiento del 27-nov; decidir la Tabla 17 (nivel del riesgo del servidor) y si la limitación de la PC encendida va en el Cap. V.
- **Diego:** confirmar si Torvesa recibió el pedido de datos y la autorización; decidir con Victor el plan de Railway antes de que se apague; confirmar las horas del 6 y 7-dic.
- **Claude:** acta de la reunión en cuanto se haga; Cap. III final según la DEC-21; correcciones de la auditoría de citas; borrador 5 para el 18-dic.

## 2026-12-10 (jueves) · Oficina de agentes y reunión con la tutora a las 10:30
- **Pedido de Victor:** la tutora no pudo antes y la reunión quedó para hoy a las 10:30 (Teams, falta el enlace). Se le presenta una idea nueva para que diga qué va y qué no: un panel interno con agentes separados por tarea, con estética de oficina de 8 bits, aparte de la página pública.
- **Hecho:** presentación v0.6 (`08_Reuniones_Tutora/2026-12-10_Reunion_Tutora_Presentacion_v0.6.pdf`), documento para Diego (`07_Flujos_Diseno/2026-12-10_Oficina_Agentes_v0.2.md` y `2026-12-10_Oficina_Agentes_Para_Diego_v0.2.pdf`) y mensaje (`00_Inbox/2026-12-10_Mensaje_a_Diego_BORRADOR.md`).
- **Hallazgo:** la API en Railway respondió 404 «Application not found» el 10-dic a las 9:35; el formulario público sigue en línea, pero no puede guardar solicitudes.
- **Referentes revisados:** lucastoneatto.com/oficina-de-agentes, Claw3D (MIT), agentiabox.com y Pixel Agents (MIT). Los 3 TikTok se vieron en Chrome (imagen y descripción, sin audio).
- **Propuesto, sin aprobar:** SC-07, RQ-33 a RQ-38 y CP-05. Facturas y Órdenes de compra chocan con el alcance de la SRS v0.2 (§1.2).

### Pendiente
- **Tutora:** las 5 preguntas de la presentación; la primera es si va la oficina y la urgente sigue siendo la DEC-21 (hasta el viernes 11).
- **Diego:** reactivar Railway y respaldar la base.
- **Claude:** acta de la reunión y, según la respuesta, SRS v0.3 y Cap. IV v0.9.

### 10-dic, tarde · Reunión con la tutora y borrador 5
- **Reunión hecha (Teams, unos 20 min).** Acta: `08_Reuniones_Tutora/2026-12-10_Acta_Revision2.md`.
- **Borrador 5 v0.1** (`06_Capitulos/2026-12-10_Tesis_Borrador5_v0.1`): introducción de una hoja, capítulos I y II rehechos, zonas de tolerancia, agentes, entrevistas exploratorias y prototipo al 7-dic. Sin marcas amarillas.
- **Para el campo:** encuesta I4 y pedido de autorización en `04_Instrumentos/2026-12-10_*`.
- **Pendiente:** que Victor lo revise y lo envíe, firma de Torvesa, encuesta y pruebas.

### 10-dic, tarde · Borrador 5 v0.2 y paquete para Torvesa
- **Borrador 5 v0.2:** el índice empieza en el resumen y usa una sola letra, los índices de tablas y figuras pasan a los anexos 11 y 12, y entra la encuesta Kano (7 personas) como Tabla 2.
- **Paquete para Torvesa** (`04_Instrumentos/2026-12-10_Paquete_Torvesa/`): carta, 3 encuestas, ficha de datos, constancia y mensaje para Diego. Reemplaza a la carta y la encuesta I4 v0.1.

### 10-dic, noche · Borrador 5 v0.3
- Segunda reunión con la tutora: cambios en el acta. **Borrador 5 v0.3** (66 páginas) listo para que Victor lo envíe hoy; se arma con `armar_borrador5.py` y `ajustes_v03.py`.
- Sin FODA ni textos pendientes; entra "Validación de la propuesta por usuarios" (Tabla 11) y "Resultados de las pruebas realizadas" (Tabla 19).

## 2026-12-18 (viernes) · Puesta al día y borrador 5 v0.4
- **Contexto:** del 11 al 17-dic no hay trabajo registrado en la bóveda (solo el informe automático del 13-dic). Según Victor, **el borrador 5 v0.3 no se envió a la tutora** y Diego avanzó la oficina, pero no hay reporte. En Gmail no hay nada de la tutora ni de Diego desde el 9-dic, y la app no tiene marcas nuevas desde el 27-nov.
- **Decidido por Victor:** los agentes llevan los nombres de Diego (Rita, Bruno, Hugo, Sara, Iván, Celia, Lía y Tomás).
- **Borrador 5 v0.4** (`06_Capitulos/2026-12-18_Tesis_Borrador5_v0.4`, 67 páginas): agentes con nombres, candados, Figura 12 (flujo), RQ-33 a RQ-37 propuestos, CP-05 con metas fijadas antes, «24 que llegaron a 32 requisitos» en las conclusiones y la fecha de la medición. Se arma con `ajustes_v04.py` y `exportar_v04.ps1` sobre la v0.3, que no se tocó. Texto nuevo revisado con `revisar_voz.py` (OK).
- **Citas del borrador 5:** las 62 obras citadas tienen referencia y no queda ninguna de las 9 sin verificar de la auditoría del 27-nov.
- **Hecho también:** flujos de la oficina (`07_Flujos_Diseno/2026-12-18_Flujos_Oficina_Agentes_v0.1.md`), mensaje a la tutora y mensaje a Diego (`00_Inbox/2026-12-18_*_BORRADOR.md`), replan v0.2 (`11_Planificacion/2026-12-18_Replan_Cierre_4ene_v0.2.md`).
- **Error corregido en el camino:** `exportar_borrador5.ps1` vacía el documento si no encuentra las marcas `@@TABLAS@@`. Para la v0.3 en adelante se usa `exportar_v04.ps1`.

### Pendiente
- **Victor:** revisar las p. 36 a 38 de la v0.4 y enviarla hoy con el correo; enviar el mensaje a Diego; confirmar las metas de la CP-05.
- **Diego:** responder lo de Torvesa (firma, encuestas, usuario); reporte de lo nuevo de la oficina y horas; Railway; CP-05 oficial; casos de prueba el 22 o 23-dic.
- **Tutora:** visto bueno a medir con semana corta y encuestas (pregunta a del correo).
- **Claude:** borrador 6 del 29 al 30-dic con los resultados reales.

## 2026-12-21 (lunes) · Kit de Diego y borrador 5 v0.5 para la tutora
- **Kit de Diego** (`07_Flujos_Diseno/2026-12-21_Kit_Diego/`, commit 30c82b2): reglas R1 a R12 obligatorias para su IA (CLAUDE.md, hooks y plantilla de PR en `para_repos/`), estado técnico y rutas, guía visual, manual de uso de Slack y la oficina (PDF de 12 páginas), protocolo de pruebas con usuarios, CP-05 v2 y método de estudio. También: flujos v0.2, guía de defensa técnica (52 preguntas), análisis de los TikTok y pitch de 3 minutos.
- **Enviado a Diego** por correo, con el zip `Desktop\TESIS\2026-12-21_Kit_Diego_completo.zip` (Victor lo envió).
- **Preguntas ciegas de la CP-05:** solo en `Desktop\TESIS\2026-12-21_CP-05_preguntas_ciegas_NO_COMPARTIR.md`. No van a git ni a Diego antes de la corrida.
- **Borrador 5 v0.5** (`06_Capitulos/2026-12-21_Tesis_Borrador5_v0.5`, 67 páginas; `ajustes_v05.py` sobre la v0.4, commit 69971a1):
  - la tesis ya no da por hecha la validación de dos semanas en Torvesa;
  - la evaluación queda como casos de prueba, prueba de uso con 6 a 8 personas (22 al 28-dic) y el protocolo de la validación listo para cuando Torvesa autorice; el OE4 se reescribe (propuesta a la tutora);
  - «servidor propio» pasa a servidor en la nube (Railway); los riesgos de Railway caído y de la autorización de Torvesa quedan como ocurridos; el OE5 nombra el manual de uso.
- **Tutora:** hoy habló con Victor y Diego. Esta semana está llena: revisa el fin de semana y hay **reunión el sábado 26-dic** (hora por confirmar). Correo armado en el Outlook de la U con el PDF y el Word de la v0.5 (borrador guardado; lo envía Victor). Le deja dos temas para el sábado: el cambio del OE4 y si se mantiene el 4-ene.

### Pendiente
- **Victor:** enviar el correo a la tutora desde el Outlook de la U; confirmar la hora del sábado; decisiones abiertas (una interfaz por rol, protocolo con compañeros de fuera de Torvesa, ejemplos del manual, preguntas ciegas de la CP-05); ensayar el pitch.
- **Diego:** llamada de 30 min para alinear; instalar las reglas del kit; Railway y rotación de la clave vieja; casos de prueba y prueba de uso desde el 23-dic.
- **Claude:** preparar la reunión del sábado (lo que la tutora marque); borrador 6 el 29 y 30-dic con resultados reales, la oficina como centro, la Figura 12 con Devolver y los huecos H1 a H13.

## 2026-12-23 (miércoles) · Tesis de referencia, borrador 5 v0.6 y panel de Victor
- **Tesis de referencia:** 79 medidas (39 PUCE, 37 UPS, 3 UIDE); 47 llegan al 65 % de parecido. Documento maestro en `02_Fuentes/Tesis_Referencia/`; los PDF están en `F:\IA\tesis_referencia\pdf` (fuera de git). USFQ y UDLA no abrieron. Skill nueva: `tesis-ups`. Zotero no hace falta.
- **Borrador 5 v0.6** (`06_Capitulos/2026-12-23_Tesis_Borrador5_v0.6`, 68 páginas; `ajustes_v06.py` sobre la v0.5, que no se tocó): separa lo hecho de lo que depende de Torvesa, declara que M1 y M3 no tienen línea base, responde las PO1 a PO4 y suma el Anexo 13 (manual). Guía de 2 páginas para el tutor privado.
- **Hallazgo:** la Resolución 0398-028-2026-10-12 aprobó el tema como «**Desarrollo** de un sistema de automatización para la gestión comercial en la Constructora Torvesa **de la ciudad de Quito**». La tesis dice «Diseño…». Falta decidir.
- **Panel de Victor** (artefacto privado Mg9eu5kL8zaeCCiC7VhoPV): tareas, fechas y contexto de las dos bóvedas.

### Pendiente
- **Victor:** título, hora del sábado 26, qué correos van a la papelera, confirmar con Diego si se aplicó algún instrumento en Torvesa.
- **Victor y Diego:** CP-01 a CP-03, CP-05 oficial y prueba de uso, hasta el 28-dic.
- **Claude:** juntar los anexos; borrador 6 con tabla de cumplimiento de objetivos.

### Segunda parte del 23-dic
- **Diez tesis de la PUCE** que bajó Victor: leídas y medidas (total 89). Documento maestro v0.2 y tres fichas nuevas (Avila Lita, Gallardo, Saravia).
- **Borrador 5 v0.7** (70 páginas): título aprobado, objetivo general con «Desarrollar», trabajos de titulación cercanos, Tabla 22 de cumplimiento de objetivos, límites del registro, regla para datos faltantes y menos puntos y coma. La v0.6 no se tocó.
- **Diego:** documento de mejoras (cinco ajustes antes del 28, trabajo futuro, respuestas y orden de unión). Pruebas corridas en una copia limpia: API completa y cinco de seis de la prueba de concepto; la del panel se detiene por falta de datos.
- **Anexo 7** en borrador y guía v0.2 para el tutor privado.
- **Panel de Victor** rehecho con marca propia, agenda del calendario, gastos, pagos, hábitos, metas, skills y guías.

### Tercera parte del 23-dic
- **Informe para Diego v0.2** (seis páginas): lo hecho, lo que falta, cinco ajustes y cinco casos de prueba con ejemplo. Va con una hoja de Excel para anotar resultados. El correo quedó en borrador con los dos adjuntos; lo envía Victor.
- **Hoja de marcos y modelos v0.1** para el tutor privado, con la página de cada uno en la v0.7 y cuatro preguntas.
- **Escritorio ordenado** sin borrar nada; el mapa de antes y ahora quedó en la carpeta TESIS del Escritorio.
- Falta: respuesta de Diego, hora del sábado 26 con la tutora y saber si Torvesa firmó o llenó algún instrumento.

### Cuarta parte del 23-dic
- **Tesis de la PUCE (Avila Lita) leída completa** a pedido de Victor. Decisión: sin código en el cuerpo; sí cuadro de recursos, casos de uso principales, permisos por rol y capturas con una razón. Detalle en `06_Capitulos/2026-12-23_Comparacion_Tesis_PUCE_v0.1`.
- **Borrador 5 v0.8** (73 páginas): Tablas 5, 6 y 11 nuevas, Figura 11 actualizada, Figuras 13 y 14 nuevas, trazabilidad al Anexo 2, Anexo 14 de evidencias y numeración revisada. La v0.7 no se tocó.
- **Hallazgo:** la tesis decía que cualquiera atiende al cliente de otro asesor, y el prototipo solo deja a la gerencia consultarlo o reasignarlo. Se corrigió el texto. La CP-02 se corre con cuenta de gerencia o reasignando antes.
- **Skill `tesis-ups`:** guía nueva de evidencias y tres revisiones automáticas más.
- Victor envió el correo a Diego.
- Falta: armar el Anexo 14 con los resultados y preguntar a la tutora si la Tabla 4 (requisitos) pasa a un anexo, porque pidió un documento más corto.

### Quinta parte del 23-dic
- **Borrador 5 v0.9** (74 páginas; 45 de 512 párrafos nuevos o distintos; `ajustes_v09.py` sobre la v0.8, que no se tocó). Mismos títulos y números de tablas y figuras. Explica por qué el Premium da VAN positivo en los tres escenarios (cambia el precio), dice qué falta construir (RQ-03, RQ-14 y RQ-19), pasa la CP-05 al ensayo 4 y deja 30 colaboradores y 33 clientes como cifras por confirmar. Resumen en `06_Capitulos/2026-12-23_Cambios_v0.8_a_v0.9_v0.1`.
- **Tutor privado:** guía v0.4 y marcos v0.3 con las páginas de la v0.9. Lo anterior quedó en la subcarpeta `anterior_v0.8` del Escritorio.
- **Servidor de Railway:** sigue caído (404 el 23-dic).
- **Falta:** confirmar con la gerencia los 30 y 33; casos de prueba y prueba de uso hasta el 28; preguntar a la tutora por la Tabla 4.

### Sexta parte del 23-dic
- **Borrador 5 v0.10** (75 páginas, sobre la v0.9): costos fijos USD 186,51 y variables 36,74 al mes en Premium, punto de equilibrio en unos USD 216 de ingresos y Tabla 19 con el costo por empresa de 1 a 20 clientes. Cifras del modelo v0.3, sin supuestos nuevos. Las tablas 19 a 24 pasan a 20 a 25.
- **Tesis de negocios:** conteo automático en 20 (14 comparables). VAN y TIR en 14, punto de equilibrio en 11, economías de escala en 2 y sin cálculo. Detalle en `06_Capitulos/2026-12-23_Costos_en_Tesis_de_Negocios_y_v0.10_v0.1`.
- **Oficina en la PC (prueba):** `F:\IA\oficina_local`. Los agentes leen la bóveda sin poder cambiarla y no ven los datos de campo.
- **Tutor privado:** su carpeta sigue con la v0.9 y sus hojas; pasa a la v0.10 cuando Victor la apruebe.

### Séptima parte del 23-dic
- **Borrador 5 v0.11** (79 páginas): fórmulas de VAN, TIR, B/C y recuperación con los valores reemplazados, flujo de caja (Tabla 19) y comparación con contratar solo Claude (Tabla 17). Detalle en `06_Capitulos/2026-12-23_Cambios_v0.10_a_v0.11_v0.1.md`.
- **Oficina Vash:** `F:\IA\oficina_vash`, con su bóveda `F:\Obsidian\Oficina_Vash`, botón en el Escritorio, balance a las 20:00 y skill `oficina-vash`. Reemplaza a la prueba `oficina_local`. Es de Victor, no es parte del prototipo de la tesis.
- **Falta:** que Victor lea la v0.11 y apruebe pasarla al tutor privado.

### Octava parte del 23-dic
- **Oficina Vash, fase 3:** 29 puestos en 10 áreas con políticas y procesos, reuniones con tope, varias tareas en un pedido, filtro legal, diario por persona y puente de solo lectura con la tesis. Sigue siendo de Victor y no es parte del prototipo.
- **Primera revisión de la v0.11 hecha por la oficina** (8 hallazgos en los capítulos III a V, casos de prueba y coherencia de cifras). Está en `F:\Obsidian\Oficina_Vash\Entregas` (05 a 08). No se cambió el documento. Lo que conviene corregir antes del 26-dic:
  - Cap. III cuenta como hecho un trabajo de campo que aún no se hace.
  - Tabla 10: las filas suman 26 requisitos y la nota dice 27 (falta RQ-01). Comprobado.
  - Nota de la Tabla 22: dice que la forma de medir «se acordó con la tutora», y el cambio a casos de prueba está por consultarse. Comprobado en el texto.
  - TO-BE: dice que el sistema designa al responsable; la Tabla 7 dice que alguien pulsa «Tomar».
  - OE2 anuncia VAN y TIR para Torvesa; solo está el VAN.
  - Las cifras financieras coinciden en todas las partes.
- **Falta:** que Victor diga cuáles entran, para armar la v0.12.

### Novena parte del 23-dic (cierre)
- **Oficina Vash, fases 6 y 7:** conversación con cada persona para corregirla, archivos adjuntos, transcripción de audio y video en la PC, memoria de cada jefatura con el trabajo de sus contratados, y pase a otra persona cuando el pedido no es de su oficio. Sigue siendo de Victor y no es parte del prototipo.
- **Prueba con las 29 personas:** 27 tareas en 5 lotes, un trabajo en equipo y una reunión. Hay 23 encargos por aprobar; ninguno se aprobó.
- **Lo que toca a la tesis:**
  - Encargo 17, bloques del 24 al 26-dic: falta un espacio para redactar el cambio del OE4 que se lleva a la tutora.
  - Encargo 40, preguntas del tribunal: el borrador del Anexo 7 no nombra a la oficina de agentes. Victor decide si se declara.
- **Sin probar en la oficina:** niveles «A fondo» y «Máximo» con trabajo real, reunión larga con varias voces, PDF escaneado, PowerPoint y fotos HEIC. Las dos guías en PDF no explican todavía el chat ni los archivos.
- **Para seguir el 24-dic:** 1) decidir qué hallazgos de la octava parte entran y armar la v0.12; 2) aprobar o devolver los encargos 17 y 40; 3) redactar el cambio del OE4; 4) confirmar la hora del sábado 26 con la tutora.

## 2026-12-24 (jueves) · Revisión de lo de Diego, borrador 5 v0.12 y encargo del 25 al 28
- **Repositorios de Diego:** revisados en copia limpia. API 14 de 14 pruebas; prueba de concepto 5 de 6 (la del panel pide SOL-0004, que solo está en su PC). Nueve PR abiertos sin conflictos. Railway sigue en 404. Lo último de código es del 23-dic; hoy subió la guía para Victor.
- **CP-05:** el código congelado (`b0db67c`) es la última versión de `kit-cp05`. No se toca hasta la corrida.
- **Borrador 5 v0.12** (81 páginas): estado de resultados (Tabla 19), sensibilidad con precio fijo (Tabla 22), TIR de Torvesa, cómo clasifica Iván y cuatro correcciones de coherencia. Las tablas llegan a la 29. Detalle en `06_Capitulos/2026-12-24_Cambios_v0.11_a_v0.12_v0.1.md`.
- **Hallazgo financiero:** el VAN del Premium llega a cero con 9 horas de mantenimiento al mes en lugar de 7, o con un precio de USD 252.
- **Oficinas:** se comparó la Oficina Vash con la de la tesis. No se suman agentes; tres funciones y RQ-03 quedan para después de la CP-05 (`07_Flujos_Diseno/2026-12-24_Comparacion_Oficinas_y_Modulos_v0.1`).
- **Clase de UX:** evaluación heurística de Onerom lista (en el Escritorio, no va en la bóveda).

### Pendiente
- **Victor:** mandar el encargo a Diego, contestar sus siete preguntas, escribir las 10 preguntas de la CP-05, sus partes de los casos 1 y 2, leer la v0.12.
- **Diego:** foto de la carta firmada del 29-sep. Si es válida, hay que corregir en la tesis la frase de que no hay constancia de la autorización.
- **Decidir:** si el repositorio de la tesis pasa a privado; hoy es público.

## 2026-12-27 (domingo) · Borrador 5 v0.13 y carpeta para el tutor privado
- **Tutora:** la reunión del 26 no se hizo. Posible hoy, sin confirmar.
- **Diego:** no hay nada nuevo en los repositorios desde el 23-dic ni en la bóveda desde el 24. Ningún resultado de los casos está subido. Railway en 404.
- **Borrador 5 v0.13** (81 páginas, `ajustes_v13.py` sobre la v0.12): por qué la tasa es 15 %, fórmula del punto de equilibrio, estado al 27-dic y cifras por confirmar en el capítulo I.
- **Carta de Torvesa:** está en el diseño aprobado del 29-sep y cubre encuestas, entrevistas, pruebas y uso académico de los datos. La copia de la bóveda no tiene firma. La tesis ya no dice que "no hay constancia": dice que falta acordar la fecha y recibir los datos. Falta ver la foto firmada.
- **Modelo financiero v0.4:** suma la hoja 11 Sensibilidad con fórmulas. Mismas cifras, probado en las seis combinaciones de escenario y plan.
- **Similitud local** (no es Turnitin): 5,5 % con seis palabras seguidas, casi todo del diseño aprobado. La UPS tiene Turnitin en el AVAC, hay que pedírselo a la tutora.
- **Tutor privado:** carpeta `Desktop\TESIS\01_Para el tutor privado\2026-12-27_Para_tutor_privado` con la v0.13. El envío lo hace Victor, hasta el martes 29.
- **Anexo 7 v0.2:** suma a Gemini, que hizo la Figura 2 y no estaba declarado.

### Pendiente
- **Victor:** siete respuestas a Diego, 10 preguntas de la CP-05, sus partes de los casos 1 y 2, personas para el caso 5; decidir si la revisión con agentes se declara en el Anexo 7.
- **Diego:** foto de la carta, casos 2 y 3, solicitud D, CP-05, horas.
- **Claude:** capítulo V con resultados, anexos, certificados y versión final (plan en `11_Planificacion/2026-12-27_Similitud_Pendientes_y_Plan_v0.1`).

### Segunda parte del 27-dic
- **Borrador 5 v0.14** (82 páginas, `ajustes_v14.py`): dos proveedores de Ecuador en la Tabla 17 (Blue Nova 7.364 y NM Tech Studio 19.000 a tres años), hora de mercado, valor de una obra frente al INEC, Figura 13 con el recorrido de los datos (la 13 y la 14 pasan a 14 y 15) y el límite de protección de datos. Las cifras del modelo no cambian.
- **Prueba de datos (ficticios) en la versión de Diego:** una dirección o el nombre de otra persona en la descripción llegan a la IA, y un contacto borrado a mano vuelve a crearse. Corrección probada en una copia; entra después de la CP-05.
- **Oficina de Diego:** parche con pestañas Estado y Conexiones, vistas previas, notas, modo oscuro y claro, y 3 clics como máximo. Está en `Desktop\TESIS\02_Para_Diego\2026-12-27_Kit_Diego_v0.2`. **No se sube aquí:** es código de un repositorio privado.
- **IA y similitud en páginas externas:** Scribbr, 5 fragmentos, 0 % IA; Google, 14 frases exactas, ninguna encontrada. No es Turnitin.
- **n8n (pedido de Victor):** se probará la edición Community, gratis e instalada en la PC, para registrar lo que llega por WhatsApp o teléfono (RQ-03). Sin instalar y sin probar; no va en la tesis hasta tener resultado. Plan en el informe de Diego v0.3, sección 5.
- **Falta decidir:** si el repositorio de la tesis pasa a privado y cuándo se sube.

### Tercera parte del 27-dic
- **Borrador 5 v0.15** (85 páginas, `ajustes_v15.py`): qué separa a un agente de un flujo, agentes en empresas pequeñas y en la construcción, orden de lo desarrollado, instalación en una sola computadora con costos y consumo de la IA. Ocho referencias nuevas. **No cambia la numeración de tablas ni de figuras.**
- **Versión instalable de la oficina:** formulario, servidor, bóveda y agentes en una sola computadora, sin Railway. Probada en carpeta limpia, con IA real, sin internet, y con respaldo y restauración. Está en `Desktop\TESIS\02_Para_Diego\2026-12-27_Oficina_instalable_v0.1` (zip, parche v2 que reemplaza al anterior, y nota). **No se sube aquí:** es código de repositorios privados. No se probó en la laptop de Victor.
- **Hallazgo:** `claude -p` con `--tools ""` igual carga los conectores de la cuenta (628 herramientas, 556.000 tokens en una revisión). Se corrige con `--strict-mcp-config --setting-sources ""`. La versión de Diego lo tiene todavía; entra después de la CP-05.
- **Video:** 2 min 26 s, IA real y cliente ficticio, en `Desktop\TESIS\00_Para leer`.
- **Flujos, costos y negocio:** `07_Flujos_Diseno/2026-12-27_Oficina_y_Boveda/`. Recomienda laptop o equipo existente, código cerrado hasta la defensa y n8n solo para RQ-03, después de los casos (Victor lo dejó para luego).
- **Falta decidir:** licencia, repositorio de la oficina, repositorio de la tesis privado o público.

### Cuarta parte del 27-dic
- **Oficina instalable v0.2** (reemplaza a la v0.1): saludos y quejas sin IA, "buscar" y "pregunta" sobre la bóveda con fuente (`conocimiento.py`, BM25 y hasta tres párrafos a Haiku), carpeta `07_Conocimiento`, y lanzadores que reconocen `py`. El .zip final se instaló en limpio y recorrió el flujo con IA real. Quedó instalada en `F:\IA\oficina_torvesa`. En `Desktop\TESIS\02_Para_Diego\2026-12-27_Oficina_instalable_v0.2` con el parche v3, que reemplaza a los anteriores y entra después de la CP-05. No se sube aquí.
- **Casos de función F-01 a F-07:** 16 de 16 mensajes, USD 0,0016. No reemplazan los casos 1 a 5.
- **Documentos:** laptop, negocio y mercado, tres manuales, casos de función y revisión como jurado, en `07_Flujos_Diseno/2026-12-27_Oficina_y_Boveda/`.
- **Nicho propuesto:** compañías F41 de Pichincha con ventas de 300.000 a 5 millones y 3 o más empleados: 238 (662 en el país). El Premium se lleva el 24 % de su utilidad neta mediana; en las de 100.000 a 300.000, el 127 %. Cálculo propio sobre `scvs_2026a_ranking_2025.xlsx`. Falta que Victor lo apruebe para la v0.16.
- **Método de análisis propuesto:** benchmarking; Porter y VRIO no entran.
- **Carta de Torvesa v0.2** con el título aprobado, en `Desktop\TESIS\02_Para_Diego\2026-12-27_Carta_Torvesa`. Firma hasta el miércoles 30 (el viernes 1 es feriado). La envía Victor.
- **La tesis no se tocó:** Victor la revisa primero; los cambios propuestos están en la revisión como jurado.

### Quinta parte del 27-dic
- **Borrador 6 v0.1** (88 páginas, 38 tablas, 14 figuras): reescritura pedida por Victor tras leer hasta la hoja 30. Cambios en `06_Capitulos/2026-12-27_Cambios_Borrador5_a_6_v0.1.md`.
- **Nueva forma de editar la tesis:** `06_Capitulos/tesis_fuente/` (un `.md` por capítulo, `LEEME.md` con el mapa). Los scripts `ajustes_v*.py` ya no se usan.
- **Falta:** que Victor lo lea desde la hoja 30 y que la tutora confirme los objetivos. Sin subir a GitHub.

### Sexta parte del 27-dic
- **Borrador 6 v0.2** (97 páginas, 46 tablas, 14 figuras) con las correcciones de Victor a la v0.1: `06_Capitulos/2026-12-27_Cambios_v0.1_a_v0.2.md`. Decisiones: oficina sin claves para 3 a 5 personas, roles solo para empresas grandes, computadora propia primero y servidor por etapas, B/C 1,17 con la fórmula de libro, nicho de 238 constructoras.
- **Para la sesión con Diego:** `07_Flujos_Diseno/2026-12-27_Sesion_con_Diego/` (cambios a la página, la oficina y la bóveda, y lo que falta para el capítulo V).
- **Falta:** cambios de Diego, capturas nuevas, resultados de los casos y revisar los anexos que hablan de cuentas con rol.

### Séptima parte del 27-dic
- **Jefa central y dos páginas** (pedido de Victor): Concordia recibe cada caso, contrata ayudantes temporales y entrega el reporte a la gerencia. El personal (001, 002, 003) usa una página aparte y Clemencia recibe lo que responde el cliente. Probado en una copia con la IA real y dos solicitudes ficticias.
- **Para Diego:** informe, texto por partes para su IA y versión instalable v0.3 (solo en el Escritorio, no se sube).
- **Borrador 6 v0.3** (101 páginas): `06_Capitulos/2026-12-27_Cambios_v0.2_a_v0.3.md`.
- **Falta:** que Diego lo integre en una rama nueva, probar Slack real, correr `prueba_panel.py` y las pruebas del servidor, y decidir si la CP-05 se corre antes o después de este cambio.
