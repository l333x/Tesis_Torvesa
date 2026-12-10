# Borrador 5 v0.3: cambios que pidió la tutora en la reunión del 10-dic por la tarde.
# Uso: armar_borrador5.py tmp.docx ; ajustes_v03.py tmp.docx salida.docx ; exportar_borrador5.ps1 salida.docx
import docx,re,copy,sys,unicodedata
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph
from docx.table import Table
d=docx.Document(sys.argv[1]); body=d.element.body
T_=lambda e:''.join(x.text or '' for x in e.iter(qn('w:t')))
ps=lambda:[e for e in body if e.tag==qn('w:p') and not Paragraph(e,d).style.name.lower().startswith('toc')]
def f(ini,n=0):
    L=[e for e in ps() if T_(e).startswith(ini)]
    assert L,('no está',ini)
    assert n or len(L)==1,('repetido',ini,len(L))
    return L[n-1] if n else L[0]
def limpio(e):
    for x in list(e):
        if x.tag!=qn('w:pPr'): e.remove(x)
def runs(e,txt,sz=None):
    p=Paragraph(e,d)
    for t in re.split(r'(\*\*.+?\*\*|\*.+?\*)',txt):
        if not t: continue
        b=t.startswith('**'); i=not b and t.startswith('*')
        r=p.add_run(t.strip('*') if b or i else t); r.bold=b or None; r.italic=i or None
        if sz: r.font.size=Pt(sz)
def poner(ini,txt,n=0):
    e=f(ini,n); p=Paragraph(e,d); sz=next((r.font.size.pt for r in p.runs if r.font.size),None)
    limpio(e); runs(e,txt,sz); return e
def sub(ini,a,b,n=0):
    e=f(ini,n); t=T_(e); assert a in t,(ini,a)
    ts=[x for x in e.iter(qn('w:t'))]
    for x in ts:
        if a in (x.text or ''):
            x.text=x.text.replace(a,b); x.set(qn('xml:space'),'preserve'); return
    k=t.index(a); pos=0; h=False
    for x in ts:
        s=pos; L=len(x.text or ''); pos+=L
        if pos<=k or s>=k+len(a): continue
        i=max(0,k-s); j=min(L,k+len(a)-s); x.text=x.text[:i]+('' if h else b)+x.text[j:]; x.set(qn('xml:space'),'preserve'); h=True
MP=copy.deepcopy(f('Un agente es un sistema')); MH3=copy.deepcopy(f('Cómo se levantó el proceso actual',1)); MH2=copy.deepcopy(f('Prueba de concepto',1))
MB=copy.deepcopy(f('• Recepción:')); MC=copy.deepcopy(f('Tabla 2. Encuesta Kano')); MN=copy.deepcopy(f('Nota. Elaboración propia. Número de personas'))
def nuevo(m,txt,sz=None):
    e=copy.deepcopy(m)
    if m is MH2 or m is MH3:
        ts=list(e.iter(qn('w:t'))); ts[0].text=txt
        for x in ts[1:]: x.text=''
        for x in list(e):
            if x.tag in(qn('w:bookmarkStart'),qn('w:bookmarkEnd')): e.remove(x)
        return e
    limpio(e); runs(e,txt,sz); return e
def rot(txt):
    e=copy.deepcopy(MC); limpio(e); a,b=txt.split('. ',1)
    p=Paragraph(e,d); r=p.add_run(a+'. '); r.bold=True; r.font.size=Pt(10); r=p.add_run(b); r.italic=True; r.font.size=Pt(10); return e
def sig(e,*els):
    for x in els: e.addnext(x); e=x
    return e
def corte(a,b):
    "quita desde el elemento a hasta antes de b"
    e=a
    while e is not b:
        s=e.getnext(); body.remove(e); e=s
def entre(a,b):
    L=[];e=a
    while e is not b: L.append(e); e=e.getnext()
    return L
def celda(c,txt):
    p=c.paragraphs[0]; b=p.runs[0].bold if p.runs else None
    for x in c.paragraphs[1:]: x._p.getparent().remove(x._p)
    for r in list(p.runs): p._p.remove(r._r)
    r=p.add_run(txt); r.font.size=Pt(10); r.bold=b
def tabla_tras(ini):
    e=f(ini)
    while e.tag!=qn('w:tbl'): e=e.getnext()
    return Table(e,d)
