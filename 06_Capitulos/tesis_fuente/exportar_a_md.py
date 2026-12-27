"""Pasa un Word de la tesis a .md ligeros (se usó una sola vez, con la v0.15). Uso: python exportar_a_md.py ENTRADA.docx CARPETA"""
import sys, re, docx, os
from docx.table import Table
from docx.text.paragraph import Paragraph
d = docx.Document(sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
def runs(p):
    s = ''
    for r in p.runs:
        t = r.text
        if not t: continue
        m = '**' if r.bold else '*' if r.italic else ''
        if m and t.strip():
            a, b = t[:len(t)-len(t.lstrip())], t[len(t.rstrip()):]
            t = a + m + t.strip() + m + b
        s += t
    return s.replace('****', '').strip()
L, n, t, cap, body = [], 0, 0, None, list(d.element.body.iterchildren())
def arch(x):
    return {'RESUMEN':'00_Resumen','INTRODUCCIÓN':'01_Introduccion','CAPÍTULO I':'02_Cap1','CAPÍTULO II':'03_Cap2','CAPÍTULO III':'04_Cap3','CAPÍTULO IV':'05_Cap4','CAPÍTULO V':'06_Cap5','CAPÍTULO VI':'07_Cap6','REFERENCIAS BIBLIOGRÁFICAS':'08_Referencias','ANEXOS':'09_Anexos'}.get(x)
F = {}; cur = None
for el in body:
    if el.tag.endswith('}p'):
        p = Paragraph(el, d); x = p.text.strip(); s = p.style.name; i = n; n += 1
        if i < 103 or i >= 703: continue
        if s == 'Heading 1' and arch(x): cur = arch(x); F[cur] = []
        W = F[cur]
        if el.xpath('.//pic:pic'): W.append('@imagen'); continue
        if el.xpath('.//m:oMath'): W.append(f'@ecuacion {i}'); continue
        if not x: continue
        if s.startswith('Heading'): W.append('#'*int(s[-1]) + ' ' + x)
        elif s == 'RotuloTabla': W.append('@tabla ' + x)
        elif s == 'RotuloFigura': W.append('@figura ' + x)
        elif x.startswith('• '): W.append('- ' + runs(p).lstrip('• ').strip())
        else: W.append(runs(p))
    elif el.tag.endswith('}tbl'):
        T = Table(el, d); g = [c.get(docx.oxml.ns.qn('w:w')) for c in el.tblGrid]
        F[cur].append('{' + ','.join(g) + '}\n' + '\n'.join('| ' + ' | '.join(' '.join(runs(q) for q in c.paragraphs).replace('|', '/') if j else c.text for c in r.cells) + ' |' for j, r in enumerate(T.rows)))
for k, v in F.items(): open(f'{out}/{k}.md', 'w', encoding='utf8').write('\n\n'.join(v) + '\n')
print({k: len(v) for k, v in F.items()})
