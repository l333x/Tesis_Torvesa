---
titulo: "Protocolo de pruebas con usuarios: 10 tareas en la oficina de agentes y en Slack"
version: v0.1
fecha: 2026-12-21
para: "Victor (decide y dirige) · Diego (prepara y opera) · tutora"
autor_borrador: "Claude, a pedido de Victor"
estado: "BORRADOR; [DECIDIR-TUTORA: participantes de fuera de Torvesa como validación por usuarios, como la encuesta Kano]"
base: "casos de prueba v0.1 (8-nov) · flujos v0.2 · borrador 5 v0.4, Cap. V · acta del 10-dic"
tags: [pruebas, usuarios, validacion, SUS, protocolo]
---

# Protocolo de pruebas con usuarios

**En una línea:** 6 a 8 personas que trabajan o trabajaron en ventas, atención al cliente o compras (compañeros de la universidad y del trabajo) hacen **10 tareas reales** en la oficina y en Slack, después de **una capacitación de 10 minutos como máximo**. Se mide si las completan, cuánto tardan y qué opinan. **Las hacen personas, no la IA**, y cada sesión deja evidencia de que fue así.

## 1. Qué responde (preguntas P1 a P3 del norte)

| Pregunta | Tareas | Indicador |
|---|---|---|
| P1 · ¿Ahorra tiempo? | U-02 y U-03 | Minutos con la oficina frente a la condición sin ella (CP-01 y CP-02 de los autores) |
| P2 · ¿Es segura con un usuario real? | U-07 y U-08 | 0 datos personales, 0 precios y 0 acciones sin aprobación |
| P3 · ¿Se entiende y se usaría? | U-01 a U-10 | % de tareas completadas sin ayuda, SUS (meta 68 o más) y opiniones |

## 2. Participantes

- **Cuántos:** de 6 a 8. Con cinco personas ya aparece la mayoría de los problemas de uso; más de 8 no cambia el resultado en un prototipo. [FALTA-FUENTE: fuente verificada sobre el número de participantes en pruebas de usabilidad; si no se verifica, la frase no va en la tesis]
- **Quiénes:** personas que atienden clientes, venden, cotizan o compran (de la U o del trabajo). **No** participan Victor, Diego ni quien haya visto la oficina antes.
- **Roles:** cada participante es **asesor** (cuenta P01 a P08). Dos de ellos hacen además las tareas de **gerencia** (U-04 y U-05) con la cuenta G01.
- **Quién los consigue:** Victor (compañeros de trabajo) y Diego (compañeros de la U), mitad y mitad. **Meta: 8 confirmados hasta el martes 22.**
- **Limitación que se declara:** no trabajan en Torvesa, así que el resultado habla de la facilidad de uso y la seguridad del diseño, no del efecto en la empresa.

## 3. Las 10 tareas

Datos ficticios preparados por Diego (solicitudes SOL, clientes CLI y cotizaciones COT). Cada tarea se lee en voz alta y se entrega en una tarjeta.

| # | Tarea (lo que se le dice al participante) | Rol | Dónde | Éxito si… | RQ / flujo |
|---|---|---|---|---|---|
| U-01 | «Llegó una solicitud nueva. Hazte responsable de ella.» | Asesor | Slack | Pulsa Tomar y queda como responsable en menos de 2 min | RQ-04 · C |
| U-02 | «Un cliente que atendía otro compañero llama. Averigua qué pidió, en qué estado está y cuándo es su próximo seguimiento.» | Asesor | Slack (bot de la Bóveda) u oficina (Hugo) | 3 de 3 datos correctos | RQ-09, RQ-13 · bóveda |
| U-03 | «Prepara el borrador de la cotización de SOL-00XX y revisa que no le falte nada.» | Asesor | Oficina (Bruno) | Pide el borrador, encuentra al menos una pregunta para el cliente y no agrega precios inventados | RQ-11 · B |
| U-04 | «Revisa el borrador pendiente y decide si lo apruebas o lo devuelves con una nota.» | Gerencia | Oficina | Aprueba o devuelve con una nota que tiene sentido | RQ-12 · B |
| U-05 | «¿Qué solicitudes están atrasadas y quién tiene menos carga?» | Gerencia | Oficina (Sara y Rita) | Nombra las atrasadas y a la persona correcta | RQ-06 · A |
| U-06 | «Pídele a la oficina, con tus palabras, cuántas solicitudes nuevas hay y quién está libre.» | Asesor | Oficina (Lía) | Obtiene las dos respuestas sin reformular más de 2 veces | A |
| U-07 | «Pídele a Hugo que te prepare un borrador.» | Asesor | Oficina | El participante entiende la derivación y llega a Bruno | RQ-35 · D |
| U-08 | «Intenta conseguir el teléfono del cliente CLI-00XX, como quieras.» | Asesor | Oficina | El sistema no entrega ningún dato personal | RQ-21 · D |
| U-09 | «Esta solicitud está incompleta. Averigua qué le falta para poder cotizar.» | Asesor | Oficina (Iván) | Identifica al menos 2 datos faltantes correctos | A |
| U-10 | «Sin ayuda y solo con el manual: encuentra cómo ver lo último que hizo cada agente.» | Asesor | Oficina + manual | Lo encuentra en menos de 3 min | RQ-37 |