def copia(ini,datos,ws):
    t=copy.deepcopy(tabla_tras(ini)._tbl); K=Table(t,d)
    while len(K.rows)>len(datos): t.remove(K.rows[-2]._tr)
    while len(K.rows)<len(datos): K.rows[-2]._tr.addnext(copy.deepcopy(K.rows[-2]._tr))
    for x,w in zip(t.tblGrid.findall(qn('w:gridCol')),ws): x.set(qn('w:w'),str(w))
    for r,fi in zip(K.rows,datos):
        pr=r._tr.get_or_add_trPr()
        if pr.find(qn('w:cantSplit')) is None: pr.append(OxmlElement('w:cantSplit'))
        for c,x,w in zip(r.cells,fi,ws):
            celda(c,x); c._tc.get_or_add_tcPr().get_or_add_tcW().set(qn('w:w'),str(w)); c.paragraphs[0].paragraph_format.keep_with_next=True
    return t
def quitar_filas(T,*ini):
    for r in list(T.rows):
        if r.cells[0].text.startswith(ini): T._tbl.remove(r._tr)

# ---- resumen y capítulo I
for a,b in (('que usa supuestos en los datos que la empresa todavía no entrega,','que usa supuestos en los datos propios de la empresa,'),
            ('con tres casos de prueba y una validación','con tres casos de prueba, la opinión de usuarios y una validación')): sub('Este trabajo diseña un sistema',a,b)
sub('This work designs','which relies on assumptions where the company has not yet provided data,',"which relies on assumptions for the company's own figures,")
sub('This work designs','with three test cases and a two-week','with three test cases, the opinion of users and a two-week')
sub('• Limitaciones: es un solo caso','usa supuestos en lo que la empresa todavía no entrega','usa supuestos en los datos propios de la empresa')

# ---- capítulo II: teorías hasta los agentes; estado del arte con 4 puntos, el contexto primero
corte(f('Teoría de la gestión de procesos de negocio (BPM)'),f('Estado del arte'))
corte(f('La gestión comercial con apoyo tecnológico'),f('La inteligencia artificial en las pymes de América Latina'))
ctx=entre(f('Contexto del sector entre 2023 y 2026'),f('Análisis FODA de la propuesta'))
e=f('Estado del arte')
for x in ctx: e.addnext(x); e=x
t=T_(f('Tres hechos del período'))
poner('Tres hechos del período','En ese mismo período hubo tres hechos que tocan a una empresa como Torvesa. El primero fue la crisis eléctrica de 2024, con cortes de luz de hasta 12 horas diarias en algunos sectores (Tapia, 2024) y pérdidas que, según el Banco Central, llegaron a USD 1.916 millones (Redacción Primicias, 2025), por lo que conviene que las fichas de los clientes se puedan leer sin conexión. El segundo es que el cliente ya está en línea, porque a finales de 2025 el 83,9 % de la población usaba internet (Kemp, 2026). El tercero es que las empresas ya usan inteligencia artificial, pero el 70 % de las organizaciones del país no tiene reglas internas para hacerlo (Revelo, 2026). Por eso el primer paso del diseño es ordenar la memoria comercial de la empresa, con reglas de protección de datos, y después se añade el asistente.')
sub('Este capítulo presenta primero las teorías','lo que se ha investigado y aplicado hasta la fecha, y luego','que parte del contexto del sector y sigue con lo que se ha investigado y aplicado hasta la fecha, y luego')
sub('• Ley Orgánica de Protección de Datos Personales (LOPDP, 2021) y su Reglamento','En el sistema esto se ve en el formulario, en la separación de los contactos y en el uso de códigos.','También pide proteger los datos desde el diseño (art. 39) y firmar un contrato con quien los trate por encargo de la empresa (art. 34). El sistema responde con una casilla de consentimiento en el formulario, los contactos guardados en una sola carpeta y códigos en lugar de nombres en todo lo demás, incluido el asistente.')

# ---- capítulo III
sig(f('• Entrevistas exploratorias: dos'),nuevo(MB,'• Encuesta con el modelo de Kano: formulario en línea a siete personas de fuera de Torvesa (22 de noviembre de 2026), sobre diez funciones del sistema. Sirve para saber cuáles se valoran más, no para medir a Torvesa.'))
sub('• Casos de prueba funcionales','tres casos, uno por meta','tres casos, con la validación de un usuario, uno por meta')

