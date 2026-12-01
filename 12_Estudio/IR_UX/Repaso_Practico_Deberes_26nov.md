---
title: Repaso práctico IR para el examen del 26-nov (sale de los Deberes 1 y 2)
fecha: 2026-11-26
tags: [estudio, examen, requerimientos, historias-de-usuario, spikes, practica]
---

# Repaso práctico IR, 26-nov (examen a las 17:00)

Los audios están en `Desktop\TESIS\05_Clases_UPS\Estudio examenes nov-2026\Audios_IR_repaso_26nov` (9 audios de 2 a 3 minutos). Escucha el audio, llena el bloque y revisa las respuestas al final.

## Tarjetas de memoria (las que más se olvidan)

| Tema | Respuesta | Truco |
|---|---|---|
| 5 etapas IR | Elicitación, Análisis, Especificación, Validación, Gestión | **E-A-E-V-G**: *El Analista Escribe, Valida y Gestiona* |
| 6 etapas (clase VVG) | las 5 + **Verificación** (entre Validación y Gestión) | si dice «seis», agrega verificación |
| SDLC, 7 fases | Planificación, Requerimientos, Diseño, Implementación, Pruebas, Despliegue, Mantenimiento | *Primero Requiero Diseñar, Implementar, Probar, Desplegar y Mantener* |
| SADAC (control de cambios) | **S**olicitud, **A**nálisis de impacto, **D**ecisión (aprobar, rechazar, diferir), **A**ctualización, **C**omunicación | diferir ≠ rechazar |
| 5 fuentes | Personas, Documentos, Sistemas existentes, Contexto, Mercado | **P-D-S-C-M**, y triangular |
| 3 métodos base | Entrevista (profundidad), Encuesta (amplitud), Observación (realidad) | ninguno basta solo |
| 4 técnicas extra | Lluvia de ideas, Grupo focal (6 a 10), Análisis de documentos, Prototipos | documentos = clave para los RNF |
| Plantilla HU | Como [rol] quiero [acción] para [beneficio] | rol, no nombre (Cohn) |
| INVEST | Independiente, Negociable, Valiosa, Estimable, Pequeña, Testeable | Bill Wake |
| Criterio de aceptación | Dado (contexto) / Cuando (acción) / Entonces (resultado medible) | 1 normal + 1 de error |
| Historia técnica | «Como equipo de desarrollo, queremos…»: infraestructura, refactor, deuda técnica | construir |
| Spike | investigación con **tiempo límite** para resolver una incertidumbre | averiguar |
| Partes de un spike | pregunta, tiempo límite, alcance, opciones, criterio de terminado | |
| Puntos de historia | 1, 2, 3, 5, 8, 13; miden complejidad y riesgo, **no horas** | |
| MoSCoW | Must, Should, Could, Won't; Must ≤ 60 % del esfuerzo | |
| Validación / Verificación | ¿producto correcto? con cliente / ¿bien escrito? interno (3 C: claridad, completitud, coherencia) | vaLIdación = cLIente |

## Bloque A. Llenar los espacios (teoría)

1. Las 5 etapas de la IR son: ________, ________, ________, ________ y ________.
2. La priorización forma parte de la etapa de ________.
3. Las 7 fases del SDLC son: ________, ________, ________, ________, ________, ________ y ________.
4. Corregir un error en producción cuesta ____ veces más que en requerimientos.
5. Las 5 fuentes de información son: ________, ________, ________, ________ y ________. El SWEBOK recomienda ________ las fuentes.
6. La entrevista puede ser ________, ________ o ________. Se cierra con una ________ validada.
7. La observación muestra lo que el usuario ________, no lo que ________. Puede ser ________ o ________.
8. El grupo focal reúne de ____ a ____ personas con un ________ neutral.
9. La regla principal de la lluvia de ideas es ________ antes que ________.
10. SADAC significa: S ________, A ________, D ________, A ________, C ________.
11. En la decisión de un cambio hay 3 opciones: ________, ________ o ________.
12. La trazabilidad hacia atrás va al ________; hacia adelante, al ________, el ________ y la ________.
13. La plantilla de historia es: Como ________ quiero ________ para ________.
14. INVEST: I ________, N ________, V ________, E ________, S ________, T ________. La propuso ________.
15. Si una historia no cumple la S de INVEST, es una ________ y se debe ________.
16. Los criterios de aceptación usan el formato ________ / ________ / ________.
17. Un spike es una ________ para resolver una ________ y siempre tiene ________.
18. Los puntos de historia miden ________ y ________, no ________.
19. En MoSCoW, los Must no deben pasar del ____ % del esfuerzo.
20. Validación responde a «¿construimos el producto ________?»; verificación, a «¿lo construimos ________?».

## Bloque B. Corregir requerimientos mal escritos (como la Tabla 5 del Deber 1)

Di qué punto falla y reescríbelo con «el sistema debe», un verbo y una medida.

1. «El sistema debe ser rápido al cargar el catálogo.»
2. «La app debe usar Firebase para guardar los pedidos.»
3. «El sistema debe registrar al cliente, enviarle un correo y generar su factura.»
4. «La interfaz debe ser amigable para los adultos mayores.»
5. «El sistema debe ser seguro.»

## Bloque C. Historias de usuario (caso tipo examen)

**Caso:** una cafetería universitaria quiere una app donde los estudiantes pidan y paguen antes de llegar, el cajero vea los pedidos y el administrador vea las ventas del día.

