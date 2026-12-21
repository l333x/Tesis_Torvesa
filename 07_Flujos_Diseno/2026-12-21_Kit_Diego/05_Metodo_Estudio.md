---
titulo: "Método de estudio de Diego para la defensa (22-dic al 2-ene)"
version: v0.1
fecha: 2026-12-21
para: "Diego · Victor (lo controla)"
autor_borrador: "Claude, a pedido de Victor"
base: "07_Flujos_Diseno/2026-12-21_Guia_Defensa_Tecnica_Diego_v0.1.md (52 preguntas y plan de 10 sesiones)"
tags: [diego, estudio, defensa]
---

# Método de estudio de Diego

**Idea central:** la IA sirve para **preguntarte**, no para responder por ti. En la defensa no habrá IA.

## 1. Cada sesión (45 a 60 min) tiene 4 pasos

| Paso | Tiempo | Qué se hace | Con IA o sin IA |
|---|---|---|---|
| 1. Recordar | 10 min | Sin abrir nada, escribir en papel lo que recuerdas del bloque de ayer | **Sin IA** |
| 2. Estudiar | 20 a 25 min | Leer el bloque del día en la guía y la sección del borrador que cita | Se puede pedir a la IA que explique un término |
| 3. Hacerse preguntar | 10 a 15 min | Pedirle a la IA: «Hazme 5 preguntas del bloque X como un jurado, una por una, y califica mi respuesta de 0 a 2 sin darme la respuesta antes» | La IA pregunta; **tú respondes** |
| 4. Anotar | 5 min | Llenar la sección 7 del reporte del día | **Sin IA** |

**Repaso espaciado:** cada bloque se repasa al día siguiente, a los 3 días y a los 7 días (solo el paso 3, 10 min).

## 2. Plan (10 sesiones; el 24 y el 25 no se estudia)

| Día | Bloque de la guía de defensa |
|---|---|
| Mar 22 | Sección 0 (preguntas clásicas) y la arquitectura en 2 minutos |
| Mié 23 | Arquitectura y despliegue (Railway, Vercel, PC, ¿por qué no un VPS?) · **Control oral 1** |
| Sáb 26 | IA: RAG, Haiku y Sonnet, alucinaciones y costos |
| Dom 27 | Agentes: los 8, la lista de 12 tareas y los candados |
| Lun 28 | Seguridad y LOPDP · **Control oral 2** |
| Mar 29 | Pruebas: CP-01 a CP-05 y las pruebas con usuarios, con **los resultados reales** |
| Mié 30 | Límites y qué haría falta para producción |
| Jue 31 | Negocio: las cuatro respuestas financieras del norte (§4) |
| Vie 1-ene | Repaso de lo que falló en los controles |
| Sáb 2-ene | **Control oral 3: simulacro de defensa completo con Victor** |

## 3. Controles orales (sin IA y sin mirar)

- Por llamada, con cámara, **15 minutos**. Victor elige al azar 8 preguntas de la guía.
- Cada respuesta vale 0 (no sabe), 1 (en parte) o 2 (clara y con un ejemplo). **Meta: 12 de 16 o más.**
- Si saca menos de 12, se repite el control dos días después con las preguntas falladas.
- El resultado va en `09_Registro_Contribuciones` como evidencia de preparación.

## 4. Lo que Diego debe completar en la guía (es estudio, no relleno)

La guía tiene 11 respuestas marcadas `[FALTA-DATO]` que solo Diego sabe. Las más urgentes son la lista de las 12 tareas, cómo recupera documentos el asistente (filtro o embeddings), por qué PostgreSQL, por qué PBKDF2 y por qué Railway en el proyecto integrador. Se completan **en el reporte**, con sus palabras, hasta el **sáb 26**.