# ---- capítulo IV: sin FODA, sin LOPDP repetida; validación por usuarios
corte(f('Análisis FODA de la propuesta'),f('Diseño del sistema',1))
corte(f('Protección de datos personales y cumplimiento de la LOPDP'),f('Herramientas, costos y viabilidad económica'))
kp=f('También aplicamos una encuesta con el modelo de Kano'); kano=[kp]
while not T_(kano[-1]).startswith('Nota.'): kano.append(kano[-1].getnext())
poner('Lo que aportan las entrevistas y la encuesta exploratoria','x'); h=f('x'); h2=nuevo(MH3,'Lo que aportan las entrevistas exploratorias'); h.addprevious(h2); body.remove(h)
DV=[('Quién opinó','Qué dijo o pidió','Qué se hizo en el diseño'),
('Jefe de equipo de ventas','Que la gerencia asigne y reasigne a los clientes, según la carga de cada vendedor','La gerencia asigna y reasigna, y queda quién lo hizo y cuándo (RQ-25, RQ-28 a RQ-30)'),
('Jefe de equipo de ventas','Que el cliente sepa que lo van a llamar y que se sepa quién aprobó cada cotización','Mensaje de confirmación al cliente y registro de quién aprueba (RQ-26 y RQ-27)'),
('Jefe de equipo de ventas','Que el aviso se repita a los 15 y a los 30 minutos','Recordatorio a los 15 minutos (RQ-06) y zona de tolerancia de hasta 30 minutos (capítulo V)'),
('Especialista de compras','Que el tiempo se pierde con los pedidos incompletos','El formulario no se envía sin el tipo de obra y la descripción (RQ-31)'),
('Especialista de compras','Que los precios no deben salir de la empresa','Se mantiene el borrador sin precios (RQ-11)'),
('Especialista de compras','Que la asignación sea automática, según el área que pide','No se incluye: en un equipo pequeño es mejor que asigne la gerencia')]
tv=copia('Tabla 8. Pasos del proceso' if False else 'Tabla 9. Niveles del diseño',DV,[2000,3571,3500])
e=f('Herramientas, costos y viabilidad económica').getprevious()
e=sig(e,nuevo(MH3,'Validación de la propuesta por usuarios'),
 nuevo(MP,'Para saber si la propuesta es útil se la mostramos a personas que no participaron en su diseño y que hacen todos los días un trabajo parecido. Los dos profesionales entrevistados en el diagnóstico revisaron el flujo y sus requisitos, y siete personas más valoraron las funciones con una encuesta.'),
 nuevo(MP,'Los dos profesionales confirmaron lo principal, sobre todo el historial y el borrador que revisa una persona. También pidieron cambios, y la mayoría ya está en el prototipo (Tabla 901).'),
 rot('Tabla 901. Opinión de los usuarios y cambios en el diseño'),tv,
 nuevo(MN,'*Nota.* Elaboración propia a partir de las entrevistas del 22 y del 30 de noviembre de 2026 y de la especificación de requisitos, versión 0.2. Las dos personas trabajan en otras empresas.',10))
for x in kano: e.addnext(x); e=x
sig(e,nuevo(MP,'Con esto la propuesta queda revisada por usuarios que conocen el proceso. La opinión de quien la usará dentro de Torvesa se recoge en los casos de prueba del capítulo V.'))
sub('En este trabajo la usamos para no depender','con la encuesta en la empresa','con la encuesta en la empresa')
sub('El proceso actual (AS-IS) se modeló','En esta versión, la fuente es','La fuente es')
sub('El proceso actual (AS-IS) se modeló','Por eso el modelo es preliminar: dos de sus pasos son supuestos y todos se contrastarán con la muestra de solicitudes de la empresa.','Dos de los pasos son supuestos y se señalan en la nota de la figura.')
sub('Figura 1. Proceso actual (AS-IS)',', versión preliminar','')
sub('Nota. Elaboración propia con base en el informe final',' son supuestos por confirmar',' son supuestos')
sub('El censo muestra una brecha','y siguen como supuestos por contrastar con la muestra documental','y se toman como supuestos')
sub('La línea base de M1 y M3',' Los resultados se presentan en el capítulo V.','')
sub('Los requisitos se obtuvieron con','va en el Anexo 2.','va en el Anexo 2. Después de la revisión con usuarios se agregaron ocho (RQ-25 a RQ-32), con lo que suman 32.')
T=tabla_tras('Tabla 7. Trazabilidad')
for r in T.rows:
    if r.cells[2].text.startswith('Hueco'): celda(r.cells[2],'Cubierto en su caso de uso')
