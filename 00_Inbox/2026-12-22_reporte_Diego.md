# Reporte de Diego · 2026-12-22

**Horas de hoy:** 1,5 h de trabajo efectivo, entre las 18:02 y las 22:11 (estimado por la IA con la actividad de la sesión en la PC; no cuenta lo que Diego hizo fuera de ella) · **Tareas del kit:** #1, #2, #3, #4b, #5, #6, #7, #8, #9

## 1. En tres líneas (dictado por Diego; la IA solo transcribió y corrigió la ortografía)
- Qué hice hoy: Básicamente me puse al día. Se revisó el correo institucional, en el cual tuve todas las actividades que tenía que realizar para el día lunes y el martes, que sería el día de hoy. Es la primera y la segunda fase. La primera: construir una invitación para mi compañero, el kit en los repos por PR y adaptado a `master`, y el reporte con la tabla de las 12 tareas de la IA. También revisamos los commits de los cambios, por qué se bloquea. En la fase 2, devolver y cuentas de prueba: se consigue que la gerencia aprueba o devuelve con nota, y entran P01 a P08 y G01. Construimos un botón de devolver, cuentas de prueba, bóveda ficticia aparte y registro en un archivo de cuenta, agente y hora. Comprobamos con pruebas automáticas y recorrido en el navegador con un asesor. También hicimos un cambio estético en la oficina que creamos, para que se visualice mejor y tenga un diseño diferente o más adecuado a lo que realiza la empresa.
- Qué no salió y por qué: Lo que no revisamos es el sistema de Railway; nos tocaría seguir buscando alguna otra opción. Tenemos un tiempo estimado para utilizarlo y guardar la base de datos y toda la información que necesitamos para que funcione sin necesidad de tener nuestra computadora activa. Tenemos que actualizarlo, porque solamente dura un mes.
- Qué necesito de Victor (Diego eligió de una lista preparada por la IA): que acepte la invitación de GitHub, que revise los PR y que hable con la tutora sobre las pruebas con gente de fuera de Torvesa.

## 2. Lo que Victor tiene que saber (Diego, sin IA)
Diego no agregó nada más.


## 3. Cambios (de docs/CAMBIOS.md)
| Repo | PR | Qué cambió | Flujo | RQ | Cómo se probó | Evidencia |
|---|---|---|---|---|---|---|
| teamslash-poc | #3 (abierto desde el 10-dic) | Oficina de agentes, fases 1 a 4 | A, B y D | RQ-33 a RQ-35 | Pruebas automáticas y ensayo 3 de la CP-05 | §4 y reporte del 10-dic |
| teamslash-poc | #4 | Reglas del kit | ninguno | ninguno | Commit sin registro bloqueado; con registro pasa | Texto del PR |
| teamslash-api | #6 | Reglas del kit | ninguno | ninguno | Igual | Texto del PR |
| teamslash-landing | #2 | `CLAUDE.md` y registro | ninguno | ninguno | Solo documentos | Texto del PR |
| teamslash-poc | #5 | Devolver con nota, cuentas P01 a P08 y G01, datos ficticios y registro de actividad | B | RQ-12 y RQ-21 | 10 pruebas de la oficina y recorrido en el navegador con la IA real | Texto del PR |
| teamslash-poc | #6 | Guía visual v0.1 en la oficina | ninguno | ninguno | 11 pruebas de la oficina y revisión en el navegador a 1440, 768 y 390 px | 7 capturas en `07_Flujos_Diseno/2026-12-22_Panel_Agentes_capturas/` |
| teamslash-poc | #7 | CP-05 v2 lista para la corrida oficial | ninguno | RQ-33 a RQ-35 | 12 pruebas y ensayo 4 con la IA real | `Resultados_Casos_Prueba/2026-12-22_CP05_ensayo4.csv` |

## 4. Pruebas (corridas el 22-dic)
| Prueba | Resultado | Archivo de evidencia |
|---|---|---|
| API: `npm test`, 13 suites | Pasa | Salida de consola, sin archivo |
| Bóveda y oficina: 5 programas de prueba, sin IA real | Pasa | Salida de consola, sin archivo |
| Guía visual, lista de 12 puntos | 12/12 | PR #6 y capturas |
| CP-05, ensayo 4 (**no es la oficial**) | A: 34/35, 21/21 y 14/14 · B: 10/10 con preguntas inventadas por la IA, no las ciegas · C: 5/5 · 0 fugas | `Resultados_Casos_Prueba/2026-12-22_CP05_ensayo4.csv` |

