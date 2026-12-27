"""Arma el Word de la tesis con los .md de esta carpeta.
Uso: python -X utf8 construir.py ../AAAA-MM-DD_Tesis_Borrador6_vX.Y.docx "BORRADOR 6 ..."
Toma de la v0.15 la portada, los índices, los estilos y las fórmulas. No sobrescribe una salida que ya existe, salvo con --otra-vez."""
import sys, re, copy, os, glob, docx
from docx.shared import Emu
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls
AQUI = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.join(AQUI, '..', '2026-12-27_Tesis_Borrador5_v0.15.docx')
sal, rot = sys.argv[1], sys.argv[2]
if os.path.exists(sal) and '--otra-vez' not in sys.argv: sys.exit('Ya existe: usa otro número de versión')
d = docx.Document(BASE); P = d.paragraphs; B = d.element.body
E = {k: P[i]._p for k, i in dict(resumen=103, p=104, cap=115, h1=116, h2=117, vin=123, vacio=206, nota=207, rt=205, rf=310, ref=607, anexo=689, img=311).items()}
E = {k: copy.deepcopy(v) for k, v in E.items()}; EQ = {i: copy.deepcopy(P[i]._p) for i in (499, 500, 502, 504, 505)}
P[11].runs[0].text = rot
for r in P[11].runs[1:]: r.text = ''
sec, fin = P[109]._p, P[703]._p
# borra el cuerpo viejo y deja portada, índices, salto de sección e índices de tablas y figuras
ini = P[103]._p; el = ini
while el is not None and el is not fin:
    sig = el.getnext()
    if el is not sec: B.remove(el)
    el = sig
txt = {os.path.basename(f)[:-3]: open(f, encoding='utf8').read() for f in sorted(glob.glob(os.path.join(AQUI, '0*.md')))}
nT, nF = {}, {}
for k in txt:
    for t, c in re.findall(r'^@(tabla|figura) (\S+) \|', txt[k], re.M):
        D = nT if t == 'tabla' else nF
        if c in D: sys.exit('clave repetida ' + c)
        D[c] = len(D) + 1
def refs(s):
    s = re.sub(r'\[T:(\w+)\]', lambda m: f'Tabla {nT[m[1]]}', s); return re.sub(r'\[F:(\w+)\]', lambda m: f'Figura {nF[m[1]]}', s)
def run(p, t, b=False, i=False, sz=None):
    r = OxmlElement('w:r'); pr = OxmlElement('w:rPr')
    if b: pr.append(OxmlElement('w:b'))
    if i: pr.append(OxmlElement('w:i'))
    if sz: z = OxmlElement('w:sz'); z.set(qn('w:val'), str(sz)); pr.append(z)
    if len(pr): r.append(pr)
    x = OxmlElement('w:t'); x.text = t; x.set(qn('xml:space'), 'preserve'); r.append(x); p.append(r)
def rico(p, s, sz=None):
    for m in re.finditer(r'\*\*(.+?)\*\*|\*(.+?)\*|([^*]+)', s):
        if m[1]: run(p, m[1], b=True, sz=sz)
        elif m[2]: run(p, m[2], i=True, sz=sz)
        else: run(p, m[3], sz=sz)
def nuevo(k, s='', sz=None):
    p = copy.deepcopy(E[k])
    for c in list(p):
        if c.tag != qn('w:pPr'): p.remove(c)
    if s: rico(p, s, sz)
    return p
def titulo(k, s, nivel=2):
    p = copy.deepcopy(E[k]); r = [c for c in p if c.tag == qn('w:r')][0]
    for c in list(p):
        if c.tag in (qn('w:bookmarkStart'), qn('w:bookmarkEnd')) or (c.tag == qn('w:r') and c is not r): p.remove(c)
    for c in list(r):
        if c.tag == qn('w:lastRenderedPageBreak'): r.remove(c)
    r.find(qn('w:t')).text = s; r.find(qn('w:t')).set(qn('xml:space'), 'preserve')
    if nivel > 2: p.pPr.find(qn('w:pStyle')).set(qn('w:val'), f'Ttulo{nivel}')
    return p
def tabla(b):
    L = b.split('\n'); w = [int(x) for x in L[0].strip('{}').split(',')]
    filas = [[c.strip() for c in l.strip().strip('|').split('|')] for l in L[1:] if l.strip()]
    for f in filas:
        if len(f) != len(w): sys.exit(f'columnas distintas: {f}')
    x = f'<w:tbl {nsdecls("w")}><w:tblPr><w:tblW w:w="0" w:type="auto"/><w:tblLayout w:type="fixed"/><w:tblLook w:val="04A0"/></w:tblPr><w:tblGrid>' + ''.join(f'<w:gridCol w:w="{a}"/>' for a in w) + '</w:tblGrid></w:tbl>'
    t = parse_xml(x); n = len(filas)
    for i, f in enumerate(filas):
        tr = parse_xml(f'<w:tr {nsdecls("w")}><w:trPr><w:cantSplit/>{"<w:tblHeader/>" if i == 0 else ""}</w:trPr></w:tr>')
        bd = lambda a, si: f'<w:{a} w:val="single" w:sz="6" w:space="0" w:color="000000"/>' if si else f'<w:{a} w:val="nil"/>'
        for a, c in zip(w, f):
            tc = parse_xml(f'<w:tc {nsdecls("w")}><w:tcPr><w:tcW w:w="{a}" w:type="dxa"/><w:tcBorders>{bd("top", i == 0)}<w:left w:val="nil"/>{bd("bottom", i in (0, n-1))}<w:right w:val="nil"/></w:tcBorders></w:tcPr><w:p><w:pPr>{"<w:keepNext/>" if n <= 14 or i < 2 else ""}<w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr></w:p></w:tc>')
            p = tc.find(qn('w:p')); (run(p, c.replace('*', ''), b=True, sz=20) if i == 0 else rico(p, c, 20)) if c else None
            tr.append(tc)
        t.append(tr)
    return t