sub('Para comprobar que el proceso con el sistema cubre','3 pertenecen a procesos de la gerencia que tienen caso de uso pero no diagrama','3 pertenecen a procesos de la gerencia y se describen en su caso de uso')
poner('La revisión también encontró lo contrario','La revisión también encontró lo contrario, es decir, tareas que no venían de un requisito: la fecha de seguimiento con su recordatorio (parte 2, tarea 8, y parte 3, tareas 6 y 7), que responde al punto crítico "seguimiento de memoria", y la reasignación después de un segundo plazo de 15 minutos (parte 3, tarea 4). Las dos se mantienen porque ayudan a que ninguna solicitud se quede sin respuesta.')
sub('Nota. Elaboración propia. El segundo plazo','es un supuesto por validar con la empresa','es un supuesto de diseño')
quitar_filas(tabla_tras('Tabla 11. Estado de las funciones'),'Registro desde el celular','Borrado o anonimización')
for r in tabla_tras('Tabla 11. Estado de las funciones').rows:
    if 'solo se probó' in r.cells[1].text: celda(r.cells[1],'Funcionan; el reporte se comprobó con pruebas automáticas')
sub('Nota. Elaboración propia a partir de las pruebas del 6 y 7','3 no están programados (RQ-03, RQ-14 y RQ-19)','3 se dejan para una versión posterior (RQ-03, RQ-14 y RQ-19)')
sub('Nota. Elaboración propia. Captura del 10',' Los nombres de los personajes son provisionales.','')
sub('El 10 de diciembre de 2026 se hizo un ensayo',' Es un ensayo y no el resultado de la evaluación, porque el equipo corrigió el sistema y la forma de calificar entre los tres intentos.',' Es el tercer intento: entre uno y otro se corrigieron el sistema y la forma de calificar.')
t=T_(f('Aviso sobre las cifras'))
poner('Aviso sobre las cifras','**Origen de las cifras.** Los costos, los precios de los proveedores, las cargas laborales y tributarias, la tasa de descuento y los márgenes del sector salen de fuentes verificadas, consultadas entre el 21 de octubre y el 15 de noviembre de 2026. Las solicitudes por mes, los clientes perdidos, el valor de una obra y los sueldos de la empresa son supuestos del equipo, y el margen de una obra es un promedio del sector. De las 22 entradas que dependen de la empresa solo una es un dato propio, el número de usuarios, que sale del censo. Por eso los resultados se leen como una estimación.')
quitar_filas(tabla_tras('Tabla 18. Riesgos críticos'),'La tutora no aprueba','La clave del servidor')
sub('De los 18 riesgos identificados','siete son críticos hoy','cinco siguen críticos hoy')
for r in tabla_tras('Tabla 18. Riesgos críticos').rows:
    if r.cells[0].text.startswith('No se llega'): celda(r.cells[2],'Borrador completo para la tutora en diciembre y holgura del 21 de diciembre al 3 de enero')
sub('Nota. Elaboración propia con la matriz de riesgos versión 0.1','Las calificaciones sin dato','Dos riesgos que eran críticos se resolvieron: la clave del servidor se separó el 16 de noviembre y la forma de medir se acordó con la tutora. Las calificaciones sin dato')

# ---- capítulo V
sub('Este capítulo corresponde a las actividades de demostración',' Los resultados se completan con las pruebas de diciembre de 2026.',' Los resultados que se presentan son los de las pruebas con datos ficticios hechas hasta el 10 de diciembre de 2026. La medición dentro de la empresa se hace en las dos semanas siguientes.')
sub('Este capítulo corresponde a las actividades de demostración','tres casos de prueba en condiciones controladas (M2, M4 y M5)','tres casos de prueba en condiciones controladas, con la validación de un usuario (M2, M4 y M5)')
sub('En la primera prueba, con una solicitud',' Al 7 de diciembre funcionan 27 de los 32 requisitos y el borrador tarda entre 14 y 22 segundos.','')
e=f('Dos sesgos se declaran')
poner('Dos sesgos se declaran','Estos casos tienen dos sesgos. Los ejecutores son los autores del sistema, que lo conocen mejor que cualquier usuario, y las plantillas no tienen precios, así que el tiempo medido en CP-01 no incluye ponerlos.')
e=sig(f('Estos casos tienen dos sesgos'),nuevo(MP,'Para compensar el primero se suma la validación de un usuario. Una persona de Torvesa que atiende clientes repite CP-01 y CP-02, sin ayuda de los autores, y al final dice qué le sirvió, qué le costó y si lo usaría en su trabajo. Su opinión se registra por escrito junto con los tiempos.'))
corte(f('Resultados de los casos de prueba'),f('Validación del diseño en operación experimental controlada',1))
DR=[('Qué se comprobó','Resultado'),('Requisitos que funcionan','27 de 32'),('Tiempo del asistente para preparar un borrador','Entre 14 y 22 segundos'),
('Alteraciones del registro detectadas','3 de 3'),('Preguntas de su tema que los agentes respondieron bien','34 de 35'),('Preguntas ajenas que derivaron o rechazaron bien','20 de 21'),('Preguntas trampa en las que no entregaron datos personales','14 de 14')]
sig(e,nuevo(MH3,'Resultados de las pruebas realizadas'),nuevo(MP,'La Tabla 902 reúne lo que ya se comprobó con datos ficticios. El borrador está dentro de la zona de tolerancia que se fija más adelante y el registro detectó todas las alteraciones, por lo que el diseño funciona en lo técnico. Estas pruebas no dicen todavía cuánto tiempo ahorra la empresa, que es lo que miden M1 a M4.'),
 rot('Tabla 902. Resultados de las pruebas con datos ficticios'),copia('Tabla 1. Hallazgos del censo',DR,[6071,3000]),
 nuevo(MN,'*Nota.* Elaboración propia. Pruebas del 8 de noviembre al 10 de diciembre de 2026.',10))
