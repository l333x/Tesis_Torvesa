# Figura 12 del borrador 5 v0.4: recorrido de un pedido en la oficina de agentes.
# Uso: python figura_oficina.py salida.png
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / '99_Scripts' / 'gestion'))
import diagramas as D

fig, ax = D._lienzo(12.4, 3.3)
pasos = [
    ('1. La persona\nescribe un pedido', D.AZUL),
    ('2. Entrada:\ncuenta y rol', D.AZUL),
    ('3. Lía entiende\ny reparte (IA)', D.AZUL),
    ('4. El agente usa\nsolo sus funciones', D.AZUL),
    ('5. Revisión: sin datos\npersonales ni precios', D.AZUL),
    ('6. Una persona\nrevisa y aprueba', D.COBRE),
]
w, h, y, gap = 1.75, 1.15, 1.55, 0.33
for i, (t, c) in enumerate(pasos):
    x = 0.15 + i * (w + gap)
    D._caja(ax, x, y, w, h, t, fondo=c, tam=9)
    if i < len(pasos) - 1:
        D._flecha(ax, x + w + 0.02, y + h / 2, x + w + gap - 0.02, y + h / 2)
cand = [(2, 2, 'Candado 1 · tarea\nsi no le toca, deriva'), (3, 3, 'Candado 2 · permisos\nen el código, no en la IA'), (4, 4, 'Candado 3 · revisión\nantes y después de la IA')]
for a, b, t in cand:
    x0 = 0.15 + a * (w + gap); x1 = 0.15 + b * (w + gap) + w
    ax.plot([x0 + 0.05, x1 - 0.05], [1.32, 1.32], color=D.GRIS, lw=1.2)
    ax.text((x0 + x1) / 2, 0.95, t, ha='center', va='center', fontsize=8.5, color=D.GRIS)
ax.text(0.15, 3.05,'Cada pedido pasa por tres candados antes de llegar a una persona', fontsize=11.5, color=D.AZUL, family='Poppins', fontweight='bold')
ax.text(12.2, 0.3, 'Queda en la actividad: cuenta, agente y tipo de pedido, sin el texto', ha='right', fontsize=8, color=D.GRIS, style='italic')
D._guardar(fig, sys.argv[1])
print(sys.argv[1])