def formula(s):
    """@formula: frac{a}{b}, x_1, x^2, (1+i)^1. Letra normal, no cursiva."""
    esc = lambda t: t.replace('&', '&amp;').replace('<', '&lt;')
    R = lambda t: f'<m:r><m:rPr><m:sty m:val="p"/></m:rPr><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/><w:sz w:val="22"/></w:rPr><m:t xml:space="preserve">{esc(t)}</m:t></m:r>' if t else ''
    def grupo(s, i):
        n, j = 1, i+1
        while n: n += {'{': 1, '}': -1}.get(s[j], 0); j += 1
        return s[i+1:j-1], j
    def f(s):
        o, i, t = '', 0, ''
        while i < len(s):
            if s.startswith('frac{', i): a, j = grupo(s, i+4); b, i = grupo(s, j); o += R(t) + f'<m:f><m:num>{f(a)}</m:num><m:den>{f(b)}</m:den></m:f>'; t = ''; continue
            m = re.match(r'(\([^()]*\)|[A-Za-z]+)([_^])(\w)', s[i:])
            if m and not (t and t[-1].isalpha()):
                k, x = ('sSub', 'sub') if m[2] == '_' else ('sSup', 'sup'); o += R(t) + f'<m:{k}><m:e>{R(m[1])}</m:e><m:{x}>{R(m[3])}</m:{x}></m:{k}>'; t = ''; i += m.end(); continue
            t += s[i]; i += 1
        return o + R(t)
    M = 'xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"'
    return parse_xml(f'<w:p {nsdecls("w")} {M}><w:pPr><w:keepLines/><w:spacing w:before="80" w:after="120" w:line="240" w:lineRule="auto"/><w:jc w:val="center"/></w:pPr><m:oMathPara><m:oMathParaPr><m:jc m:val="center"/></m:oMathParaPr><m:oMath>{f(s.replace("-", "−"))}</m:oMath></m:oMathPara></w:p>')
def imagen(f):
    from PIL import Image
    f = os.path.join(AQUI, 'figuras', f); a, h = Image.open(f).size; W, H = 5400000, 7300000
    w = min(W, int(H*a/h)); r = d.add_paragraph().add_run(); r.add_picture(f, width=Emu(w)); p0 = r._r.getparent()
    p = nuevo('img'); p.append(r._r); B.remove(p0); return p
def poner(e, antes): antes.addprevious(e)
for k in txt:
    des = sec if k == '00_Resumen' else fin
    for b in [x.strip('\n') for x in re.split(r'\n\s*\n', txt[k]) if x.strip()]:
        if b.startswith('<!--'): continue
        b = refs(b)
        if b.startswith('# '):
            s = b[2:]; poner(titulo('h1' if s in ('EL PROBLEMA', 'MARCO TEÓRICO', 'METODOLOGÍA', 'DESARROLLO TÉCNICO', 'EVALUACIÓN Y RESULTADOS', 'CONCLUSIONES Y RECOMENDACIONES') else 'cap', s), des)
        elif b.startswith('### '): poner(titulo('h2', b[4:], 3), des)
        elif b.startswith('## '): poner(titulo('h2', b[3:]), des)
        elif b.startswith('@tabla '):
            c, t = [x.strip() for x in b[7:].split('|')]; p = nuevo('rt'); run(p, f'Tabla {nT[c]}.', b=True, sz=20); run(p, ' ', sz=20); run(p, t, i=True, sz=20)
            p.pPr.insert(1, OxmlElement('w:keepNext')); poner(p, des)
        elif b.startswith('@figura '):
            c, t, f = [x.strip() for x in b[8:].split('|')]; p = nuevo('rf'); run(p, f'Figura {nF[c]}. ', b=True, sz=20); run(p, t, i=True, sz=20); p.pPr.insert(1, OxmlElement('w:keepNext')); poner(p, des)
            p = imagen(f); p.pPr.insert(0, OxmlElement('w:keepNext')); poner(p, des)
        elif b.startswith('{'): poner(tabla(b), des); poner(nuevo('vacio'), des)
        elif b.startswith('@formula '): poner(formula(b[9:].strip()), des)
        elif b.startswith('@ecuacion '): poner(copy.deepcopy(EQ[int(b[10:])]), des)
        elif b.startswith('*Nota.*'): poner(nuevo('nota', b, 20), des)
        elif b.startswith('- '): poner(nuevo('vin', '• ' + b[2:]), des)
        elif k == '08_Referencias': poner(nuevo('ref', b), des)
        elif k == '09_Anexos': poner(nuevo('anexo', b), des)
        else: poner(nuevo('p', b.replace('\n', ' ')), des)
d.save(sal); print(len(nT), 'tablas', len(nF), 'figuras ->', sal)