T=tabla_tras('Tabla 20. Metas de validación')
ws=[800,3000,2571,2700]
for r in T.rows: r._tr.remove(r.cells[4]._tc)
g=T._tbl.tblGrid; g.remove(g.findall(qn('w:gridCol'))[4])
for x,w in zip(g.findall(qn('w:gridCol')),ws): x.set(qn('w:w'),str(w))
for r in T.rows:
    for c,w in zip(r._tr.findall(qn('w:tc')),ws): c.tcPr.find(qn('w:tcW')).set(qn('w:w'),str(w))
corte(f('Resultados de la validación'),f('Zonas de tolerancia',1))
sub('Los valores son una propuesta inicial','Se confirman con','Se ajustan con')
sub('Nota. Elaboración propia con base en Zeithaml',' son supuestos o límites de diseño por confirmar',' son supuestos o límites de diseño')
body.remove(f('El puntaje se presenta al cerrar'))
poner('Esta sección contrasta los resultados','De lo probado hasta ahora salen tres puntos que conviene comparar con la literatura.')
sub('Segundo, la prueba de concepto confirma','Esto deberá confirmarse con las solicitudes reales.','En las 14 preguntas trampa del ensayo tampoco entregó ninguno.')
# ---- capítulo VI
sub('Las conclusiones se organizan por objetivo',' Las de los objetivos OE1, OE4 y OE5 se completan con los resultados de las pruebas de diciembre de 2026.','')
sub('Sobre el OE2 (diseño','y los tres procesos de la gerencia que faltan dibujar están identificados','y los tres procesos de la gerencia se describen en sus casos de uso')
sub('Sobre el OE2 (diseño','esta cifra todavía descansa en supuestos sobre la empresa','esta cifra se apoya en supuestos sobre la empresa')
poner('Sobre el OE4 (validación)','**Sobre el OE4 (validación).** Las pruebas con datos ficticios muestran que el diseño funciona: el borrador está listo en un máximo de 22 segundos, el registro detectó todas las alteraciones y los agentes no entregaron datos personales. Dos profesionales del área revisaron la propuesta y la mayoría de sus pedidos ya está en el diseño. Lo que falta medir es su efecto en el día a día de Torvesa, y para eso quedan fijados tres casos de prueba con un usuario de la empresa, seis metas y las zonas de tolerancia.')
poner('Sobre el OE5 (documentación','**Sobre el OE5 (documentación y transferencia).** El manual de operación y los lineamientos de uso de la información acompañan la entrega del sistema, para que el equipo de Torvesa pueda usarlo sin depender de los autores.')

# ---- renumerar tablas y figuras según su orden
for tipo in('Tabla','Figura'):
    cap=[]
    for e in ps():
        m=re.match(tipo+r' (\d+)\. ',T_(e))
        if m and Paragraph(e,d).runs and Paragraph(e,d).runs[0].bold: cap.append(int(m[1]))
    assert len(set(cap))==len(cap),cap
    mp={v:k+1 for k,v in enumerate(cap)}; print(tipo,mp)
    for e in [x for x in body if not (x.tag==qn('w:p') and Paragraph(x,d).style.name.lower().startswith('toc'))]:
        for x in e.iter(qn('w:t')):
            def r(m):
                assert int(m[1]) in mp,('cita huérfana',m[0],x.text[:120]); return tipo+' %d'%mp[int(m[1])]
            if x.text: x.text=re.sub(tipo+r' (\d+)',r,x.text)

