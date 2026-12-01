import csv, io, re, sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
sys.path.insert(0, str(Path(__file__).parent))
from datos_srs import R, DEF, SC, MODULOS  # noqa

D = "F:/Obsidian/Tesis_Torvesa/07_Flujos_Diseno/"
MOD = {m: f"{m}. {n}" for m, n, _ in MODULOS}
MOSCOW = {"Alta": "Must", "Media": "Should", "Baja": "Could", "No entra en esta entrega": "Won't"}
ids = lambda txt: sorted(set(re.findall(r"RQ-\d\d", txt)), key=lambda x: int(x[3:]))
def rango(txt):  # "RQ-28 a RQ-30" -> RQ-28, RQ-29, RQ-30
    for a, b in re.findall(r"RQ-(\d\d) a RQ-(\d\d)", txt):
        txt += " " + " ".join(f"RQ-{i:02d}" for i in range(int(a), int(b) + 1))
    return txt

# registro de cambios, con los RQ afectados en una columna limpia
reg = []
for s in SC:
    reg.append([s[0], "Solicitud de cambio", s[1] + "-2026", s[2], s[3], ", ".join(ids(rango(s[5]))) or "Ninguno", s[4], "Victor y Diego", "SRS 0.1" if s[1] == "22-nov" else "SRS 0.2", "Diego (prototipo)"])
for (n, d, q, c, g) in DEF:
    reg.append([f"DEF-{n:02d}", "Defecto de la revisión formal", "30-nov-2026", "J. S. M. A.", q, ", ".join(ids(rango(d + " " + c))) or d, "Corregido: " + c, "Victor y Diego", "SRS 0.2", "Revisor (confirmó el 1-dic) y Diego"])
reg_cab = ["ID", "Tipo de cambio", "Fecha", "Pedido por", "Qué se pidió o encontró", "RQ afectados", "Decisión", "Quién decidió", "Versión", "Comunicado a"]
toca = {}
for f in reg:
    for rq in f[5].split(", "):
        toca.setdefault(rq, []).append(f[0])

traz_cab = ["ID", "Módulo", "Necesidad de la que sale", "Fuente", "Título", "Requerimiento", "Tipo", "MoSCoW", "Estado",
            "Actor", "Depende de", "Historia de usuario", "Elemento del prototipo", "Criterio de aceptación",
            "Qué dijeron en la validación", "Cambios y defectos que lo tocaron"]
traz = [[r[0], MOD[r[1]], r[10], r[9], r[2], r[3], r[4], MOSCOW[r[5]], r[13], r[7], ", ".join(ids(r[8])) or "Ninguno", r[11], r[12], r[6], r[14],
         ", ".join(toca.get(r[0], [])) or "Ninguno"] for r in R]

for nombre, cab, filas in [("Trazabilidad", traz_cab, traz), ("Registro_Cambios", reg_cab, reg)]:
    with io.open(D + f"2026-12-01_ProyectoFinal_IR_{nombre}_v0.2.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f); w.writerow(cab); w.writerows(filas)

T, A, L = "1B2430", "E8DDC8", "D6CBB5"
wb = Workbook(); wb.remove(wb.active)
borde = Border(bottom=Side(style="thin", color=L))
for titulo, cab, filas, anchos in [("Trazabilidad", traz_cab, traz, [8, 22, 26, 30, 24, 55, 16, 9, 11, 16, 14, 11, 22, 45, 38, 22]),
                                    ("Registro de cambios", reg_cab, reg, [9, 20, 12, 18, 48, 22, 50, 14, 9, 24])]:
    w = wb.create_sheet(titulo); w.append(cab)
    for f in filas: w.append(f)
    for j, a in enumerate(anchos, 1): w.column_dimensions[get_column_letter(j)].width = a
    for c in w[1]:
        c.font = Font(name="Calibri", bold=True, color=T); c.fill = PatternFill("solid", fgColor=A); c.alignment = Alignment(wrap_text=True, vertical="center")
    for row in w.iter_rows(min_row=2):
        for c in row: c.font = Font(name="Calibri", size=10, color=T); c.alignment = Alignment(wrap_text=True, vertical="top"); c.border = borde
    w.freeze_panes = "B2"; w.auto_filter.ref = w.dimensions
wb.save(D + "2026-12-01_Hojas_SRS_TEAMSLASH_v0.2.xlsx")
print(len(traz), len(reg)); print([f[:2] + [f[5]] for f in reg][:8])
