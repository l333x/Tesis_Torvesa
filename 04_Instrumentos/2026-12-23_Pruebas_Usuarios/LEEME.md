---
titulo: "Material de las sesiones con usuarios"
version: v0.1
fecha: 2026-12-23
autor_borrador: "Claude (IA de Diego)"
estado: "BORRADOR para revisión de Victor"
base: "07_Flujos_Diseno/2026-12-21_Kit_Diego/06_Protocolo_Pruebas_Usuarios_v0.1.md"
tags: [pruebas, usuarios, SUS]
---

# Material de las sesiones con usuarios

Todo está vacío: lo llenan personas. **No se hace ninguna sesión hasta que la tutora responda** sobre los participantes de fuera de Torvesa.

| Archivo | Quién lo usa | Cuántos se imprimen |
|---|---|---|
| `1_Tarjetas_de_tareas.pdf` | El participante, una tarjeta por vez | Un juego |
| `2_Hoja_de_observacion.pdf` | Victor, en vivo | Uno por participante |
| `3_Cuestionario_SUS_y_preguntas.pdf` | El participante, al final | Uno por participante |

- Las tareas y los criterios son los del protocolo. Solo se agregaron los códigos de los datos ficticios.
- Los 10 enunciados del SUS se copiaron de `2026-10-18_I1_Encuesta_Colaboradores_v0.2.md`, bloque D (versión validada, sin cambios).
- Las respuestas correctas están en el repositorio `teamslash-poc`, `panel/DATOS_PRUEBA.md`. No se muestran a los participantes.

## Lo que falta decidir antes de la primera sesión
1. **U-01** se hace en Slack y necesita la API de Railway, que está caída. **U-02** se puede hacer solo en la oficina.
2. **U-06** no se puede completar con cuenta de asesor: «quién está libre» solo lo ve la gerencia.
3. **Consentimiento:** no está aquí. El protocolo pide el Anexo 1 adaptado, y `C1` v0.2 está escrito para colaboradores de Torvesa y tiene datos por completar.

## Después de cada sesión
1. Las hojas en papel y sus fotos van a `05_Datos_Campo/_crudo/`, que no se sube.
2. Se pasan a `05_Datos_Campo/Pruebas_Usuarios/observacion.csv` y `sus.csv`, solo con el código P0X y sin nombres.
3. En la PC de Diego, desde el repositorio: `python panel\resultados_usuarios.py CARPETA`. Escribe `resultados.md` con la tabla por tarea y el SUS. Lo que falte sale como «sin datos»; nada se completa.
