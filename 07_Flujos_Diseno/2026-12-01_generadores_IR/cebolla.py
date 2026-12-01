import sys
sys.path.insert(0, "F:/Obsidian/Tesis_Torvesa/99_Scripts/gestion")
from diagramas import _guardar, plt  # noqa
from matplotlib.patches import Circle, FancyBboxPatch

TINTA, COBRE, GRIS = "#1B2430", "#B5652B", "#5A6270"
COL = ["#1B2430", "#C9D3DF", "#E4E9F0", "#F3EEE4"]
fig, ax = plt.subplots(figsize=(12, 6.6)); ax.set_xlim(0, 24); ax.set_ylim(0, 13.2); ax.axis("off")
cx, cy = 6.6, 6.3
radios = [6.1, 4.55, 3.0, 1.35]
for r, c in zip(radios, COL[::-1]):
    ax.add_patch(Circle((cx, cy), r, fc=c, ec=COBRE, lw=1.3))
ax.text(cx, cy + 0.15, "TEAMSLASH", ha="center", va="center", color="white", fontsize=12, fontweight="bold")
ax.text(cx, cy - 0.45, "el sistema", ha="center", va="center", color="#D6CBB5", fontsize=9)

def n(x, y, t, tam=10):
    ax.text(x, y, t, ha="center", va="center", fontsize=tam, color=TINTA, fontweight="bold")
for num, (x, y) in zip("1234", [(cx, cy + 0.95), (cx, cy + 2.55), (cx, cy + 4.1), (cx, cy + 5.6)]):
    pass
# anillo 2: quienes lo usan (radio 1.35 a 3.0)
n(cx - 1.75, cy + 1.45, "Coordinadores\ncomerciales", 9); n(cx + 1.85, cy + 1.3, "Gerencia", 9.5)
n(cx - 1.8, cy - 1.4, "Quien\ncotiza", 9.5); n(cx + 1.75, cy - 1.45, "Clientes\n(formulario)", 9)
# anillo 3: empresa y proyecto (3.0 a 4.55)
n(cx - 2.65, cy + 2.75, "Otros\ncompañeros", 9.5); n(cx + 2.65, cy + 2.75, "Victor\ny Diego", 9.5)
n(cx, cy - 3.75, "Tutora y docente", 9.5)
# anillo 4: entorno (4.55 a 6.1)
n(cx - 3.8, cy - 4.0, "Control de\ndatos (ley)", 9); n(cx + 3.85, cy - 4.0, "Proveedores\nde servicios", 9)
n(cx, cy + 5.25, "Usuarios de otras" + chr(10) + "empresas que validaron", 9.5)
for i, (r_in, r_out) in enumerate([(0, 1.35), (1.35, 3.0), (3.0, 4.55), (4.55, 6.1)]):
    yy = cy - (r_in + r_out) / 2 if i else cy - 0.95
    ax.add_patch(Circle((cx + 0.0, cy - (r_in + r_out) / 2 if i else cy - 1.0), 0.0))
# leyenda a la derecha
ley = [
 ("1", "El sistema", "Formulario, avisos al equipo, fichas de clientes y registro de lo que pasa."),
 ("2", "Quienes lo usan todos los días", "Los coordinadores reciben el aviso y toman la solicitud, la gerencia asigna y lee el reporte, quien cotiza usa las plantillas y el cliente llena el formulario."),
 ("3", "La empresa y el proyecto", "No lo usan a diario, pero les sirve o lo deciden: los compañeros que buscan el historial de un cliente, nosotros que lo construimos y la tutora y el docente que lo revisan."),
 ("4", "Los de afuera", "No lo usan, pero ponen reglas o condiciones: la ley de protección de datos, los servicios de mensajería, IA y servidores, y las 2 personas de otras empresas que lo validaron."),
]
y = 12.2
ax.text(13.6, y + 0.55, "Cómo se lee: del centro hacia afuera, cada anillo está más lejos del uso diario", fontsize=10.5, color=GRIS)
for num, tit, txt in ley:
    y -= 0.55
    ax.add_patch(Circle((14.0, y - 0.55), 0.38, fc=COL[int(num) - 1] if num != "1" else TINTA, ec=COBRE, lw=1.2))
    ax.text(14.0, y - 0.55, num, ha="center", va="center", fontsize=11, fontweight="bold", color="white" if num == "1" else TINTA)
    ax.text(14.7, y - 0.3, tit, fontsize=11.5, fontweight="bold", color=TINTA, va="center")
    import textwrap
    lineas = textwrap.wrap(txt, 62)
    for k, l in enumerate(lineas):
        ax.text(14.7, y - 0.85 - k * 0.48, l, fontsize=9.8, color=GRIS, va="center")
    y -= 0.85 + len(lineas) * 0.48 + 0.25
# números en los anillos
for num, rr in [("2", 2.2), ("3", 3.8), ("4", 5.35)]:
    ax.add_patch(Circle((cx + rr * 0.0, cy - rr), 0.0))
_guardar(fig, "F:/Obsidian/Tesis_Torvesa/07_Flujos_Diseno/2026-12-01_Cebolla_Interesados_v0.2.png")
print("ok")
