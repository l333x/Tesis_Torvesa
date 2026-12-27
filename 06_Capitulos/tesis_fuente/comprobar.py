"""Revisa los .md antes de armar el Word: palabras que Victor no quiere, citas sin referencia, referencias sin cita y claves de tablas y figuras."""
import re, glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
T = {f: open(f, encoding='utf8').read() for f in sorted(glob.glob('0*.md'))}
VETO = {r'cotiza': [], r'\basesor(?!a acad)': [], r'vendedor': [], r'(15|quince|30|treinta) minutos': [], r'TEAMSLASH': ['03_Cap2.md', '08_Referencias.md'], r'plataforma': ['08_Referencias.md'],
 r'cap[ií]tulos? (I|V|1|2|3|4|5|6)\b': [], r'infraestructura existente': [], r'divide la jornada|en obra\b|jornada en': [], r'\bpiloto\b|implementad[oa]': [], r'[«»—;]': ['08_Referencias.md'], r'sin embargo|asimismo|por lo tanto|cabe destacar|en este sentido|en conclusión|no solo .{0,60}sino también': [], r'Tabla \d|Figura \d': [], r'censo': [], r'FALTA-': []}
for v, ok in VETO.items():
    for f, t in T.items():
        if f in ok: continue
        for l, x in enumerate(t.split('\n'), 1):
            if x.startswith('@figura') or x.startswith('#'): x = x.split('| ')[1] if '| ' in x else ''
            for m in re.finditer(v, x, re.I if v != 'TEAMSLASH' else 0): print(f'{f}:{l} [{m[0]}] …{x[max(0,m.start()-50):m.end()+40]}…')
cuerpo = '\n'.join(t for f, t in T.items() if f not in ('08_Referencias.md', '09_Anexos.md')).replace('*', '')
refs = T['08_Referencias.md'].replace('*', '').split('\n\n')[1:]
for r in refs:
    y = re.search(r'\((?:[^()]*?)(\d{4}[a-z]?|s\. f\.(?:-[a-z])?)', r); y = y[1] if y else re.search(r'\d{4}', r)[0]
    a = re.split(r'[,.]| \[| de \d', r)[0].strip(); a = {'Cybersecurity and Infrastructure Security Agency': 'CISA', 'Banco Central del Ecuador': 'BCE', 'Superintendencia de Compañías': 'SCVS', 'Servicio de Rentas Internas': 'SRI', 'Código del Trabajo': 'Código del Trabajo'}.get(a, a)
    if not any(a in cuerpo[max(0, m.start()-220):m.start()] for m in re.finditer(re.escape(y), cuerpo)): print('SIN CITAR:', a, y)
base = '\n'.join(refs)
for m in set(re.findall(r'([A-ZÁÉÍÓÚÑ][\w\-áéíóúñżŁł]+)(?: et al\.| y [A-ZÁÉÍÓÚÑ][\w\-áéíóúñ]+| [A-Z][a-z]+)?,? \(?(\d{4}[a-z]?)', cuerpo)):
    if not re.search(re.escape(m[0]) + r'[\s\S]{0,260}?' + m[1], base): print('¿SIN REFERENCIA?', m)
d = {x: set(re.findall(r'^@' + n + r' (\S+) \|', cuerpo, re.M)) for x, n in (('T', 'tabla'), ('F', 'figura'))}
u = {x: set(re.findall(r'\[' + x + r':(\w+)\]', cuerpo)) for x in 'TF'}
for x in 'TF': print(x, len(d[x]), 'sin mencionar:', d[x] - u[x], 'mal escritas:', u[x] - d[x])
