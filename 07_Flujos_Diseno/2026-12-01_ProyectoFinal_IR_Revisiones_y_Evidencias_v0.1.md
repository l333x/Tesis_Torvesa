---
titulo: "Proyecto final IR: validación de las revisiones de pares, el acta de A. C. y las fotos"
fecha: 2026-12-01
version: v0.1
tags: [proyecto-final, IR, revision-pares, evidencias]
---

# Revisiones y evidencias recibidas el 1-dic-2026

Los originales (con nombres, cédula y firma) están en `05_Datos_Campo/_crudo/2026-11-30_Validacion_AC/`, que no se sube. Lo que va a la SRS y al anexo H está en `07_Flujos_Diseno/evidencias_IR/`.

## 1. Revisión de J. S. M. A. (tesis «Jarvis: gestión de talento humano en pequeñas empresas»)

**Veredicto: sirve como la revisión formal de la §6.1.** Marcó bien (Sí = cumple en A y B; en C, Sí = sí hay problema), cada «No» dice qué RQ falla y registró 12 defectos con gravedad.

**Resuelto (1-dic, por Victor):** el tiempo real fue de unos 30 minutos; el revisor aceptó que se usen sus iniciales y el tema de su tesis, y confirmó que los 12 defectos quedaron corregidos en la v0.2. En la v0.2 los ID con letra (RQ-01a, RQ-25b…) se renumeraron a RQ-26 a RQ-30, y los nuevos son RQ-31 (SC-05) y RQ-32 (aviso fallido).

**Problema original:** puso «Aproximadamente 5 minutos». Con 12 defectos detallados y un formulario que pedía 30 a 40 min, el profe lo puede cuestionar. Hay que preguntarle a él cuánto le tomó de verdad y que corrija ese dato si fue más. No lo cambiamos nosotros.

### Los 12 defectos contrastados con la SRS v0.1

| Defecto | ¿Es real? | Gravedad que proponemos | Corrección para la v0.2 |
|---|---|---|---|
| DEF-01 RQ-01 | Sí: el criterio solo prueba el registro, no el mensaje al prospecto | M | Agregar al criterio: «y en los 10 se muestra el mensaje de los 15 minutos» |
| DEF-02 RQ-08 | Sí: «semana» no tiene inicio ni fin | B | «De lunes 00:00 a domingo 23:59; el reporte sale el lunes a las 08:00» |
| DEF-03 RQ-14 | Sí, pero RQ-14 es Won't | B | Agregar la prueba de subida en menos de 1 min; queda postergado |
| DEF-04 RQ-02 / 3.3 | Sí: dice «máximo 5 s» y la prueba acepta 1 de 20 fuera; la §3.3 pone 60 s como peor aceptable | A | Redactar «el 95 % de los avisos en 5 s o menos» y explicar en 3.3 que los 60 s son el nivel mínimo, no la meta |
| DEF-05 RQ-16 / 3.3 | Sí: «< 100 %» como peor valor no tiene sentido si la prueba exige 100 % | M | Peor aceptable = 100 % (no se admite ninguna alteración sin detectar) |
| DEF-06 RQ-11 / RQ-21 | En parte: el borrador sí puede usar documentos sin datos personales; lo ambiguo es «solo códigos» | M (no A) | RQ-21: «identificará al cliente solo con su código y quitará nombres, teléfonos y correos». El costo por consulta va a supuestos (2.6) |
| DEF-07 RQ-06 / HU-04 | Sí: el disparo es «sin primer contacto» y la prueba usa «se tomó» | A | Usar en los dos la definición de «atendido» de RQ-24 |
| DEF-08 RQ-15 / RES-03 | Sí: dice cómo (huellas encadenadas) | M | «Ningún evento podrá cambiarse ni borrarse sin que quede la señal»; el encadenamiento pasa a RES-03 |
| DEF-09 RQ-02 / HU-02 | Sí: no se dice qué pasa con un aviso que falló | A | Nuevo requerimiento: reintento y lista de «avisos pendientes» para el coordinador, sin duplicar |
| DEF-10 RQ-25 | Sí: junta 4 reglas y el sujeto es la gerencia | M | Dividir en RQ-25a a RQ-25d, cada uno con «El sistema deberá permitir…» |
| DEF-11 HU-02 | Sí: la línea del escenario de caída dice «Slack» | B | «Dado que el servicio de mensajería no responde…» |
| DEF-12 RQ-12 | Sí: junta el bloqueo y el registro de quién aprobó | M | Dividir en RQ-12a (bloqueo) y RQ-12b (registro) |

Resumen: 11 válidos y 1 válido en parte. 4 de gravedad A, 5 M y 3 B según nuestra propuesta (él puso 6 A).

## 2. Revisión de M. C. (tesis sobre agendamiento de citas e historias clínicas en una clínica de fisioterapia)

**Veredicto: así como está no sirve como evidencia.** Marcó «No» en 15 preguntas de A y B sin decir qué requerimiento falla, y en la tabla de defectos escribió que no encontró ninguno. Según las instrucciones del formulario, «No» quiere decir que algo falla, así que el documento se contradice solo. Lo más probable es que entendió «No» como «no hay problema».

Además:
- en la pregunta 16 dice que RQ-14 y RQ-22 aportan poco al alcance: eso es un defecto (B, validación) y debería ir como DEF-01;
- en la pregunta 8 dice que faltan datos pendientes para cerrar la trazabilidad: puede ir como DEF-02 (B);
- puso su número de cédula junto al nombre. En lo que entregamos aparece solo «M. C.».

**Qué pedirle:** que cambie a «Sí» donde quiso decir que cumple, y que pase sus dos comentarios a la tabla de defectos. Con eso queda como segunda revisión.

## 3. Ficha que pide M. C. (revisar SU proyecto)

`Ficha_revisionporpares.docx`: 12 criterios (C / NC / NA), tabla de defectos con tipo V o Ve, y el enlace a su prototipo con un usuario de prueba. **Falta su SRS:** la ficha evalúa los requerimientos, y sin el documento no se puede llenar con honestidad. Se le pide el PDF o Word de su SRS.

## 4. Informe de la sesión con A. C. (firmado, 30-nov)

- Está completo: datos, las 5 respuestas, los 6 hallazgos y las dos casillas marcadas.
- **Falta la firma del facilitador** (Victor).
- La casilla «Estoy de acuerdo con estas observaciones» está marcada pero sin observaciones escritas. No es grave; se lee como «sin observaciones».
- **El nombre escrito a mano no es claro**: no coincide del todo con las iniciales A. C. que usa la SRS (el original está en `_crudo`). Hay que confirmar el nombre para que las iniciales sean correctas.
- Copia para el anexo con la firma y el nombre tapados (la página quedó como imagen, así que no se puede destapar): `evidencias_IR/Informe_sesion_AC_firmado_anexoH.pdf`.

## 5. Fotos

Tres fotos recortadas, con las caras difuminadas, en `evidencias_IR/foto1_anexoH.jpg`, `foto2_anexoH.jpg` y `foto3_anexoH.jpg`.

**Ojo, contradicción:** en la foto 3 A. C. tiene las manos en el teclado, con el prototipo abierto («El cliente cuenta su proyecto»). La SRS (§6.3) dice «ella no manejó el prototipo con sus manos». Si en algún momento lo usó, la §6.3 se corrige a «recorrido guiado y uso directo de algunas pantallas». Si solo posó para la foto, el pie dice «recorrido guiado; la foto se tomó al final de la sesión». Lo decide Victor según lo que pasó.
