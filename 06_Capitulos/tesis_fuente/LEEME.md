# Tesis en formato ligero (desde el borrador 6)

La tesis se edita aquí, en `.md`, y el Word se arma con un comando. No se edita el Word ni se vuelven a usar `armar_borrador5.py` ni `ajustes_v*.py`.
Si Victor edita el Word, sus cambios se pasan primero a estos `.md`.

## Dónde está cada cosa
| Archivo | Contenido |
|---|---|
| `00_Resumen.md` | Resumen y abstract (máximo 250 palabras) |
| `01_Introduccion.md` | Qué es la oficina, diferencia con Claude, Gemini o Muse, dónde quedan los datos |
| `02_Cap1.md` | Contexto, problema, evidencias, delimitación, justificación, viabilidad, objetivos (OE1 a OE5), preguntas (PO1 a PO4), metas (M1 a M6), alcance |
| `03_Cap2.md` | Teorías, estado del arte, antecedente propio TEAMSLASH, leyes, discusión crítica |
| `04_Cap3.md` | Tipo, enfoque, ciencia del diseño, Design Thinking, Scrum, participantes, instrumentos, procedimiento, variables, análisis, ética |
| `05_Cap4.md` | Diagnóstico, preguntas y decisiones, requisitos, procesos, componentes, agentes, bóveda, respaldo, opiniones, costos y finanzas, riesgos |
| `06_Cap5.md` | Prototipo, casos CP-01 a CP-03, resultados, metas, zonas de tolerancia, prueba de uso, cumplimiento, limitaciones |
| `07_Cap6.md` | Conclusiones por objetivo, respuestas a las preguntas, recomendaciones |
| `08_Referencias.md`, `09_Anexos.md` | Una referencia o un anexo por párrafo |
| `figuras.py` | Dibuja 11 figuras; las otras 6 son capturas o imágenes en `figuras/` |

## Cómo se hace un cambio
1. `grep -n "palabra" 0*.md` y leer solo ese párrafo.
2. Editar el párrafo. Las tablas y figuras se nombran `[T:clave]` y `[F:clave]`: el número se pone solo.
3. `python -X utf8 comprobar.py` avisa palabras vetadas, citas sin referencia y claves mal escritas.
4. `python -X utf8 construir.py ../AAAA-MM-DD_Tesis_Borrador6_vX.Y.docx "BORRADOR 6 PARA REVISIÓN · fecha"` (versión nueva; no sobrescribe).
5. PDF con índices: `../fuentes_borrador5/exportar_v04.ps1 -f <ruta completa del docx>`.
Python: `F:\IA\venvs\tesis_rag\Scripts\python.exe`. `construir.py` necesita `../2026-12-27_Tesis_Borrador5_v0.15.docx`: de ahí salen la portada, los estilos y las fórmulas.

## Si cambia un dato, revisar también
| Dato | Dónde se repite |
|---|---|
| 27 de 32 requisitos | 00, 04, 05, 06, 07 |
| Cuatro personas en la prueba de uso | 00, 02, 04, 06, 07 |
| VAN 380, B/C 1,17 (1,02 si se dividen ingresos para egresos), 2 obras al año | 05, 07 |
| Nombres de los agentes | 05, 06 y `figuras.py` (componentes, candados) |
| Oficina sin claves "se está haciendo al 27 de diciembre" y capturas viejas | 05 (Quién usa cada parte, `agentes`, `oficina`), 06 (`deriva`) |
| 34 de 35, 21 de 21, 14 de 14 | 04, 05, 06 |
| 30 colaboradores y 33 clientes (por confirmar) | 02, 04 |
| Resultados de los casos | 06 (texto, `pruebas`, `objetivos`), 07, 00 |

## Reglas de Victor (27-dic-2026)
- TEAMSLASH es solo el antecedente (cap. II). El centro es la bóveda y la oficina de agentes.
- No se escribe: 15 minutos, cotización, vendedor, asesor, plataforma, "divide la jornada", ni se manda al lector a otro capítulo.
- Se escribe: propuesta, encargado, colaborador, responsable. El plazo lo fija la gerencia.
- Se escribe en primera persona: nosotros, nuestro proyecto. No "este trabajo" ni "los autores".
- La oficina central se presenta sin usuarios ni roles, para 3 a 5 personas de dirección. Los encargados usan la página de atención al cliente con su número (001, 002, 003). Los roles solo se proponen para empresas grandes.
- Notas de tablas y figuras: una línea. Lo que haya que explicar va en el texto.
- Fórmulas: `@formula VAN = frac{a}{b}` (se escriben con x_1 y (1+i)^2).
- El resumen no lleva VAN ni TIR. Los objetivos van en una línea, sin paréntesis.
- Cada teoría dice qué es, para qué nos sirvió y qué mejora.