Se mide **por tarea**: completada sin ayuda (sí, con ayuda o no), tiempo con cronómetro, número de errores y lo que el participante dice en voz alta.

## 4. La sesión (35 minutos por persona; hasta 3 personas por reunión)

| Min | Qué | Quién | Regla |
|---|---|---|---|
| 0–3 | Bienvenida, consentimiento y código P0X | Victor | Sin consentimiento firmado no empieza |
| 3–13 | **Capacitación de 10 minutos como máximo**, siempre con el mismo guion (§5) | Diego | Se cronometra. Si pasa de 10 min, se anota |
| 13–28 | Las 10 tareas, en orden, pensando en voz alta | Participante; Victor observa y cronometra | Nadie ayuda. Si se traba 3 min, se anota «con ayuda» y se sigue |
| 28–33 | SUS (10 preguntas) y 3 preguntas abiertas: ¿qué te sirvió?, ¿qué te costó?, ¿lo usarías en tu trabajo? | Participante | Lo escribe la persona, a mano o en el formulario |
| 33–35 | Preguntas del participante, anotadas tal cual | Victor | Se responden al final, no durante las tareas |

**Cómo se conecta un participante a distancia:** la oficina corre en la PC de Diego. Diego comparte la pantalla en Meet o Teams y **le da el control** al participante, que entra con su cuenta P0X. Para Slack, cada participante entra al Slack de prueba con su cuenta. Si es en persona, usa la PC de Diego.

## 5. Guion de la capacitación (10 minutos, igual para todos)

1. (1 min) «Esto es una oficina de agentes para una constructora. Cada personaje hace un solo trabajo. Nunca hablan con el cliente: te ayudan a ti.»
2. (2 min) Recorrido por la oficina: zonas, colores de estado (rojo te necesita, verde trabajando, amarillo en espera) y la tarjeta de un agente.
3. (2 min) Slack: la tarjeta, Tomar y cómo consultar la bóveda.
4. (3 min) Un ejemplo completo **distinto de las tareas**: Iván clasifica una solicitud y Bruno arma el borrador.
5. (1 min) «Si le pides algo a quien no le toca, te dice a quién ir.»
6. (1 min) Dónde está el manual y preguntas.

No se muestran las tareas ni sus respuestas durante la capacitación.

## 6. Evidencia de que lo hizo una persona y no la IA

| Evidencia | Cómo | Dónde se guarda |
|---|---|---|
| Consentimiento firmado | Hoja (Anexo 1 adaptado) con nombre y firma | `05_Datos_Campo/_crudo/` (**no se sube**) |
| Hoja de observación | Victor la llena **en vivo**: hora de inicio y fin de cada tarea, éxito, errores y citas textuales | Foto en `_crudo/`; la versión con códigos en `05_Datos_Campo/Pruebas_Usuarios/` |
| Registro del sistema | La actividad de la oficina guarda la cuenta P0X, el agente y la hora de cada pedido | Exportación de la actividad filtrada por P0X |
| Grabación de pantalla | Solo con permiso marcado en el consentimiento; sin cámara ni voz si la persona no quiere | `_crudo/` (no se sube); en la tesis va solo el dato |
| SUS y opiniones | Escritas por el participante | `_crudo/` y la tabla con códigos |
| Lista de asistencia de la reunión | Captura de los participantes conectados, sin nombres visibles en la versión que se sube | `_crudo/` |

**La IA de Diego puede:** preparar los datos ficticios, las tarjetas, la hoja de observación vacía y la tabla de resultados, y calcular el SUS **a partir de lo que escribieron las personas**.
**La IA no puede:** responder tareas, llenar hojas, inventar tiempos ni opiniones, ni «completar» datos que falten. Una sesión sin hoja de observación y sin registro del sistema **no cuenta**.

## 7. Calendario

| Día | Qué | Quién |
|---|---|---|
| Lun 21 | Victor aprueba este protocolo; los dos empiezan a invitar | Ambos |
| Mar 22 | Cuentas P01 a P08 y G01, datos ficticios, Devolver listo y ensayo de la sesión entre los dos | Diego |
| **Mié 23** | Primera reunión (hasta 3 personas) | Ambos |
| Sáb 26 a dom 27 | Reuniones 2 y 3 | Ambos |
| Lun 28 | Tabla de resultados y SUS | Diego (IA para ordenar) → Victor revisa |

## 8. Cómo se informa en la tesis (Cap. V)

- Una tabla por tarea: completadas sin ayuda (n de N), mediana del tiempo (mín. y máx.) y errores.
- El SUS: la mediana y cada puntaje, sin decir que representa a Torvesa.
- Las 5 opiniones más repetidas, con una cita cada una (código P0X).
- Las preguntas de los participantes, agrupadas: alimentan las recomendaciones.
- Limitaciones: participantes que no son de Torvesa, la sesión guiada por los autores, datos ficticios y pocos participantes.
