---
titulo: "Guía para leer el borrador 5 v0.4 hoy: los puntos de inflexión que faltan"
version: v0.1
fecha: 2026-12-21
para: "Victor (lectura de las 8:30)"
autor_borrador: "Claude, a pedido de Victor"
base: "06_Capitulos/2026-12-18_Tesis_Borrador5_v0.4 (texto extraído) · acta del 10-dic · reportes de Diego · replan v0.2"
estado: BORRADOR
tags: [borrador5, lectura, pendientes, borrador6]
---

# Leer el borrador 5 v0.4 hoy

**Cómo leerlo:** con el PDF abierto y esta hoja al lado. No hace falta corregir la redacción; marca solo **lo que es falso hoy, lo que promete algo que no habrá y lo que no sabrías defender**. Al final, dime qué de la lista aceptas y lo paso al borrador 6.

## 1. Los 7 puntos de inflexión (lo que cambia la tesis, no solo la redacción)

| # | Dónde | Qué dice hoy | Problema | Propuesta |
|---|---|---|---|---|
| 1 | Cap. V, «Validación del diseño en operación experimental controlada» y Tabla 20 | «La validación dura dos semanas, en diciembre de 2026, con el equipo comercial de Torvesa» | **No va a pasar**: Railway caído, sin firma y sin respuesta de la tutora | Opción B del paquete para Diego (§4): protocolo listo y no ejecutado; M1, M3 y M6 como trabajo futuro |
| 2 | Cap. I, OE4 y metas M1 a M6 | «Mide el efecto sobre el tiempo de respuesta, la continuidad y la trazabilidad» | Solo se medirán M2, M4 y M5 (y CP-05) | Reescribir el OE4: «evaluar el diseño en condiciones controladas (M2, M4, M5) y dejar el protocolo de la validación en la empresa (M1, M3, M6)». [DECIDIR-TUTORA] |
| 3 | Cap. VI, OE5 | «El manual de operación y los lineamientos de uso de la información acompañan la entrega» | **No existe ningún manual** en la bóveda | Hacer uno corto (5 a 8 páginas: cómo entrar, tomar, consultar, pedir el borrador, aprobar y qué no hace la IA) como anexo, o bajar el OE5 a «lineamientos». Recomiendo el manual corto: sale de los flujos v0.2 y vale en la defensa |
| 4 | Cap. IV, Figura 9 (arquitectura) | Componentes «sobre TEAMSLASH» | La bóveda y los agentes viven en **la PC de Diego** y la oficina solo abre en esa PC | Agregar «PC de la empresa» a la figura y la limitación al Cap. V |
| 5 | Cap. IV, agentes y Figura 11 | Oficina como «página interna» | No se dice si el asesor usa Slack o la oficina | Una cara por rol (flujos v0.2 §2): Slack para el asesor, la oficina para la gerencia |
| 6 | Cap. V, Casos de prueba | «Los casos se ejecutan en diciembre de 2026» | Correcto, pero **no se corrió ninguno** | Correrlos el 22 o el 23 (paquete §3) y que el borrador 6 traiga los números |
| 7 | Cap. IV, costos (modelo v0.3) | El asistente por API, pagado por consumo | El prototipo usa `claude -p` con la suscripción de Diego | Una frase: «en la prueba de concepto se usó una suscripción; en operación se usa la API, cambiando una sola función» |

### 1.1 Más huecos entre el borrador y lo construido (de la guía de defensa de Diego, §5)

- **«Servidor propio»**: la API corre en Railway, que es un servicio administrado. Hay que corregir la palabra.
- **Tabla 17**: la v0.4 quitó el riesgo de Railway, y Railway está caído desde el 10-dic. Hay que volver a ponerlo como riesgo materializado.
- **RQ-03** (registro desde el celular) aparece en la Tabla 6, en el TO-BE y en la Tabla 17, pero no está programado.
- **Rita y Hugo «sin IA»**: cuando las reglas no entienden la frase, usan la IA de Lía. Basta con decirlo así.
- **CP-05**: la corrida oficial usaría las **mismas 70 preguntas** con las que se ajustó el sistema en los tres ensayos. El tribunal lo puede ver como hacer trampa. Propuesta: sumar 10 preguntas nuevas, escritas por Victor, que Diego no vea antes de la corrida.
- **OWASP LLM06** y las reglas de Anthropic no están en las referencias. Hay que verificar la fuente o quitar la mención.
- **Clave vieja**: el borrador la da por resuelta, pero sigue en el historial del repositorio (QA-01 abierto).
- **LOPDP**: la v0.4 perdió la tabla de la ley y la discusión de las transferencias a otro país. Además, la conexión a la base no verifica el certificado.
- **RQ-13**: la Tabla 9 lo da como funcionando, pero no busca por nombre. **RQ-37** no tiene huellas.
- **Resumen, OE4, Cap. III y Cap. V**: los cuatro dan por hecha la validación de dos semanas.

## 2. Lo que está bien y no hay que tocar

- **Marco teórico (Cap. II):** CRM, zona de tolerancia, SECI, RAG y agentes con niveles de autonomía, más estado del arte, TEAMSLASH, normas y discusión crítica. Es lo que pidió la tutora. Solo revisa que **cada teoría se use después** (la zona de tolerancia en la Tabla 21, SECI en la bóveda, RAG en Bruno y los niveles de autonomía en los candados). Si una no reaparece, sobra.
- **Finanzas:** cifras del modelo v0.3, que es el vigente, con los escenarios y el umbral de 1,9 obras. No tocar.
- **Citas:** las 62 obras tienen referencia (cruce del 18-dic).
- **LOPDP y datos:** consistentes con lo construido (RQ-17 y RQ-21).

## 3. Lo que puede salir sobrando («no se maten»)

- RQ-36 y RQ-37 en parte: decirlo en una línea, sin tabla nueva.
- El flujo E (reporte en la tarjeta de Rita): trabajo futuro.
- Anexo 6 (crecimiento a 20 empresas): ya es solo contexto. Si sobra espacio, se queda; si no, se resume.
- El Kano con 7 personas: ya dice que orienta y no generaliza. Bien así; no agregar más.

## 4. Preguntas que te tienes que hacer al leer (para la defensa)

1. ¿Puedo explicar en 30 segundos por qué no es un CRM comercial? (Tabla 13 y el párrafo que la sigue)
2. ¿Puedo decir qué es «validación del diseño en operación experimental controlada» y por qué no es un piloto?
3. Si me preguntan «¿y funcionó en Torvesa?», ¿qué respondo con lo que sí habrá? (CP-01 a CP-05, el usuario y las entrevistas)
4. ¿Por qué 8 agentes y no un solo chatbot? (candados y OWASP)
5. ¿Qué pasa con los datos personales de un cliente desde que llena el formulario hasta que se borran? (RQ-18, 21, 17 y 19; el RQ-19 no está programado)

## 5. Qué hago yo después de tu lectura

- Con tus marcas, el borrador 6 entre el 29 y el 30-dic, como estaba planeado. Lo que se pueda adelantar (OE4, el Cap. V con la opción B y la Figura 9) lo adelanto esta semana si me dices que sí.
- El manual corto del punto 3, si lo apruebas.
