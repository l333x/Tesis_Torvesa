---
titulo: "Guion de la reunión de validación del 30-nov, 14:30 a 15:00 (30 min)"
fecha: 2026-11-30
participantes: "Victor y Diego (facilitan); A. C., especialista de compras (participante)"
tecnica: "Entrevista semiestructurada corta + recorrido guiado del prototipo navegable (validación)"
relacionados: "[[2026-11-30_ProyectoFinal_IR_Plan_y_Guiones_v0.1]] · [[2026-11-30_ProyectoFinal_IR_Prototipo_y_Recorrido_v0.1]]"
nota_pii: "En la bóveda solo van las iniciales. El nombre completo y la firma van a 05_Datos_Campo/_crudo/"
tags: [proyecto-final, validacion, guion, reunion]
---

# Reunión de las 14:30: qué decir y qué mostrar

> [!info] Por qué ella sirve aunque no sea de ventas
> Una especialista de compras vive el mismo ciclo que el sistema ordena: **llega un pedido → alguien lo toma → se cotiza → se aprueba → se hace seguimiento → se cierra o se pierde.** Por eso puede juzgar si el flujo, la ficha, el borrador de cotización y el control de cambios tienen sentido.
> **Límite que se declara en el informe:** no es del equipo comercial de una constructora. Valida el flujo y la usabilidad, no las cifras del negocio de Torvesa. Si trabaja en Torvesa, se dice que es para la **clase** y no para la tesis (DEC-21).

