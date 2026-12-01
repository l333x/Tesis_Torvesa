---
titulo: "Proyecto final de IR: qué falta, guion de la entrevista de hoy, Kano corto y lista para el compañero"
version: v0.1
fecha: 2026-11-30
autor_borrador: "Claude Opus 5.5 (Victor revisa)"
asignatura: "Ingeniería de Requerimientos, Usabilidad y UX (clase, no tesis)"
relacionados: "[[2026-11-30_ProyectoFinal_IR_SRS_v0.1]] · [[2026-11-30_ProyectoFinal_IR_Prototipo_y_Recorrido_v0.1]] · [[2026-11-22_Deber2_Resultados_Validacion_E7]]"
estado: borrador; falta lo que diga el profe en los audios del 30-nov
tags: [proyecto-final, requerimientos, entrevista, kano, validacion, victor]
---

# Proyecto final de IR: el plan en simple

> [!info] La idea en tres frases
> 1. El proyecto pide hacer con tu tesis todo el camino de los requerimientos: averiguar qué se necesita, ordenarlo, escribirlo bien, comprobar que está bien y controlar los cambios.
> 2. Casi todo ya lo hiciste en los Deberes 1 y 2 y en la elicitación de octubre. Lo que falta es juntarlo en un solo documento (la SRS) y hacer **dos cosas con personas**: probar el prototipo de Diego con alguien real y que un compañero de **otra** tesis revise tu documento.
> 3. Lo de la clase va aparte de la tesis. Nada de esto entra al capítulo III sin la decisión DEC-21.

## 1. Qué hay que entregar y cómo vamos

| Entregable | En palabras simples | Estado | Quién |
|---|---|---|---|
| SRS en PDF | El documento con todos los requerimientos bien escritos, según la norma 29148 | Borrador v0.1 hoy (`2026-11-30_ProyectoFinal_IR_SRS_v0.1.md`) | Claude arma, Victor revisa |
| Anexos de evidencia | Las pruebas de que hablaste con gente: actas, respuestas, capturas | Hay censo, Kano y acta de E7. Falta la de hoy | Victor |
| Enlace del prototipo | La página que se puede usar | **Ya existe:** https://teamslash-torvesa.vercel.app (formulario) + el canal de Slack (avisos y botones) | Diego confirma que funciona |
| Hoja de cálculo | La matriz que une cada requerimiento con su origen, su parte del prototipo y su prueba, y el registro de cambios | Se arma en Google Sheets al final, con lo de hoy | Claude prepara las tablas, Victor las pega |
| Defensa de 10 min | Exponer el proceso y responder preguntas | Al final | Victor (y Diego si es en pareja) |

## 2. Orden del trabajo (en bloques de a dos)

| Bloque | Qué | Cuándo |
|---|---|---|
| A | SRS v0.1 + mapa del prototipo (ya en marcha) | Hoy en la mañana |
| B | **Entrevista + prueba del prototipo** con la persona de hoy (sección 3) + Kano corto si se quiere (sección 4) | Hoy |
| C | Revisión del compañero de otra tesis (sección 5) + corregir defectos | Cuando el compañero pueda (pedirlo hoy) |
| D | Hoja de cálculo + PDF final + diapositivas de la defensa | Después de B y C |

## 3. Guion de la entrevista de hoy (unos 15 min, antes del recorrido del prototipo)

> [!warning] Antes de empezar
> - Pedir permiso para tomar notas y, si se quiere, una captura de la reunión. Sin permiso, no se graba.
> - Si la persona es de Torvesa: es para la **clase**, no para la tesis. Decirlo así. Sin la autorización de la gerencia, nada de esto se usa en la tesis.
> - Las notas con su nombre van a `05_Datos_Campo/_crudo/`. En el informe se usan solo iniciales.
> - El recorrido del prototipo (otros 30 min) está en `2026-11-30_ProyectoFinal_IR_Prototipo_y_Recorrido_v0.1.md`.

**Datos de la sesión:** fecha, hora de inicio y de fin, medio (Teams, presencial), quién pregunta, quién anota, iniciales y cargo de la persona, empresa (solo el sector si no es Torvesa).

**Técnica:** entrevista semiestructurada, o sea, con preguntas fijas pero dejando que la persona cuente más.

Las preguntas buscan cerrar lo que quedó abierto en octubre: los **conflictos** que dicen «se acuerda en el taller», y ese taller nunca se hizo.

