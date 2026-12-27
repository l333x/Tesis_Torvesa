---
titulo: "Control de versiones de la tesis (borradores completos)"
actualizado: 2026-12-23
tipo: referencia
tags: [tesis, versiones, control]
---

# Control de versiones de la tesis

**Regla:**
- Cada borrador completo se guarda con fecha y versión y nunca se sobrescribe.
- Los capítulos fuente son `.md` en `06_Capitulos/` (`AAAA-MM-DD_CapN_..._vX.Y.md`). Cada versión nueva es una copia; lo nuevo va entre `{+ +}` y lo quitado entre `{- -}`.
- El armador acepta esos cambios al generar el Word.
- Ninguna versión que Víctor haya editado se toca.

| Borrador | Fecha | Págs. | Capítulos fuente | Qué cambió | Detalle |
|---|---|---|---|---|---|
| 1 (v0.1) | 2026-11-07 | 55 | I–III v0.3, IV v0.1, V–VI esquema v0.1 | Primer documento completo | Registro de contribuciones, 07-nov |
| 2 (v0.2 / v0.3) | 2026-11-10 | 65 / 66 | IV v0.2 / v0.3, V–VI esquema v0.2 | Finanzas v0.1, FODA, prototipo revisado | Bitácora, 10-nov |
| 3 (v0.1) | 2026-11-16 | 76 | I v0.4, II v0.3, III v0.4, IV v0.4, V–VI v0.3 | Seis capítulos completos, LOPDP, trazabilidad, viabilidad con un cliente, riesgos | `2026-11-16_Cambios_Borrador3.md` |
| 4 (v0.1) | 2026-11-22 | 77 | I v0.5, II v0.4, III v0.5, IV v0.5, V–VI v0.4 | Priorización y backlog (Deberes de IR), DEC-24, validación desde el 30-nov, redacción sin rasgos de IA | `2026-11-22_Cambios_Borrador4.md` |
| 4 (v0.2) | 2026-11-22 | 83 | I v0.6, II v0.5, III v0.6, IV v0.6, V–VI v0.5 | Cada sigla, código y término se explica en su primer uso; al inicio van el control de versiones, la lista de 37 siglas y códigos y el glosario de 17 términos | `2026-11-22_Cambios_Borrador4.md` |
| 4 (v0.3) | 2026-11-23 | 84 | I v0.6, II v0.5, III v0.6, IV v0.7, V–VI v0.6 | Cifras del modelo financiero v0.3 y de la matriz v0.3: firma contada una vez, Premium 270, VAN 380, TIR 25 %, B/C 1,02, VAN Torvesa 13.755, 1 de 22 datos propios de Torvesa y aviso de la regla del 25 % (30,3 %) | `2026-11-23_Cambios_Excel_v0.3.md` |
| 5 (v0.3 a v0.8) | 2026-12-10 a 2026-12-23 | 67 a 73 | Scripts en `fuentes_borrador5/` (`ajustes_v03.py` a `ajustes_v08.py`) | El detalle de cada una está en la bitácora semanal, del 10 al 23 de diciembre | `../11_Planificacion/Bitacora_Semanal.md` |
| 5 (v0.9) | 2026-12-23 | 74 | `fuentes_borrador5/ajustes_v09.py` sobre la v0.8 | 45 de 512 párrafos: precio por escenario, funciones que faltan, ensayo 4 de los agentes, 30 y 33 por confirmar, OE4 como evaluación y forma | `2026-12-23_Cambios_v0.8_a_v0.9_v0.1.md` |
| 5 (v0.10) | 2026-12-23 | 75 | `fuentes_borrador5/ajustes_v10.py` sobre la v0.9 | Costos fijos y variables, punto de equilibrio y Tabla 19 de costo por empresa; las tablas 19 a 24 pasan a 20 a 25 | `2026-12-23_Costos_en_Tesis_de_Negocios_y_v0.10_v0.1.md` |
| 5 (v0.11) | 2026-12-23 | 79 | `fuentes_borrador5/ajustes_v11.py` sobre la v0.10 | Fórmulas de VAN, TIR, B/C y recuperación; Tabla 17 (frente a contratar solo Claude) y Tabla 19 (flujo de caja); las tablas llegan a 27 | `2026-12-23_Cambios_v0.10_a_v0.11_v0.1.md` |
| 5 (v0.12) | 2026-12-24 | 81 | `fuentes_borrador5/ajustes_v12.py` sobre la v0.11 | Estado de resultados, sensibilidad, TIR de Torvesa y coherencia; las tablas llegan a 29 | `2026-12-24_Cambios_v0.11_a_v0.12_v0.1.md` |
| 5 (v0.13) | 2026-12-27 | 81 | `fuentes_borrador5/ajustes_v13.py` sobre la v0.12 | Justificación de la tasa de 15 % (Tapia García, 2019, nueva en referencias), fórmula del punto de equilibrio, estado al 27-dic, carta de Torvesa sin contradicción, 30 y 33 por confirmar en el cap. I y tablas cortas sin partir. Modelo financiero v0.4 con la hoja 11 Sensibilidad (mismas cifras) | Bitácora, 27-dic |
| 5 (v0.14) | 2026-12-27 | 82 | `fuentes_borrador5/ajustes_v14.py` sobre la v0.13 | Tabla 17 con dos proveedores de Ecuador, hora de mercado, valor de una obra frente al INEC, Figura 13 nueva (la 13 y la 14 pasan a 14 y 15), límite hallado en la protección de datos y cuatro referencias. Mismas cifras del modelo | Bitácora, 27-dic, segunda parte |
| 5 (v0.15) | 2026-12-27 | 85 | `fuentes_borrador5/ajustes_v15.py` sobre la v0.14 | Qué separa a un agente de un flujo, agentes en empresas pequeñas y en la construcción, orden de lo desarrollado, instalación en una sola computadora con costos y consumo de la IA, y ocho referencias. Misma numeración de tablas y figuras |
| 6 (v0.1) | 2026-12-27 | 88 | `tesis_fuente/0*.md` | Reescritura: bóveda y oficina de agentes al centro, TEAMSLASH como antecedente, sin 15 minutos ni cotización | `2026-12-27_Cambios_Borrador5_a_6_v0.1.md` |
| **B6 v0.2** | 2026-12-27 | `2026-12-27_Tesis_Borrador6_v0.2` (97 páginas). Correcciones de Victor a la v0.1, ver `2026-12-27_Cambios_v0.1_a_v0.2.md` | Vigente |  |  |

## Regla de claridad (desde la v0.2 del borrador 4)
La tesis tiene que entenderse sin conocer el proyecto. Por eso:
- **Siglas y códigos:** cada sigla o código (M1–M6, RQ, CP, CU, OE, TEAMSLASH, AS-IS/TO-BE, SHA-256, VAN/TIR…) se explica entre paréntesis la primera vez que aparece en el cuerpo, y además va en la "Lista de siglas, abreviaturas y códigos".
- **Términos técnicos:** cada término (backlog, sprint, bóveda, línea base, fuga, prueba de concepto, validación…) va en el "Glosario de términos".
- **Códigos internos:** DEC-xx, A1–A47 y los nombres de archivos no van en el cuerpo del texto. Solo aparecen dentro de las marcas amarillas, que desaparecen en la versión final.
- **Armado:** se hace con `armar_borrador4b.py` (scratchpad del 22-nov); la v0.3 usó la copia `armar_borrador4c.py` (scratchpad del 23-nov), que llena el número de páginas con Word. Para un borrador nuevo: copiarlo, cambiar FUENTES y FECHA, y sumar una fila al control de versiones dentro del armador y en esta tabla.