## Antes (14:20)
- [ ] Diego tiene abierta la página real (https://teamslash-torvesa.vercel.app) y el canal de Slack.
- [ ] Victor tiene abierto el **prototipo navegable** (el enlace que te paso).
- [ ] La grabación, solo si ella acepta. Si no, notas.
- [ ] El acta vacía (al final de este archivo) abierta para escribir en vivo.

## Minuto a minuto

| Hora | Qué hace | Quién | Qué decir (casi textual) |
|---|---|---|---|
| 14:30-14:33 | Apertura y permiso | Victor | «Gracias por tu tiempo. Es para el proyecto final de Requerimientos: diseñamos un sistema para que ningún pedido de cliente se quede sin respuesta y que todo quede registrado. Queremos que lo pruebes y nos digas qué no te sirve. No hay respuestas malas: si algo no se entiende, el problema es nuestro. ¿Podemos tomar notas y una captura de pantalla? Tu nombre no aparece, solo tus iniciales.» |
| 14:33-14:40 | **Entrevista corta** (5 preguntas) | Victor pregunta, Diego anota | Las preguntas E1 a E5 de abajo |
| 14:40-14:55 | **Recorrido del prototipo**: ella maneja, nosotros miramos | Diego guía | Las tareas T1 a T6 de abajo. Regla: **no ayudarle** salvo que se trabe más de 1 minuto. Anotar dónde duda |
| 14:55-14:58 | Cierre: «sí o sí» y cambios | Victor | «De todo lo que viste, ¿qué es lo que sí o sí tiene que tener? ¿Qué cambiarías primero?» Esto sale como solicitudes de cambio SC-05 y SC-06 |
| 14:58-15:00 | Confirmación | Victor | Leer en voz alta los 3 hallazgos principales: «¿Estás de acuerdo con esto?» Pedirle que lo confirme por WhatsApp o correo (es la evidencia) |

## Entrevista (7 min, 5 preguntas)

| # | Pregunta | Qué cierra |
|---|---|---|
| E1 | Cuando te llega un pedido nuevo, ¿qué haces hasta que respondes? ¿Dónde se pierde tiempo? | Confirma el proceso actual y los puntos de pérdida |
| E2 | ¿Cómo sabes hoy quién está atendiendo cada pedido? ¿Alguna vez dos personas atendieron el mismo, o nadie? | CON-01 y SC-01 (asignación) |
| E3 | Si el sistema avisa al equipo a los 15 min sin respuesta y al jefe a los 30, ¿te parece ayuda o presión? | CON-06 y SC-02 (se compara con E7) |
| E4 | ¿Te serviría un borrador de cotización armado con plantillas, si **siempre** lo revisa una persona antes de enviarlo? ¿Qué dato nunca debería salir de la empresa? | CON-05 y RQ-12/RQ-21 |
| E5 | Cuando un compañero falta, ¿encuentras el historial de lo que él venía haciendo con un cliente o proveedor? ¿Cuánto tardas? | RQ-09/RQ-13 (la ficha y el valor del repositorio de conocimiento) |

## Recorrido (15 min, 6 tareas)

Le das la tarea como un encargo: «imagina que eres...». No le digas dónde hacer clic.

| Tarea | Encargo | Pantalla (V-xx) | Qué mirar | ¿Lo logró? |
|---|---|---|---|---|
| T1 | «Eres un cliente: pide una cotización para una remodelación.» | Formulario | ¿Ve la casilla del permiso de datos? ¿Entiende el mensaje de «te contactamos en 15 min»? | Sí / Con ayuda / No |
| T2 | «Eres la jefa: asigna ese pedido a la persona con menos carga.» | Bandeja del jefe | ¿Encuentra la carga de cada asesor? | |
| T3 | «Eres la asesora: tómalo y registra que ya hablaste con el cliente.» | Atención | ¿Entiende la diferencia entre **tomar** y **haber hablado**? (es el cambio que pidió E7) | |
| T4 | «Busca qué pidió este cliente la última vez.» | Ficha | ¿Encuentra el historial en menos de 2 minutos? (RQ-13, meta M4) | |
| T5 | «Arma el borrador de la cotización y envíalo.» | Borrador | ¿Nota que debe **aprobarlo** antes? ¿Ve qué documentos usó? | |
| T6 | «Marca un pedido como perdido.» | Atención | ¿Le parece bien la lista de motivos? ¿Falta alguno? | |

**Si hay tiempo (opcional):** en la página real de Diego, que ella envíe el formulario y vea llegar la tarjeta a Slack. Avisarle antes: «la tarjeta aún muestra el teléfono del cliente; ya decidimos quitarlo».

**Qué anotar en cada tarea:** lo que dijo (textual si se puede), dónde dudó, y si es **OK**, **defecto** (algo está mal) o **cambio** (pide algo nuevo). El prototipo tiene un botón «Anotar observación» que lo guarda; al final se copia todo.

## Qué presentar si pregunta «¿y esto qué es?» (una frase cada uno)
- **El problema:** los pedidos de clientes llegan por varios lados, nadie sabe quién atiende y se pierden clientes por no responder a tiempo.
- **La solución:** un formulario + un aviso al equipo + una ficha por cliente + un borrador de cotización que siempre revisa una persona + un registro que no se puede alterar sin que se note.
- **Qué validamos hoy:** si el flujo se entiende y le sirve a quien atiende pedidos. No es la versión final: **es un prototipo**.

## Acta (llenar en vivo)

| Campo | Dato |
|---|---|
| Fecha y hora | 30-nov-2026, 14:30 a [hora de fin] |
| Medio | [Teams / presencial] |
| Participante | A. C., especialista de compras de **otra empresa** (no Torvesa); usuaria representativa del ciclo pedido-cotización-seguimiento |
| Facilitan | Victor Segura (pregunta), Diego Bermeo (guía y anota) |
| Consentimiento | [verbal / escrito], grabación [sí / no] |
| Tareas logradas | T1 [ ] T2 [ ] T3 [ ] T4 [ ] T5 [ ] T6 [ ] |
| Hallazgos principales (3 a 6) | |
| Defectos encontrados (DEF-P-xx) | |
| Solicitudes de cambio (SC-05, SC-06...) | |
| Confirmó los hallazgos | [sí, por WhatsApp o correo, a las HH:MM] |

Después de la reunión, me pasas el acta y las observaciones copiadas, y yo:
1. lleno la §6.3 de la SRS y el anexo H;
2. registro SC-05 y SC-06 con su impacto y su decisión;
3. completo la columna «Resultado de la validación» de la hoja.
