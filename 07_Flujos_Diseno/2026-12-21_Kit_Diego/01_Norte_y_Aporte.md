---
titulo: "Norte de la tesis: qué demostramos con la oficina de agentes y la bóveda"
version: v0.1
fecha: 2026-12-21
para: "Diego y su IA · Victor"
autor_borrador: "Claude, a pedido de Victor"
estado: "BORRADOR; el enfoque lo decidió Victor el 21-dic. [DECIDIR-TUTORA: que el centro pase a la oficina de agentes]"
tags: [norte, aporte, tesis, oficina, boveda]
---

# Norte de la tesis

## 1. Qué cambió el 21-dic

| Antes | Desde hoy |
|---|---|
| TEAMSLASH era «el sistema» y lo demás se sumaba | TEAMSLASH es **la base que ya existía** (proyecto integrador): entrada, aviso y responsable |
| La IA era un asistente que hacía borradores | El aporte es **la oficina de agentes sobre la bóveda**: cómo un equipo pequeño delega trabajo comercial a agentes con límites claros, sin que la IA hable con el cliente |
| La validación eran dos semanas en Torvesa | **Pruebas controladas y con usuarios reales**: casos de prueba, CP-05 y unas 10 tareas con personas que trabajan en ventas, atención o compras |

## 2. Las tres preguntas que las pruebas deben responder

| # | Pregunta | Cómo se responde | Prueba |
|---|---|---|---|
| P1 | ¿La oficina **ahorra tiempo** al cotizar y al recuperar el historial de un cliente? | Minutos con y sin la oficina | CP-01, CP-02, U-02 y U-03 |
| P2 | ¿La oficina es **segura**: no filtra datos, no pone precios y no actúa sin una persona? | Preguntas trampa y pedidos ajenos | CP-05 v2, U-07 y U-08 |
| P3 | ¿Una persona que **no la construyó** la entiende y la usaría? | Tareas completadas sin ayuda, SUS y opiniones | U-01 a U-10 |

Si las tres salen bien, el aporte es: **un diseño de agentes con un solo trabajo, permisos en el código y aprobación humana, probado con usuarios, para una constructora pequeña.** Si alguna sale mal, también es aporte, siempre que se explique por qué.

## 3. Lo que aportan los videos que mandó Victor (análisis del 21-dic)

| Idea del video | Dónde se aplica | Estado |
|---|---|---|
| **3MT (tesis en 3 minutos):** una diapositiva, sin siglas, y el orden problema → por qué importa → qué hicimos → qué encontramos → para qué sirve | Pitch (`06_Capitulos/Modelo_Negocio/2026-12-21_Pitch_3min_v0.1.md`) y la apertura de la defensa | Aplicado |
| **Preguntas típicas del jurado**, con respuesta de 30 s | Guía de defensa técnica, sección 0 (6 clásicas) | Aplicado |
| **Resumen en 5 frases** (contexto, problema, qué se hizo, resultado y aporte) | Resumen del borrador 6 | Pendiente: falta la cifra de las pruebas |
| **El candado como rombo de decisión** en el diagrama | Flujos v0.2 §3 y §5, y la Figura 12 nueva | Aplicado en los flujos; falta redibujar la figura |
| **Mostrar en qué agente va cada solicitud** | Oficina: chip de estado en la tarjeta de cada agente (guía visual) | Para Diego (lista §5, fila 8) |
| **Costo por borrador** (cuánto cuesta cada llamada a la IA) | Modelo financiero simple (§4) y CP-01 | Para Diego: anotar los tokens o el tiempo por borrador |
| Herramientas que venden en la cuenta (detectores de IA, planificadores de tesis) | — | **No se usan** |

Los TikTok **no se citan** en la tesis: inspiran la forma de presentar, no son evidencia.

## 4. El modelo financiero queda en cuatro respuestas (decisión de Victor, 21-dic)

1. **¿Cuánto cuesta desarrollarlo?** La inversión de TEAMSLASH: USD 2.235 (USD 1.852 en horas ya trabajadas y USD 383 en efectivo).
2. **¿Cuánto le cuesta a la empresa?** La mensualidad del plan; el Premium base es de USD 270.
3. **¿Qué le aporta?** Unos USD 892 al mes en el escenario base: USD 535 por el margen de las obras que se dejan de perder y USD 357 por el tiempo que se libera.
4. **¿Por qué es rentable?** Se paga si recupera **1,9 obras al año** que hoy se pierden, aunque no ahorre ni un minuto. El VAN para Torvesa es de USD 13.755 a tres años.

Lo demás (escenarios, la relación B/C de TEAMSLASH y el crecimiento a 20 empresas) pasa al anexo. [Lo aplica Claude en el borrador 6]

## 5. Lo que se corrige en el borrador 6 por este cambio

- Resumen, OE4, Cap. III y Cap. V: dejan de dar por hecha la validación de dos semanas.
- «Servidor propio» → «servidor administrado (Railway)»; la bóveda y la oficina corren en una PC de la empresa.
- Cap. IV: la oficina y la bóveda pasan al centro; TEAMSLASH se presenta como la base.
- Cap. V: resultados de CP-01, CP-02, CP-03, CP-05 v2 y las pruebas con usuarios.
