# Reporte de Diego · 2026-12-23

> Borrador a medio día: se completa al cerrar. Las secciones 2 y 7 son de Diego.

**Horas de hoy:** 5 h (dato de Diego, dicho el 28-dic) · **Tareas del kit:** #10, #11 y #12 (preparación)

## 1. En tres líneas (escrito por la IA el 28-dic a pedido de Diego, solo con lo que registra este reporte; Diego lo revisó y lo aprobó el mismo día)
- Qué hice hoy: la tabla de resultados y el cálculo del SUS para las sesiones con usuarios, el programa de la CP-03 con su ensayo de datos ficticios, el material vacío de las pruebas de uso y la lista de atajos del código.
- Qué no salió y por qué: no hubo sesiones con usuarios, porque faltaban la respuesta de la tutora, los participantes y el consentimiento adaptado. La CP-03 quedó en ensayo, porque la copia del registro real estaba en Railway.
- Qué necesito de Victor: respuesta a las preguntas de la sección 6 y a las 9 del 22-dic, que seguían abiertas.

## 2. Lo que Victor tiene que saber (Diego, sin IA)

## 3. Cambios (de docs/CAMBIOS.md)
| Repo | PR | Qué cambió | Flujo | RQ | Cómo se probó | Evidencia |
|---|---|---|---|---|---|---|
| teamslash-poc | #8 | Tabla de resultados y SUS de las sesiones; 9 atajos marcados | ninguno | ninguno | Prueba nueva, 12 pruebas de la oficina y las otras 4 suites | Texto del PR |
| teamslash-api | #7 | Programa de la CP-03 | ninguno | RQ-15 a RQ-17 | Prueba nueva y las otras 13 de la API | `Resultados_Casos_Prueba/2026-12-23_CP03_ensayo.csv` |

**Orden para unir:** en `teamslash-poc`, #4, #8, #7, #6, #5 y #3; el #8, después de la corrida oficial de la CP-05. En `teamslash-api`, #7 y luego #6.

## 4. Pruebas
| Prueba | Resultado | Archivo de evidencia |
|---|---|---|
| CP-03, ensayo con un registro **ficticio** de 46 eventos (**no es el resultado**) | 20/20 detectadas y en el lugar correcto; registro de partida íntegro | `Resultados_Casos_Prueba/2026-12-23_CP03_ensayo.csv` |
| CP-03, lo que la cadena sola no nota (aparte de las 20) | 0/3; con la última huella anotada fuera del sistema, 3/3 | `2026-12-23_CP03_ensayo_limites.csv` |
| Sesiones con usuarios | Ninguna todavía | |

## 5. Estado de la lista del kit (§5), lo que cambió hoy
| # | Estado | Nota |
|---|---|---|
| 10 | En curso | Tarjetas, hoja de observación y cuestionario, vacíos, en `04_Instrumentos/2026-12-23_Pruebas_Usuarios/`. Tablas en blanco en `05_Datos_Campo/Pruebas_Usuarios/`. Faltan la respuesta de la tutora, los participantes y el consentimiento adaptado |
| 11 | En curso | Programa y ensayo listos. Falta la copia del registro real, que está en Railway |
| 12 | En curso | Lista de atajos abajo. El PR final y el reporte de cierre son del lunes 28 |

### Atajos del código (tarea #12): 24
| Tema | Límite de hoy | Cuándo se mejora | Dónde |
|---|---|---|---|
| IA | Corre con `claude -p` y la cuenta de una persona en su PC | Antes de usar datos reales | poc `modelos.py` |
| Oficina | Solo se abre en esta PC y sin HTTPS | Antes de abrirla desde otro equipo | poc `panel.py` |
| Oficina | Las sesiones se pierden al cerrarla | Si pasa a un servidor | poc `panel.py` |
| Oficina | Un borrador y una clasificación a la vez | Si la usan varias personas a la vez | poc `panel.py` |
| Oficina | Si la API no responde, vale el rol guardado en la PC | Cuando la API esté siempre encendida | poc `panel.py` |
| Oficina | Su registro de actividad es un archivo que se puede editar | Al llevarlo al registro verificable | poc `registro.py` |
| Bóveda | El bot y la oficina no se esperan entre sí al escribir | Si trabajan a la vez | poc `boveda_lib.py` |
| Bóveda | Lee solo propiedades de una línea | Si una nota necesita listas | poc `boveda_lib.py` |
| Bóveda | Cada vuelta pide todas las solicitudes | Si pasan de unas 500 | poc `sincronizar.py` |
| API | La base se cifra, pero no se verifica el certificado | Antes de guardar datos reales | api `db.js` |
| API | El formulario puede crear con la clave privada si falta la pública | Cuando Railway tenga la pública | api `auth.js` |
| API | Listas sin paginar (2 lugares) | Si pasan de unas 500 | api `db.js`, `telegram.js` |
| API | Cola del registro, límite de peticiones y recordatorios en un solo proceso (3 lugares) | Si hay más de una instancia | api `eventos.js`, `limitePeticiones.js`, `index.js` |
| Avisos | Una tarjeta de Slack puede salir repetida si tarda más de 4 s | Si pasa en la práctica | api `avisos.js` |
| Avisos | 4 s iguales para todos los canales | Si un canal se corta seguido | api `limite.js` |
| Avisos | Avisa las 24 horas | Cuando la gerencia fije el horario | api `recordatorios.js` |
| Avisos | Telegram: «Tomar» cuenta como contacto, sin canal | Si vuelve a usarse | api `estados.js` |
| Negocio | Motivos de pérdida provisionales | Cuando la gerencia los valide | api `motivos.js` |
| Negocio | Tipos de obra provisionales | Cuando la gerencia los confirme | api `tiposObra.js` |
| Otros | Zona horaria fija en UTC-5 | Si se usa fuera de Ecuador continental | api `reporte.js` |
| Otros | No hay página de ficha publicada | Cuando exista la ficha (RQ-09) | api `slack.js` |

## 6. Preguntas para Victor (siguen abiertas las 9 del 22-dic)
1. **CP-03, límites:** el protocolo declara uno (borrar los últimos eventos). El ensayo midió dos más: cambiar el último evento y recalcular su huella, y rehacer todas las huellas desde un evento. ¿Los declaramos en el Cap. V?
2. **CP-03, remedio:** ¿se anota cada lunes la última huella en el reporte semanal (RQ-08)? Es tu propuesta del 8-nov y cubre los tres casos.
3. **CP-03, registro:** si la base de Railway se perdió, ¿aceptas una copia del registro de las sesiones hechas en local, o la CP-03 queda como ensayo con datos ficticios?
4. **Consentimiento:** el `C1` v0.2 está escrito para colaboradores de Torvesa y tiene datos por completar. ¿Lo adaptas para las sesiones?

## 7. Estudio de hoy (Diego, sin IA)
- Bloque de la guía que estudié: arquitectura y despliegue. El control oral 1 no se hizo (dato de Diego, dicho el 28-dic)
- Las 3 preguntas que hoy sé responder sin mirar:
- La que todavía no entiendo:
