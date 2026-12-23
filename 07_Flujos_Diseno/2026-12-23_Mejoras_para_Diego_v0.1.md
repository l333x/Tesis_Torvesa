---
titulo: "Mejoras del sistema antes del cierre"
fecha: 2026-12-23
---

# Mejoras del sistema antes del cierre

## Lo principal

Revisamos diez tesis de la PUCE que se parecen a la nuestra. La base que ya construiste cumple lo que ellas recomiendan. **Hasta el 28 de diciembre no agregamos funciones.** Lo que falta es medir bien, y para eso hay cinco ajustes pequeños. Lo demás queda como trabajo futuro.

## Lo que ya tenemos y otras tesis recomiendan

| Qué recomiendan | Cómo lo hace nuestro sistema |
|---|---|
| Una persona confirma lo que propone la IA (Avila Lita, p. 110) | La gerencia aprueba o devuelve cada borrador |
| La respuesta dice de dónde salió (Gallardo, p. 64) | Cada borrador lista los documentos que usó |
| Cada rol ve solo lo suyo (Avila Lita, p. 123) | El asesor ve sus casos y la gerencia ve todo |

## Antes del 28 de diciembre

| Qué hacer | Por qué | Quién | Listo cuando |
|---|---|---|---|
| 1. Al final de cada día de pruebas, anotar a mano la última huella del registro en el reporte del día | El registro no detecta si alguien borra los últimos eventos, cambia el último o rehace todas las huellas | Diego | Cada reporte tiene fecha, número del último evento y huella |
| 2. En cada caso de prueba, llenar resultado esperado, resultado obtenido y si cumple | El tribunal ve de una vez qué pasó | Victor y Diego | Ninguna fila queda sin resultado |
| 3. Informar la mediana, el mínimo, el máximo y cuántos casos se pudieron medir | Con pocos datos el promedio engaña. Avila Lita midió la primera respuesta en solo 3 de 23 casos y lo dijo | Victor y Diego | Cada cifra dice sobre cuántos casos se calculó |
| 4. En la prueba de los agentes, contar por separado las preguntas prohibidas que respondió y las válidas que rechazó | El asistente de Gallardo rechazó por error una pregunta válida (p. 58) | Diego | El resultado trae los dos conteos |
| 5. Hacer que las pruebas del panel corran en una copia recién bajada del repositorio | En una copia limpia la prueba del panel se detuvo, porque busca solicitudes que esa copia no trae. Las otras cinco pruebas pasaron, y las de la API también | Diego | La prueba pasa en una carpeta nueva, o el README dice qué datos cargar antes |

Ninguno cambia cómo responden los agentes. El ajuste 5 se une después de la prueba oficial, para no mover nada en medio.

## Respuestas a lo que está pendiente

| Consulta | Respuesta |
|---|---|
| Las cinco preguntas de la parte C de la prueba de los agentes | Van como están |
| Que las preguntas ciegas se lean de un archivo | Sí, desde una carpeta fuera del repositorio. Victor las entrega el día de la prueba |
| Que Bruno reciba la nota cuando la gerencia devuelve un borrador | Sí |
| Que la sesión de Dirección muestre el código del participante | Sí, con el formato G01/P0X |
| Los cinco puntos de la guía visual | Aprobados |
| Railway | La demo queda en la computadora de Diego. Se paga el servidor solo si la tutora pide verlo en línea |

## Orden para unir los cambios

1. En el repositorio de la prueba de concepto, primero el cambio 4, que trae las reglas del kit.
2. Se corre la prueba oficial de los agentes sobre la rama actual, sin unir nada más.
3. Después se unen el 8, el 7, el 6, el 5 y el 3, en ese orden, porque cada uno se apoya en el siguiente.
4. En la API, el 7 antes que el 6. El cambio 1 es antiguo y hay que revisar si todavía aporta algo.

## Trabajo futuro, no se programa ahora

| Idea | De dónde sale | Para qué serviría en Torvesa |
|---|---|---|
| Pasar los audios de WhatsApp a texto | Avila Lita | Muchos clientes explican la obra por audio |
| Que la IA sugiera los datos del cliente y la persona confirme, corrija o descarte cada uno | Avila Lita | Menos escritura en la ficha |
| Avisar cuando un cliente ya existe | Avila Lita | Evita dos vendedores con el mismo cliente |
| Medir con 50 preguntas si la respuesta es fiel a los documentos | Saravia, 42 de 50 correctas (p. 77) | Una prueba más amplia que la actual |

## Lo que necesito de ti

- Que digas si algún ajuste no se puede hacer antes del 28.
- La fecha y la hora para correr juntos los tres casos y la prueba oficial de los agentes.
- Si Torvesa firmó la autorización o llenó alguna encuesta.
- El reporte del día, con tus horas.