| # | Pregunta (en lenguaje de la persona) | Qué cierra | Qué anotar |
|---|---|---|---|
| 1 | Cuando entra un cliente nuevo, ¿qué pasos siguen hasta que alguien lo llama? | Confirma el proceso actual (AS-IS) | Pasos que no estén en el diagrama |
| 2 | Para ustedes, ¿en qué estados puede estar un cliente? (nuevo, en contacto, cotizado, ganado, perdido...) ¿Les sirven esos cinco nombres? | **CON-01** (estados) | Nombres que use la persona |
| 3 | ¿Por qué se pierde un cliente normalmente? Dígame los 3 o 4 motivos más comunes | PEN-07 (lista de motivos de pérdida) | La lista |
| 4 | Muchos clientes escriben al WhatsApp personal. Si el sistema le pidiera registrar ese pedido a mano en menos de un minuto, ¿lo haría? | **CON-02** (canal de entrada) | Sí o no, y por qué |
| 5 | Si el sistema registra quién atendió y a qué hora, ¿lo sentiría como control o como ayuda? ¿Qué no le gustaría que se registre? | **CON-03** (control contra privacidad) | Lo que diga, textual |
| 6 | Si a los 15 min nadie atiende, se avisa al equipo, y a los 30 min a la gerencia. ¿Le parece bien o es mucha presión? | **CON-06**, ya confirmado por E7; se ve si esta persona coincide | ¿Coincide con E7? |
| 7 | ¿Usaría un borrador de cotización armado por la IA si siempre lo revisa una persona antes de enviarlo? ¿Qué datos del cliente no deberían salir de la empresa? | **CON-05** (IA y datos personales) | Condiciones |
| 8 | ¿Alguien aprueba las cotizaciones antes de enviarlas? ¿Quién? | PEN-08 | Rol, no nombre |
| 9 | De todo lo que hablamos, ¿qué es lo que **sí o sí** tiene que tener el sistema? ¿Qué puede esperar? | Respalda los Must de MoSCoW | Su lista de «sí o sí» |
| 10 | ¿Qué le falta a esto que no le hemos preguntado? | Requerimientos ocultos | Ideas nuevas: posibles solicitudes de cambio |

**Al terminar:** leerle en voz alta los 3 o 4 hallazgos principales y preguntarle si está de acuerdo. Eso queda como validación en el acta.

### Acta corta (llenar al salir)

| Campo | Dato |
|---|---|
| Fecha y duración | |
| Participantes (iniciales y rol) | |
| Técnica | Entrevista semiestructurada + recorrido del prototipo |
| Hallazgos (máx. 6) | |
| Conflictos cerrados (CON-xx y cómo) | |
| Pedidos de cambio que surgieron (SC-05 en adelante) | |
| Evidencia | Notas, captura (con permiso), firma o confirmación por correo o WhatsApp |

## 4. Kano corto (opcional, 5 minutos, Google Forms)

**¿Hace falta?** No para cumplir: ya tienes 3 técnicas o más (censo, Kano de 7 personas, entrevista y recorrido con E7, documentos, comparación de herramientas y BPMN). **Sirve** si quieres apoyar con datos la decisión de los cambios que salieron de E7. Hoy esas decisiones se apoyan en una sola persona.

**Qué es Kano, en simple:** a cada función se le hacen dos preguntas, «¿qué siente si la tiene?» y «¿qué siente si no la tiene?». Con las dos respuestas se ve si la función es básica (si falta, molesta), de rendimiento (mientras más, mejor), de deleite (sorprende) o indiferente.

Se reusa el formulario del 22-nov (`Crear_Forms_Kano.gs`, en el Escritorio) con **4 funciones nuevas**:

| # | Función (como la lee quien atiende clientes) | Sale de |
|---|---|---|
| K-11 | El jefe de ventas reparte cada cliente nuevo a un asesor según cuánto trabajo tiene, y puede cambiarlo | SC-01 / HU-09 |
| K-12 | Si a los 30 minutos nadie atendió al cliente, el sistema avisa a la gerencia | SC-02 |
| K-13 | El sistema le recuerda cada seguimiento con el cliente hasta que se cierre la venta | SC-04 (postergada) |
| K-14 | Una pantalla muestra cuántos clientes tiene cada asesor | Pedido de E7, fuera de alcance |

Las respuestas posibles son las mismas 5 de siempre: «Me gusta», «Lo espero», «Me da igual», «Lo tolero» y «Me molesta». Se agrega la importancia de 1 a 5. A quién se le pide: a las mismas 7 personas del 22-nov, o a quien se pueda hoy (mínimo 3). **Cuidado:** sirve como apoyo, no como muestra representativa. Se declara así.

## 5. Lista para el compañero de otra tesis (revisión formal)

**Qué es:** una persona que **no** está en tu tesis lee tu SRS con esta lista y anota lo que está mal. Tú corriges y registras qué cambiaste. Diego no cuenta, porque es de la misma tesis.

> [!question] Por confirmar
> El profe puede tener su propia lista. Diego usó la de las diapositivas 18 y 19 de «Validación, Verificación y Gestión». Si en los audios del 30-nov el profe dice cuál usar, se usa esa. Mientras tanto va esta, que sale de las características de un buen requerimiento de la norma 29148.

**Para cada requerimiento (marcar Sí / No / No aplica):**

| # | Pregunta | Qué significa en simple |
|---|---|---|
| 1 | ¿Es **necesario**? | Si se quita, ¿alguien lo extraña? |
| 2 | ¿Es **singular**? | Pide una sola cosa, sin «y» que junte dos |
| 3 | ¿Es **inequívoco**? | Solo se entiende de una manera; no tiene «rápido», «fácil» ni «amigable» |
| 4 | ¿Es **verificable**? | Se puede probar con un número o un sí o no |
| 5 | ¿Es **factible**? | Se puede hacer con el tiempo y la plata que hay |
| 6 | ¿Es **completo**? | No le falta un dato para construirlo |
| 7 | ¿Está **libre de diseño**? | Dice *qué* debe hacer, no *cómo* programarlo |
| 8 | ¿Es **trazable**? | Tiene fuente (de dónde salió) y criterio de verificación |
| 9 | ¿Está bien redactado? | «El sistema deberá...», en voz activa |
| 10 | ¿Tiene sus atributos? | ID, prioridad, fuente, estado y criterio |

