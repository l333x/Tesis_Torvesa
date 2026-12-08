# Arma la presentación v0.5 (reunión virtual con la tutora, 8-dic-2026).
# Uso: python -I -X utf8 armar_v0.5.py  →  2026-12-08_Presentacion_v0.5.html
from pathlib import Path

AQUI = Path(__file__).parent
PALETA = dict(ink="#1B2430", sage="#4E7A5A", sky="#3F6585", copper="#B5652B",
              gold="#E3A35F", brick="#9C3D27", mute="#9A9384", line="#D6CBB5")


def barra_apilada(partes, ancho=864, alto=34):
    """partes: lista de (valor, color). Devuelve un SVG con una barra apilada."""
    total = sum(v for v, _ in partes)
    x, out = 0.0, []
    for v, c in partes:
        w = ancho * v / total
        out.append(f'<rect x="{x:.1f}" y="0" width="{w - 2:.1f}" height="{alto}" fill="{c}" rx="2"/>')
        if w > 34:
            out.append(f'<text x="{x + w / 2 - 1:.1f}" y="{alto / 2 + 6}" text-anchor="middle" '
                       f'font-family="Archivo" font-weight="700" font-size="16" fill="#fff">{v}</text>')
        x += w
    return f'<svg width="{ancho}" height="{alto}" viewBox="0 0 {ancho} {alto}">{"".join(out)}</svg>'


def gantt():
    # Día 0 = lunes 30-nov-2026; día 35 = lunes 4-ene-2027
    X0, PX, W = 214, 18.2, 864
    xd = lambda d: X0 + d * PX
    filas = [
        ("Decisión de la tutora y de Torvesa", [(8, 11, PALETA["copper"], "hasta el vie 11-dic")]),
        ("B · Validación corta en Torvesa", [(14, 19, PALETA["sage"], "in:14 al 18-dic"), (21, 23, "#9DB8A4", "margen")]),
        ("C · Casos de prueba y pruebas simuladas", [(8, 19, PALETA["sky"], "si no hay visto bueno")]),
        ("Borrador 5 a la tutora", [(18, 19, PALETA["ink"], "vie 18-dic")]),
        ("Medición, análisis y redacción", [(23, 24, PALETA["copper"], "left:23-dic"), (26, 35, "#B98A5E", "in:28-dic a 3-ene")]),
    ]
    alto_fila, y0 = 34, 30
    h = y0 + alto_fila * len(filas) + 34
    s = [f'<svg width="{W}" height="{h}" viewBox="0 0 {W} {h}" font-family="Source Sans 3">']
    # días de baja carga
    for a, b in ((24, 26), (31, 33)):
        s.append(f'<rect x="{xd(a):.1f}" y="{y0 - 6}" width="{(b - a) * PX:.1f}" height="{alto_fila * len(filas) + 6}" fill="#E8DDC8" opacity=".7"/>')
    # escala
    for d, t in ((0, "30-nov"), (7, "7-dic"), (14, "14-dic"), (21, "21-dic"), (28, "28-dic"), (35, "4-ene")):
        s.append(f'<line x1="{xd(d):.1f}" y1="{y0 - 6}" x2="{xd(d):.1f}" y2="{y0 + alto_fila * len(filas)}" stroke="{PALETA["line"]}"/>')
        s.append(f'<text x="{xd(d):.1f}" y="{y0 - 12}" text-anchor="{'end' if d == 35 else 'middle'}" font-size="12" fill="#6B7280">{t}</text>')
    for i, (nombre, barras) in enumerate(filas):
        y = y0 + i * alto_fila
        s.append(f'<text x="0" y="{y + 22}" font-size="13.5" font-weight="600" fill="{PALETA["ink"]}">{nombre}</text>')
        for a, b, c, et in barras:
            s.append(f'<rect x="{xd(a):.1f}" y="{y + 8}" width="{(b - a) * PX:.1f}" height="20" rx="3" fill="{c}"/>')
            if et.startswith("in:"):
                s.append(f'<text x="{(xd(a) + xd(b)) / 2:.1f}" y="{y + 22}" text-anchor="middle" font-size="12" font-weight="600" fill="#fff">{et[3:]}</text>')
            elif et.startswith("left:"):
                s.append(f'<text x="{xd(a) - 6:.1f}" y="{y + 23}" text-anchor="end" font-size="12" fill="#3A4452">{et[5:]}</text>')
            else:
                s.append(f'<text x="{xd(b) + 6:.1f}" y="{y + 23}" font-size="12" fill="#3A4452">{et}</text>')
    # HOY y entrega
    s.append(f'<line x1="{xd(8):.1f}" y1="{y0 - 4}" x2="{xd(8):.1f}" y2="{y0 + alto_fila * len(filas) + 4}" stroke="{PALETA["brick"]}" stroke-width="2" stroke-dasharray="4 3"/>')
    s.append(f'<text x="{xd(8):.1f}" y="{y0 + alto_fila * len(filas) + 20}" text-anchor="middle" font-family="Archivo" font-weight="700" font-size="12" fill="{PALETA["brick"]}">HOY 8-dic</text>')
    yd = y0 + alto_fila * len(filas) + 12
    s.append(f'<path d="M{xd(35):.1f} {yd - 8} l8 8 l-8 8 l-8 -8z" fill="{PALETA["ink"]}"/>')
    s.append(f'<text x="{xd(35) - 12:.1f}" y="{yd + 5}" text-anchor="end" font-family="Archivo" font-weight="700" font-size="12" fill="{PALETA["ink"]}">Entrega lun 4-ene</text>')
    s.append(f'<text x="{xd(24.5):.1f}" y="{y0 + alto_fila * len(filas) + 20}" text-anchor="middle" font-size="11" fill="#6B7280">baja carga</text>')
    s.append('</svg>')
    return "".join(s)


req = barra_apilada([(19, PALETA["sage"]), (6, PALETA["sky"]), (1, PALETA["copper"]), (1, PALETA["gold"]),
                     (3, PALETA["brick"]), (2, PALETA["mute"])])
citas = barra_apilada([(75, PALETA["sage"]), (5, PALETA["gold"]), (10, PALETA["brick"])], ancho=520, alto=30)

html = (AQUI / "plantilla_v0.5.html").read_text(encoding="utf-8")
html = html.replace("{{REQ}}", req).replace("{{CITAS}}", citas).replace("{{GANTT}}", gantt())
(AQUI / "2026-12-08_Presentacion_v0.5.html").write_text(html, encoding="utf-8")
print("ok")
