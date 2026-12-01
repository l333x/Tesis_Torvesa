---
titulo: "Para Diego: lo que hay que mejorar en el prototipo de TEAMSLASH"
fecha: 2026-12-01
version: v0.1
base: "2026-12-01_ProyectoFinal_IR_QA_Prototipo_v0.1.md (29 hallazgos) y SRS v0.2"
---

# Lo que hay que mejorar en el prototipo

Diego, esto sale de la revisión que hicimos el 1-dic del sitio en línea (teamslash-torvesa.vercel.app) y de tus repositorios, comparados con la SRS v0.2. Está ordenado por urgencia. El detalle técnico de cada punto (archivo, línea y cómo se reproduce) está en el informe de QA, con el mismo número (QA-xx).

## 1. Hoy, antes de la defensa

1. **La clave vieja del formulario (QA-01).** La clave que usó el formulario entre el 8 y el 15-nov sigue en el historial de git de la landing. Revisa en Railway que la clave privada de hoy sea otra. Si es la misma, cámbiala y actualiza Vercel. No la probamos, a propósito.
2. **Borrar la solicitud de prueba.** Durante la revisión se mandó **un** formulario con datos ficticios ("Prueba QA", qa@example.com, 0990000000). Quedó en la base y llegó al Slack del equipo: bórrala o márcala como prueba.
3. **Sacar el teléfono y el correo del aviso (QA-02).** Hoy salen en Slack, y también en Discord, Teams y Telegram. Lo pide RQ-02, y la SC-03 se rechazó por la ley de datos. En el aviso solo van el nombre, la empresa, el tipo de obra, si está asignada y el enlace.
4. **"Ver ficha" da error 404 (QA-17).** Mientras no exista la página de ficha, quita el enlace o apúntalo al prototipo navegable.
5. **Textos sin respaldo en la portada y el chatbot (QA-18).** "Presupuesto en 48 horas", "precio cerrado", "327 proyectos", "96 %" y "potenciado por IA" no están en ningún requerimiento ni tienen fuente, y el profe puede preguntar por ellos. Quítalos o suavízalos.

## 2. Antes de cerrar la versión 1.0 (los de prioridad alta y los cambios aceptados)

| Qué | Requerimiento | Hallazgo |
|---|---|---|
| Descripción y tipo de obra obligatorios antes de enviar | RQ-31 (SC-05 de A. C.) | QA-09 |
| Si el aviso falla, reintentar y dejarlo en una lista de pendientes, sin duplicar | RQ-32 | QA-05 |
| Guardar el canal por donde llegó la solicitud | RQ-01 | QA-11 |
| El mensaje al cliente dice "en 15 minutos o menos", no "en pocos minutos" | RQ-26 | QA-10 |
| Al tomar, pedir el canal del contacto y dejar registrar un intento sin respuesta | RQ-24 | QA-12 |
| Decirle a quien intenta tomar una solicitud ajena quién la tiene, y que solo el responsable o la gerencia cambien el estado | RQ-04 | QA-13 |
| Cuentas autorizadas por la gerencia, con su rol | RQ-20 | QA-14 |
| Asignar y reasignar solo la gerencia, y la lista de una cuenta desactivada | RQ-25, RQ-28 a RQ-30 | QA-14 |
| A los 15 minutos solo el equipo; a los 30, la gerencia, una sola vez | RQ-06 (SC-02) | QA-15 |
| Los nombres de estado del negocio (Nueva, En contacto, Cotizada, Ganada, Perdida) | RQ-05 | QA-16 |
| Teléfono con letras: decirlo junto al campo, y no "revisa tu conexión" | RQ-01 | QA-08 |
| Fusionar las ramas de noviembre en `main` y que Railway despliegue desde ahí | Proyecto | QA-21 |

## 3. Seguridad y orden (después)

- Límite de envíos por IP y un campo trampa en el formulario (QA-04).
- Cortar y escapar la descripción antes de mandarla a Slack (QA-06 y QA-07).
- Evento de Google Calendar solo con el código del cliente (QA-03).
- Aviso de privacidad completo: responsable, correo para derechos, plazo y todos los servicios que tratan datos. Lo completamos con la gerencia (QA-19).
- Cabeceras de seguridad, la sal del seudónimo y el certificado de la base (QA-26 a QA-28).
- Accesibilidad y contraste del formulario (QA-23 y QA-24).

## 4. Lo que ya está bien

El consentimiento (en el navegador y en el servidor), las claves separadas, CORS, la firma de Slack y Telegram, el motivo de pérdida obligatorio y el registro de eventos con huellas encadenadas y su verificación. No aparece la palabra "piloto". Carga en menos de 1 segundo y se ve bien en el celular.

## 5. Más adelante: servidor propio

Cuando esté estable, la idea es pasar todo a un VPS (por ejemplo Hostinger KVM 1). Los pasos y los costos verificados están en `2026-12-01_ProyectoFinal_IR_Escalabilidad_VPS_v0.1.md`, y las variables que hay que llevar están en la sección 5 del informe de QA.
