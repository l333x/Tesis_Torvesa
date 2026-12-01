import csv, io, sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
sys.path.insert(0, str(Path(__file__).parent))
from datos_srs import R, DEF, SC, MODULOS  # noqa

D = "F:/Obsidian/Tesis_Torvesa/07_Flujos_Diseno/"
MOD = {m: f"{m}. {n}" for m, n, _ in MODULOS}
traz_cab = ["ID", "Módulo", "Necesidad de la que sale", "Quién lo pidió o de dónde sale", "Requerimiento", "Tipo", "Prioridad",
            "Actor", "Depende de", "Historia de usuario", "Dónde se ve en el prototipo", "Criterio de aceptación", "Estado",
            "Qué dijeron en la validación", "Cambio por la revisión formal"]
traz = [[r[0], MOD[r[1]], r[10], r[9], f"{r[2]}: {r[3]}", r[4], r[5], r[7], r[8], r[11], r[12], r[6], r[13], r[14], r[15]] for r in R]
reg_cab = ["N.º", "Fecha", "Pedido por", "Qué se pidió", "Qué toca", "Decisión", "Quién decidió", "Versión donde quedó", "A quién se comunicó"]
reg = [[s[0], s[1] + "-2026", s[2], s[3], s[5], s[4], "Victor y Diego", "SRS 0.1" if s[1] == "22-nov" else "SRS 0.2", "Diego (prototipo)"] for s in SC]
reg += [[f"Defecto {n}", "30-nov-2026", "Revisión formal (J. S. M. A.)", q, d, "Aceptado: " + c, "Victor y Diego", "SRS 0.2", "Revisor (confirmó el 1-dic) y Diego"] for (n, d, q, c, g) in DEF]
for nombre, cab, filas in [("Trazabilidad", traz_cab, traz), ("Registro_Cambios", reg_cab, reg)]:
    with io.open(D + f"2026-12-01_ProyectoFinal_IR_{nombre}_v0.2.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f); w.writerow(cab); w.writerows(filas)

T, A, L = "1B2430", "E8DDC8", "D6CBB5"
wb = Workbook(); ws = wb.active; ws.title = "Cómo leer"
lineas = [("Trazabilidad y registro de cambios · TEAMSLASH · SRS versión 0.2", 14, True),
 ("Victor Segura Heredia y Diego Bermeo · Ingeniería de Requerimientos, Usabilidad y UX · UPS · 1 de diciembre de 2026", 11, False), ("", 11, False),
 ("Hoja Trazabilidad: una fila por cada uno de los 32 requerimientos. Se lee de izquierda a derecha: de qué necesidad sale, quién lo pidió, qué dice, en qué historia y en qué parte del prototipo está, cómo se prueba y qué dijeron las personas que lo validaron.", 11, False),
 ("Hoja Registro de cambios: los 6 pedidos de cambio de los usuarios y los 12 defectos de la revisión formal, con lo que se decidió y en qué versión quedó.", 11, False), ("", 11, False),
 ("Prioridad: Alta = sin esto el sistema no sirve. Media = debería estar. Baja = entra si alcanza el tiempo. No entra en esta entrega = definido, pero se construye después.", 11, False),
 ("Estado: Validado = lo revisó una persona que hace este trabajo. Propuesto = todavía no. Postergado = quedó para después.", 11, False),
 ("C. A. R. S. y A. C. son las 2 personas de otras empresas que validaron el sistema. J. S. M. A. es el compañero que hizo la revisión formal. Solo van iniciales.", 11, False),
 ("Para abrirlo en Google Sheets: subir el archivo a Google Drive y elegir Abrir con Hojas de cálculo de Google.", 11, False)]
for i, (t, s, b) in enumerate(lineas, 1):
    c = ws.cell(i, 1, t); c.font = Font(name="Calibri", size=s, bold=b, color=T); c.alignment = Alignment(wrap_text=True, vertical="top")
ws.column_dimensions["A"].width = 120
borde = Border(bottom=Side(style="thin", color=L))
for titulo, cab, filas, anchos in [("Trazabilidad", traz_cab, traz, [8, 22, 26, 30, 60, 16, 12, 16, 16, 12, 22, 45, 11, 38, 30]),
                                    ("Registro de cambios", reg_cab, reg, [10, 12, 22, 48, 26, 50, 14, 12, 24])]:
    w = wb.create_sheet(titulo); w.append(cab)
    for f in filas: w.append(f)
    for j, a in enumerate(anchos, 1): w.column_dimensions[get_column_letter(j)].width = a
    for c in w[1]:
        c.font = Font(name="Calibri", bold=True, color=T); c.fill = PatternFill("solid", fgColor=A); c.alignment = Alignment(wrap_text=True, vertical="center")
    for row in w.iter_rows(min_row=2):
        for c in row: c.font = Font(name="Calibri", size=10, color=T); c.alignment = Alignment(wrap_text=True, vertical="top"); c.border = borde
    w.freeze_panes = "B2"; w.auto_filter.ref = w.dimensions
wb.save(D + "2026-12-01_Hojas_SRS_TEAMSLASH_v0.2.xlsx")
print(len(traz), len(reg))