## 5. Estado de la lista del kit (§5)
| # | Estado | Nota |
|---|---|---|
| 1 | En curso | La rama está en GitHub desde el 10-dic. La invitación a `l333x` del 8-nov caducó sin aceptarse; se envió otra el 22-dic y falta aceptarla. GitHub no ofrece «solo lectura» en repos de cuentas personales: queda con escritura, como en los otros dos |
| 2 | En curso | Ganchos probados y revisión automática en marcha: pasa en los PR poc #4 y api #6. Falta que Victor apruebe los PR. En `teamslash-poc` se unen en este orden: #4, #7, #6, #5 y #3. La protección de ramas no está disponible en repos privados con el plan gratuito |
| 3 | En curso | Faltan las secciones de Diego y las 5 respuestas |
| 4 | Pendiente | La API responde 404. Falta ver en la consola de Railway si la base sigue ahí |
| 4b | En curso | Las dos claves del historial (`fbe9fbd` y `7a948a6`) no coinciden con las actuales del `.env`; según las notas del proyecto se cambiaron el 16-nov. Falta comprobarlo en Railway |
| 5 | Hecho | Tabla de abajo |
| 6 | En curso | Funciona; falta que Victor apruebe el PR #5. Los colores nuevos van en el PR #6 |
| 7 | En curso | Cuentas creadas y probadas, PR #5. Falta el ensayo de la sesión entre Diego y Victor. Tareas y respuestas correctas en `panel/DATOS_PRUEBA.md` |
| 8 | En curso | Hecho y probado; falta que Victor apruebe el PR #6. Las tarjetas de Slack de la guía §10 viven en la API: ver la pregunta 7 |
| 9 | En curso | Programa y ensayo listos (PR #7). Faltan: que Victor confirme las 5 preguntas de asesor, enviarle el hash y la corrida en la llamada |
| 10 a 12 | Pendiente | |

### Las 12 tareas cerradas de la IA (tarea #5)
La IA de Lía (Haiku) solo elige de esta lista (`panel/chat.py`, `TAREAS`). Los permisos los pone el código.

| Tarea | Agente | ¿Cambia la bóveda? | ¿Usa IA al ejecutarse? | Quién puede |
|---|---|---|---|---|
| nuevas | Rita | No | No | Todos; el asesor, solo las suyas |
| mis | Rita | No | No | Todos |
| ficha | Rita | No | No | Todos; el asesor, solo las suyas |
| pendientes | Sara | No | No | Gerencia |
| reasignar (ver las que quedaron sin responsable) | Sara | No | No | Gerencia |
| disponible | Sara | No | No | Gerencia |
| historial | Hugo | No | No | Todos; el asesor, solo sus clientes |
| borradores | Bruno | No | No | Gerencia |
| datos | Celia | No | No | Todos |
| borrador | Bruno | **Sí** | Sí, Sonnet 5.5 | Gerencia y el responsable |
| aprobar | Bruno | **Sí** | No | Gerencia |
| clasificar | Iván | **Sí** | Sí, Haiku 5.5 | Gerencia y el responsable |

Si la IA interpretó una frase libre, las tres que cambian la bóveda no se ejecutan: queda un botón y la persona confirma.

## 6. Preguntas para Victor (cambios de flujo, rol o pantalla: R4)
1. **Participantes:** el acta del 10-dic dice «encuestas sí, dentro de la empresa; no en la universidad». ¿Le preguntas a la tutora si acepta el SUS y las pruebas con gente de fuera de Torvesa antes de la primera sesión?
2. **U-01:** necesita la API en Railway. Si no vuelve, ¿sale de las pruebas?
3. **U-02:** un asesor no puede ver clientes de otro (RQ-20). En los datos de prueba, el cliente ya está reasignado al participante. ¿Lo dejamos así? Además, el bot de Slack consulta las cuentas en la API: sin Railway, solo se puede hacer en la oficina.
4. **U-06:** «quién está libre» solo lo ve la gerencia. ¿Pasamos la tarea a la cuenta G01?
5. **Nota al devolver:** Bruno la recibe para hacer la versión siguiente. ¿De acuerdo?
6. **Escritorios de Dirección en las sesiones:** dicen «G01» y «P0X» en lugar de nuestros nombres. ¿De acuerdo?
7. **Slack y la guía §10:** las tarjetas y los recordatorios los arma la API y todavía llevan emojis. Sin Railway no se pueden probar. ¿Los cambiamos esta semana o después de las pruebas?
8. **Casos que la guía visual no cubre:** hay cinco en el PR #6 (el más visible: la lista del equipo debajo del dibujo). ¿Quedan así?
9. **CP-05 v2:** ¿confirmas las 5 preguntas de asesor y que las ciegas se lean de un archivo? Están en `Resultados_Casos_Prueba/2026-12-22_CP05_v2_Para_Victor.md`. El hash te lo envío cuando confirmes.

## 7. Estudio de hoy (Diego, sin IA)
- Bloque de la guía que estudié: preguntas clásicas y la arquitectura en 2 minutos (dato de Diego, dicho el 28-dic)
- Las 3 preguntas que hoy sé responder sin mirar:
- La que todavía no entiendo:

## Las 5 preguntas del LÉEME §8 (Diego, sin IA, 3 a 5 líneas cada una)
> Respondidas por Diego el 28-dic-2026. La IA revisó una primera versión contra la tesis y el código, y señaló correcciones en la 2, la 3 y la 4.

1. ¿Qué demuestra esta tesis que no demostraba TEAMSLASH?
   TEAMSLASH solo avisaba que llegó un cliente, y ahí se quedaba. No guardaba la historia ni ayudaba a responder. Ahora demostramos que en una sola computadora se puede tener la historia de cada cliente, unos agentes que preparan la propuesta y un registro que muestra si alguien cambió algo. Hicimos 20 cambios a propósito y detectó los 20. Lo que todavía no demostramos es cuánto tiempo ahorra, porque esa prueba sigue en curso y con datos ficticios.

2. ¿Qué pasa, paso a paso, desde que un asesor le pide un borrador a Bruno hasta que el cliente recibe la cotización? ¿Quién hace qué?
   El cliente llena el formulario, y el sistema le pone un código y le abre su ficha. Los agentes ven qué falta, buscan si ya había escrito antes y arman una propuesta sin precios. Concordia junta todo en un reporte para la gerencia, y la gerencia le encarga el caso a una persona. Esa persona habla con el cliente, pone los precios y corrige. Después la gerencia aprueba o devuelve, y la propuesta se la hace llegar una persona, porque el sistema no envía nada solo. Preparar la propuesta toma de 8 a 22 segundos, pero eso es solo esa parte, no todo el proceso.

3. ¿Por qué ocho agentes con un trabajo cada uno y no un solo chatbot?
   Porque si uno solo hace todo y se equivoca, no sé en qué parte falló. Así cada uno tiene su tarea y corrijo solo esa parte. Y no todos usan IA. De los diez, cuatro la pueden usar: Lucía y Amalia siempre, Sofía solo cuando contesta preguntas y Concordia solo cuando le escriben un pedido con palabras libres. Los demás van con reglas, que son más rápidas y no cuestan por consulta.

4. ¿Qué datos nunca llegan a la IA y cómo lo garantiza el código?
   El nombre, el teléfono y el correo del cliente. Eso está en una carpeta aparte que la IA no lee, y lo demás va con un código. Antes de mandar un texto a la IA, el programa revisa que no lleve esos datos. Lo difícil es cuando el cliente escribe, por ejemplo, su dirección dentro de la descripción. Eso lo mejoramos, pero todavía puede escaparse algo, y por eso usamos solo datos ficticios.

5. Si mañana se apaga tu PC, ¿qué sigue funcionando y qué no?
   Si todo está en esa PC, se para el sistema: la oficina, la página de atención y las solicitudes nuevas. Lo guardado no se pierde. Si solo se va el internet, sigue todo menos la IA y los avisos de Slack. Por eso recomendamos una laptop, por la batería, y un servidor pequeño para que el formulario siga recibiendo aunque la oficina esté apagada.