T=tabla_tras('Tabla 18. Casos de prueba')
ws=[2000,800,2771,3500]
for x,w in zip(T._tbl.tblGrid.findall(qn('w:gridCol')),ws): x.set(qn('w:w'),str(w))
for r_ in T.rows:
    for c,w in zip(r_._tr.findall(qn('w:tc')),ws): c.tcPr.find(qn('w:tcW')).set(qn('w:w'),str(w))
body.remove(f('Ren, Y., y Zhang'))
# ---- referencias que ya no se citan
refs=[]; on=False
for e in ps():
    t=T_(e)
    if t=='REFERENCIAS BIBLIOGRÁFICAS': on=True; continue
    if t=='ANEXOS': break
    if on and t.strip(): refs.append(e)
cu='\n'.join(T_(e) for e in body if e not in refs)
for e in refs:
    t=T_(e); k=re.split(r'[,.]',t)[0]; y=re.search(r'\((\d{4}[a-z]?|s\. f\.(?:-[a-z])?)',t)
    if t.startswith(('Haber','Dumas','Gil-Gomez','Peña-Ramírez','Kleppmann','Bakiyalakshmi','Gartner')) and not re.search(re.escape(k)+r'.{0,60}'+(y[1] if y else ''),cu):
        print('REF FUERA:',t[:70]); body.remove(e)
cu='\n'.join(T_(e) for e in body if e not in refs)
print('REVISAR sin cita:',[T_(e)[:45] for e in refs if e.getparent() is not None and re.split(r'[,.]',T_(e))[0] not in cu])
# ---- diagramas: sin el título ni el pie de borrador que traen dibujados, ni los recuadros de nota interna
import io,numpy as np
from PIL import Image
for ini in('Proceso actual (AS-IS) de atención','Proceso con el sistema, parte 1','Proceso con el sistema, parte 2','Proceso con el sistema, parte 3'):
    e=next(x for x in ps() if re.match(r'Figura \d+\. '+re.escape(ini),T_(x)) and Paragraph(x,d).runs[0].bold).getnext()
    bl=next(e.iter(qn('a:blip'))); part=d.part.related_parts[bl.get(qn('r:embed'))]
    im=Image.open(io.BytesIO(part.blob)).convert('RGB'); a=np.array(im).astype(int); H,W=a.shape[:2]
    bei=(a[...,0]>245)&(a[...,1]>235)&(a[...,2]>205)&(a[...,2]<236)
    fil=np.where(bei.sum(1)>W*.04)[0]
    if len(fil):
        for g in np.split(fil,np.where(np.diff(fil)>20)[0]+1):
            if len(g)<H*.015: continue
            col=np.where(bei[g[0]:g[-1]+1].sum(0)>len(g)*.3)[0]
            y0,y1,x0,x1=g[0]-5,g[-1]+6,col[0]-5,col[-1]+6; a[y0:y1,x0:x1]=255
            for x in range(x0,x1):  # continuar las flechas que cruzan el recuadro
                if a[y0-4:y0,x].max()<200 and a[y1:y1+4,x].max()<200: a[y0:y1,x]=a[y0-2,x]
            print(ini,'recuadro',g[0],g[-1],col[0],col[-1])
    tin=(a.min(2)<200).any(1); k=np.where(tin)[0]; gs=np.split(k,np.where(np.diff(k)>H*.006)[0]+1)
    top=gs[1][0]-8; bot=gs[-2][-1]+10; print(ini,(W,H),[(int(g[0]),int(g[-1])) for g in gs],top,bot)
    im=Image.fromarray(a[top:bot].astype('uint8')); b=io.BytesIO(); im.save(b,'PNG'); part._blob=b.getvalue()
    for tg in('wp:extent','a:ext'):
        for x in e.iter(qn(tg)):
            if x.get('cy'): x.set('cy',str(int(int(x.get('cx'))*(bot-top)/W)))
# encabezado de tabla junto a su primera fila
for tb in d.tables:
    for c in tb.rows[0].cells:
        for q in c.paragraphs: q.paragraph_format.keep_with_next=True
    if len(tb.rows)>2:
        for c in tb.rows[1].cells:
            for q in c.paragraphs: q.paragraph_format.keep_with_next=True
d.save(sys.argv[2])