1. Escribe 3 historias con roles distintos.
2. Evalúa una con INVEST, letra por letra.
3. Escribe 2 criterios Dado/Cuando/Entonces para esa historia (uno normal y uno de error).
4. Esta historia es una épica: «Como estudiante quiero pedir, pagar con tarjeta y calificar mi pedido para ahorrar tiempo». Divídela.
5. Escribe un spike y una historia técnica para el caso.
6. Clasifica tus historias con MoSCoW y justifica cada una en una línea.

---

## Respuestas

### Bloque A
1. Elicitación, Análisis, Especificación, Validación, Gestión.
2. Análisis.
3. Planificación, Requerimientos, Diseño, Implementación, Pruebas (testing), Despliegue, Mantenimiento.
4. 100 (regla 1-10-100; diseño 5x, implementación 10x, pruebas 20x).
5. Personas, documentos, sistemas existentes, contexto (observación), mercado; triangular.
6. Estructurada, semiestructurada o abierta; síntesis.
7. Hace; dice que hace; pasiva o participante.
8. 6 a 10; moderador.
9. Cantidad antes que calidad (y no criticar, construir sobre otras ideas, registrar todo).
10. Solicitud, Análisis de impacto, Decisión, Actualización, Comunicación.
11. Aprobar, rechazar o diferir.
12. Origen (necesidad y stakeholder); diseño, código y prueba.
13. Rol, funcionalidad, beneficio.
14. Independiente, Negociable, Valiosa, Estimable, Pequeña (Small), Testeable; Bill Wake.
15. Épica; dividir.
16. Dado / Cuando / Entonces.
17. Investigación; incertidumbre; tiempo límite.
18. Complejidad y riesgo; horas.
19. 60 %.
20. Correcto; correctamente.

### Bloque B
1. Falla inequívoco y verificable («rápido»). → «El sistema debe mostrar el catálogo en 2 segundos o menos en el 95 % de las cargas.»
2. Falla apropiado: impone diseño (tecnología). → «El sistema debe guardar cada pedido de forma persistente y permitir consultarlo por número.»
3. Falla singular: 3 capacidades con «y». → RF-01 registrar al cliente; RF-02 enviar correo de confirmación en 1 minuto o menos; RF-03 generar la factura.
4. Falla inequívoco y verificable («amigable»). → «El 90 % de los usuarios mayores de 60 años debe completar un pedido en 3 minutos o menos, con letra de 16 pt o más.»
5. Falla verificable y completo. → «Solo deben entrar cuentas individuales autorizadas, y cada acción debe quedar registrada con la cuenta que la hizo.» (igual que RNF-03 del Deber 1)

### Bloque C (modelo de respuesta)
1. Historias:
   - HU-01: Como **estudiante**, quiero pedir mi café desde la app antes de llegar, para no hacer fila entre clases.
   - HU-02: Como **cajero**, quiero ver los pedidos nuevos en orden de llegada, para prepararlos en el orden correcto.
   - HU-03: Como **administrador**, quiero ver el total de ventas del día, para cuadrar la caja al cierre.
2. INVEST de HU-01: I sí (se prueba con un menú cargado a mano); N sí (el horario de retiro se negocia); V sí (ahorra la fila); E sí (es un formulario y un registro); S sí (cabe en un sprint); T sí (tiene criterios medibles).
3. Criterios de HU-01:
   - Dado que elegí un producto disponible, cuando confirmo el pedido, entonces recibo un número de pedido y la hora estimada de retiro en 5 segundos o menos.
   - Dado que el producto se agotó, cuando intento pedirlo, entonces la app me avisa que no hay y no registra el pedido.
4. División de la épica: HU-04a pedir el producto; HU-04b pagar con tarjeta; HU-04c calificar el pedido. Cada una con su propio «para…».
5. Spike: «Como equipo de desarrollo, necesitamos probar durante 1 día si la pasarela de pago X acepta tarjetas de bancos ecuatorianos con 10 pagos de prueba, para decidir entre X e Y.» Terminado: tabla de resultados y decisión escrita. Historia técnica: «Como equipo de desarrollo, queremos crear la base de datos de productos y pedidos, para que las historias de pedido y de ventas usen los mismos datos.»
6. MoSCoW: HU-01 Must (sin pedido no hay sistema); HU-02 Must (sin esto nadie prepara el pedido); HU-03 Should (la caja se puede cuadrar a mano unos días); calificar Could (agrada, pero no es necesaria); pago con tarjeta Should o Won't según el spike. Must ≤ 60 %.

## Prompts para NotebookLM (cuaderno IR), si te queda cupo

En «Personalizar» del Resumen de audio, con formato **Breve**, pega uno por vez:

1. «En español de Ecuador, explica en menos de 5 minutos las historias de usuario: plantilla Como/Quiero/Para con rol específico, INVEST letra por letra y criterios Dado/Cuando/Entonces con un caso normal y uno de error. Usa ejemplos de una constructora que recibe pedidos de cotización por la web.»
2. «Explica en menos de 5 minutos la diferencia entre historia técnica y spike, las 5 partes de un spike (pregunta, tiempo límite, alcance, opciones, criterio de terminado) y cómo dividir una épica en historias pequeñas.»
3. «Haz un repaso tipo concurso de 4 minutos: las 5 etapas de la IR, las 7 fases del SDLC, las 5 fuentes de información, los 3 métodos base de elicitación y los 5 pasos del control de cambios (Solicitud, Análisis de impacto, Decisión, Actualización, Comunicación). Pregunta y deja una pausa antes de cada respuesta.»