**Lo que el profe agregó en la clase (audio 2 del 30-nov, minutos 47 a 52), y que va en la lista sí o sí:**

| # | Pregunta | Ejemplo del profe |
|---|---|---|
| 11 | ¿Los ID siguen un solo formato en todo el documento? | «RF-01 o RF-001»: uno solo, igual para todos |
| 12 | ¿Las métricas de calidad contradicen algún requerimiento? | — |
| 13 | ¿Los términos son los mismos en todo el documento? | «Arriba digo prototipo y abajo versión final: no». Aquí siempre se dice **prototipo** |
| 14 | ¿Hay casos normales **y** casos de excepción? | Formulario incompleto, aviso que falla, dos personas tomando el mismo pedido |
| 15 | ¿Es factible en lo técnico **y** en lo económico? | — |
| 16 | ¿Aporta valor real al usuario o a la empresa? | «Necesito graduarme» no es un requerimiento |
| 17 | ¿Evita nombres de productos comerciales? | No «usar Trello», sino «un sistema de gestión de tareas». Por eso en la SRS dice «mensajería instantánea» y «repositorio de conocimiento», y los productos (Slack, Obsidian) van solo en el prototipo |

**Para el documento completo:** ¿falta algún requerimiento obvio? ¿Dos requerimientos se contradicen? ¿Los términos se usan igual en todo el documento? ¿Las historias tienen Dado/Cuando/Entonces?

**Registro de defectos** (lo llena el compañero; la última columna, tú):

| ID | Requerimiento | Punto de la lista | Defecto encontrado | Gravedad (alta, media, baja) | Corrección hecha |
|---|---|---|---|---|---|
| DEF-01 | | | | | |

Datos de la revisión: nombre del compañero (en el informe, sus iniciales y su tema de tesis), fecha, tiempo que tomó y versión revisada (v0.1).

**Mensaje para pedírselo (copiar y pegar):**
> Hola, ¿me ayudas con una revisión para el proyecto final de Requerimientos? Te paso mi SRS y una lista de 10 preguntas. Solo marcas lo que veas mal y me lo devuelves. Te toma unos 30 a 40 minutos, y yo te hago lo mismo con la tuya. ¿Te va hoy o mañana?

## 6. Lo que dijo el profe (audios del 30-nov)

El audio es ruidoso. Esto es lo que se entiende con claridad:
- **Verificar y validar no son lo mismo.** Verificar es revisar que los requerimientos estén bien escritos (eso es la lista del compañero). Validar es comprobar que el sistema hace lo que el usuario quiere: «reúnanse con sus clientes, dejen que prueben; ellos son los que lo van a usar».
- **Control de cambios en 5 pasos:**
  1. la solicitud, que dice quién pide el cambio;
  2. el análisis del impacto, o sea, qué toca dentro del proyecto;
  3. la decisión: aceptado, denegado, aplazado o mandado a verificar. La toma el equipo, no una sola persona;
  4. la actualización del documento;
  5. **la comunicación**: el documento nuevo se manda a todos los involucrados.
  
  Por eso la hoja de cambios ahora tiene las columnas «Quién decidió», «Actualización» y «Comunicado a».
- **Versiones:** la 1.0 es la primera versión probada, y pasa a ser la **línea base**, o sea, la versión oficial de referencia. Un cambio chico la lleva a 1.1, un arreglo mínimo a 1.1.1 y un cambio grande a 2.0. Hay que anotar quién la subió, cuándo, qué cambió y quién la aprobó. Para nosotros: la SRS sale como v0.1, y **después de validarla con la persona y con el compañero pasa a v1.0**.
- **Trazabilidad en dos sentidos.** Hacia atrás: qué necesidad cubre y quién la pidió. Hacia adelante: el requerimiento, la pantalla del prototipo y la prueba. Por eso la hoja ahora tiene la columna «Necesidad (hacia atrás)».
- **Interesados:** el diagrama de cebolla, que son círculos con los usuarios al centro y los más lejanos afuera, junto con la matriz de poder e interés. **Falta dibujar la cebolla.**
- **Pruebas:** pide evidencia de pruebas (unitarias o de integración). Las 6 pruebas automáticas del código de Diego sirven para eso.
- **Para la defensa:** «como jurado yo solo veo el resultado» y el diagrama más relevante.
- **Documentar la intención:** escribir para qué existe cada cosa, no lo obvio.

## 7. Lo que no se inventa
- La hora, la duración y lo que diga la persona de hoy.
- Los defectos del compañero.
- Las respuestas del Kano corto.
- Lo que pida el profe en los audios: se ajusta cuando estén transcritos.
