---
titulo: "Replanificación del cierre hasta el 4-ene-2027 (puesta al día del 18-dic)"
version: v0.2
fecha: 2026-12-18
estado: BORRADOR
autor_borrador: "Claude; Victor revisa y decide"
reemplaza: "11_Planificacion/2026-11-27_Replan_Cierre_4ene_v0.1.md (sus cortes del 4 y 11-dic ya pasaron)"
base: "git log hasta 6860579 (13-dic) · Bitacora_Semanal.md hasta el 10-dic · acta del 10-dic · reporte de Diego del 10-dic · app Bitácora Torvesa (sin marcas nuevas desde el 27-nov) · Gmail de Victor (nada de la tutora ni de Diego desde el 9-dic) · respuestas de Victor del 18-dic"
no_cambia: "Cronograma_Tesis.xlsx queda igual hasta que Victor apruebe este plan."
tags: [cronograma, replan, cierre]
---

# Cierre hasta el 4-ene (v0.2)

**En una línea:** del 11 al 17-dic no hubo trabajo registrado en la bóveda y el borrador 5 v0.3 no se envió. Hoy sale la **v0.4**. Lo que queda depende de tres cosas: la tutora (método de las pruebas), Torvesa (firma, encuestas y un usuario) y Diego (CP-05 oficial y casos de prueba).

## 1. Qué estaba pendiente y en qué quedó hoy

| Pendiente | Desde | Estado al 18-dic |
|---|---|---|
| Enviar el borrador 5 a la tutora | 10-dic | **Listo para enviar:** v0.4 (67 p.) + mensaje en `00_Inbox/2026-12-18_Mensaje_Tutora_Borrador5_BORRADOR.md` |
| Oficina de agentes en la tesis (nombres, flujo, candados, RQ-33 a 37, CP-05) | 10-dic | **Hecho** en la v0.4 (cap. IV, Figura 12) |
| Flujos de la oficina para Diego | 10-dic | **Hecho:** `07_Flujos_Diseno/2026-12-18_Flujos_Oficina_Agentes_v0.1.md` |
| Decisiones de la oficina (9 del reporte de Diego) | 10-dic | Nombres: **los de Diego**. Facturas y Órdenes: **fuera**. Metas CP-05: **propuestas, falta el sí de Victor**. Railway: **falta** |
| Auditoría de citas | 27-nov | **Ya no aplica al borrador 4.** El borrador 5 rehízo I y II: sus 62 citas tienen referencia y no cita ninguna de las 9 obras sin verificar (cruce del 18-dic) |
| Coherencia «24 frente a 32 requisitos» | 10-dic | **Corregido** en las conclusiones |
| Firma de Torvesa, 3 encuestas, ficha, prueba de un usuario | 10-dic | **Sin evidencia.** Se pregunta a Diego hoy |
| Railway caído | 10-dic | **Sin evidencia** de que se haya reactivado |
| Avance de la oficina después del 10-dic | — | Victor dice que **Diego avanzó**. No hay reporte en la bóveda ni acceso al repo `teamslash-poc` |
| Acta de la Revisión 2 | 10-dic | Hecha. Falta que la firme o la confirme la tutora (no se le pidió) |
| App Bitácora Torvesa | 27-nov | **Desactualizada:** 92 tareas, casi todas de octubre y noviembre. Se actualiza hoy el resumen y las tareas nuevas |

## 2. Plan día por día

| Día | Qué | Quién | Listo cuando |
|---|---|---|---|
| **Vie 18** | Revisar las p. 36 a 38 de la v0.4 y enviarla con el correo y el WhatsApp | Victor | Correo enviado |
| Vie 18 | Enviar el mensaje a Diego | Victor | Diego responde lo de Torvesa |
| Sáb 19 – lun 21 | Confirmar las metas de la CP-05. Diego la corre una vez | Victor, Diego | CSV con fecha |
| Sáb 19 – lun 21 | Torvesa: carta firmada, encuestas 1 a 3 y ficha de datos | Diego | Hojas firmadas o fotos |
| **Mar 22 o mié 23** | Casos de prueba CP-01 a CP-03, los dos autores en orden cruzado | Ambos | Tabla de tiempos y aciertos |
| Hasta mié 23 | Prueba de un usuario de Torvesa (CP-01 y CP-02) y su opinión | Diego | Tiempos y opinión por escrito |
| Jue 24 – vie 25 | Navidad: sin tareas | — | — |
| Sáb 26 – **lun 28** | Cierre del desarrollo: Devolver, PR, video. Análisis de encuestas y pruebas | Diego · Claude | No entra nada más al sistema |
| Mar 29 – mié 30 | Borrador 6: Cap. III y V con el método que diga la tutora, resultados reales, Cap. VI | Claude → Victor | Word y PDF v0.1 |
| Jue 31 – sáb 2 | Revisión de Victor, anexos, APA, declaración de uso de IA y contribuciones | Victor | Victor aprueba |
| Dom 3 | Revisión final y PDF | Ambos | Archivo final |
| **Lun 4-ene** | Entrega del documento final a la tutora | Victor | Correo enviado |

## 3. Decisiones abiertas

| # | Qué | Quién | Hasta |
|---|---|---|---|
| 1 | Pruebas en la empresa: semana corta y encuestas en lugar de dos semanas (pregunta a del correo) | Tutora | Lun 21 |
| 2 | Metas de la CP-05 y el ajuste de la pregunta 68 | Victor | Sáb 19 |
| 3 | Railway: Hobby (USD 5) o demo local | Victor y Diego | Sáb 19 |
| 4 | Clave de API (límite USD 10) si alguien fuera de Diego usa la oficina | Victor y Diego | Antes de la demo con Torvesa |
| 5 | Reporte de la semana en la tarjeta de Rita o como trabajo futuro | Victor | Lun 28 |

## 4. Si algo falla

- **Si la tutora no responde hasta el lunes 21:** se sigue con el plan de la sección 2 y el capítulo V declara lo que no se alcanzó como limitación. Es el escenario C del replan v0.1.
- **Si Torvesa no firma:** no hay encuestas ni prueba de usuario dentro de la empresa. Quedan los casos de prueba, la CP-05, las entrevistas y la encuesta Kano, y la falta de datos de la empresa va como limitación.
- **Si Diego no responde:** Victor corre con Claude los casos que no dependen del código (CP-03 con la copia del registro, si Diego la comparte), y la CP-05 queda con el ensayo 3 declarado como ensayo.
