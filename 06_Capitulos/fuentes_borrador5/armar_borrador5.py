# Arma el borrador 5 a partir del Word del borrador 4 v0.3 (que no se toca) y de 2026-12-10_Intro_Cap1_Cap2_v0.1.md
import docx,re,copy,sys
from pathlib import Path
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph
from docx.table import Table
A=Path(__file__).resolve().parent; C=A.parent
SAL=sys.argv[1]
d=docx.Document(C/'2026-11-23_Tesis_Borrador4_v0.3.docx')
body=d.element.body; B=list(body)
P=lambda i:Paragraph(B[i],d)
MOD={'h1':copy.deepcopy(B[157]),'h1b':copy.deepcopy(B[158]),'h2':copy.deepcopy(B[159]),'h3':copy.deepcopy(B[295]),'p':copy.deepcopy(B[190]),'b':copy.deepcopy(B[276]),
     'ref':copy.deepcopy(B[564]),'cap':copy.deepcopy(B[347]),'nota':copy.deepcopy(B[349])}
def limpio(e):
    for x in list(e):
        if x.tag!=qn('w:pPr'): e.remove(x)
    return e
def runs(p,txt,sz=None):
    for t in re.split(r'(\*\*.+?\*\*|\*.+?\*)',txt):
        if not t: continue
        b=t.startswith('**'); i=not b and t.startswith('*')
        r=p.add_run(t.strip('*') if b or i else t); r.bold=b or None; r.italic=i or None
        if sz: r.font.size=Pt(sz)
def nuevo(k,txt,sz=None):
    e=limpio(copy.deepcopy(MOD[k])); p=Paragraph(e,d)
    if k in('h1','h1b','h2','h3'):
        r=p.add_run(txt); r.font.name='Times New Roman'
        r._r.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),'Times New Roman')
        if k=='h3':
            m=MOD['h3'].find('.//'+qn('w:r')+'/'+qn('w:rPr'))
            if m is not None:
                r._r.remove(r._r.rPr); r._r.insert(0,copy.deepcopy(m))
    else: runs(p,txt,sz)
    return e
def fijar(i,txt):
    e=B[i]; p=Paragraph(e,d); sz=None
    for r in p.runs:
        if r.font.size: sz=r.font.size.pt;break
    b=p.runs and p.runs[0].bold and not txt.startswith('**')
    limpio(e); runs(p,txt,sz)
def sub(i,a,b):
    p=P(i); t=p.text
    assert a in t,(i,a)
    for r in p.runs:
        if a in r.text: r.text=r.text.replace(a,b); return
    # cruza runs: juntar
    rs=p.runs; full=''.join(r.text for r in rs); k=full.index(a); pos=0; hecho=False
    for r in rs:
        s,e=pos,pos+len(r.text); pos=e
        if e<=k or s>=k+len(a): continue
        x=r.text; ini=max(0,k-s); fin=min(len(x),k+len(a)-s)
        r.text=x[:ini]+('' if hecho else b)+x[fin:]; hecho=True
def quitar(*ii):
    for i in ii:
        if B[i].getparent() is not None: body.remove(B[i])
def despues(i,*els):
    ref=B[i]
    for e in els: ref.addnext(e); ref=e
def celda(c,txt):
    p=c.paragraphs[0]; b=p.runs[0].bold if p.runs else None
    for r in list(p.runs): p._p.remove(r._r)
    r=p.add_run(txt); r.font.size=Pt(10); r.bold=b
def filas(i,datos):
    t=Table(B[i],d); base=t.rows[1]._tr; ult=copy.deepcopy(t.rows[-1]._tr)
    plant=copy.deepcopy(base)
    for r in t.rows[1:]: t._tbl.remove(r._tr)
    for n,f in enumerate(datos):
        tr=copy.deepcopy(ult if n==len(datos)-1 else plant); t._tbl.append(tr)
        for c,x in zip(Table(B[i],d).rows[-1].cells,f): celda(c,x)

# 1. quitar el amarillo: marcadores [FALTA-…] y demás resaltado
def sin_amarillo(p):
    hubo=False
    for r in list(p.runs):
        if r.font.highlight_color: p._p.remove(r._r); hubo=True
    if hubo:
        rs=p.runs
        for k,r in enumerate(rs):
            t=re.sub(r' +([.,;:)])',r'\1',r.text); t=re.sub(r'  +',' ',t); t=t.replace('()','')
            if k+1<len(rs) and t.endswith(' ') and re.match(r'[ .,;:)]',rs[k+1].text): t=t.rstrip()
            if k+1<len(rs) and t.endswith('(') and rs[k+1].text.startswith(')'): t=t[:-1].rstrip(); rs[k+1].text=rs[k+1].text[1:]
            if k>0 and re.match(r' +[.,;:)]',t): t=t.lstrip()
            r.text=t
        if rs: rs[-1].text=rs[-1].text.rstrip()
# tablas primero (con lo que va en lugar del marcador)
t19=Table(B[530],d); t9=Table(B[442],d)
for r in t19.rows[1:]:
    if 'FALTA' in r.cells[2].text: celda(r.cells[2],'Solicitudes de los tres meses anteriores')
    celda(r.cells[4],'Se mide en diciembre de 2026')
celda(t19.rows[5].cells[4],'Prueba previa: 3 de 3 detectadas')
celda(t19.rows[6].cells[2],'No aplica'); celda(t19.rows[5].cells[2],'No aplica')
celda(t19.rows[6].cells[1],'Puntaje de la escala SUS'); celda(t19.rows[6].cells[3],'El puntaje es de 68 o más')
celda(t9.rows[2].cells[2],'80 % o más')
for e in B:
    if e.tag==qn('w:p'): sin_amarillo(Paragraph(e,d))
    elif e.tag==qn('w:tbl'):
        for r in Table(e,d).rows:
            for c in r.cells:
                for p in c.paragraphs: sin_amarillo(p)

# 2. páginas iniciales
fijar(7,'VICTOR ALEXANDER SEGURA HEREDIA'); fijar(11,'BORRADOR 5 PARA REVISIÓN DE LA TUTORA · 10 de diciembre de 2026')
for i in (7,11): P(i).alignment=1
for r in P(7).runs: r.font.size=P(6).runs[0].font.size; r.bold=P(6).runs[0].bold
quitar(*range(12,42)); quitar(140,*range(145,151))
fijar(142,'@@TABLAS@@'); fijar(144,'@@FIGURAS@@')
fijar(152,'Este trabajo diseña un sistema de automatización para la gestión comercial de la Constructora Torvesa, una empresa de Quito cuyo personal divide la jornada entre la oficina y la obra. Hoy las solicitudes llegan a celulares personales, cada cotización se arma casi desde cero y el historial del cliente depende de la memoria del vendedor. Con el marco de la investigación en ciencia del diseño se proponen, sobre la plataforma TEAMSLASH, tres componentes: una bóveda de conocimiento en Obsidian, un asistente de inteligencia artificial que prepara borradores siempre revisados por una persona y un registro verificable con huellas digitales. El diseño se apoya en teorías sobre la relación con el cliente, la zona de tolerancia, la creación del conocimiento y los agentes de inteligencia artificial. Al 7 de diciembre de 2026, 27 de los 32 requisitos funcionan en la prueba de concepto con datos ficticios. La propuesta se evalúa con tres casos de prueba y una validación del diseño en operación experimental controlada de dos semanas, frente a seis metas. El análisis económico, que usa supuestos en los datos que la empresa todavía no entrega, indica que el plan con asistente es viable con un solo cliente (VAN de USD 380) y que para Torvesa se paga si recupera unas dos obras al año que hoy pierde.')
limpio(B[155]); B[155].remove(B[155].pPr); B[155].append(copy.deepcopy(B[152].pPr)) if B[152].pPr is not None else None
runs(P(155),"This work designs an automation system for the commercial management of Constructora Torvesa, a construction company in Quito whose staff split their day between the office and the building site. Today, customer requests reach personal cell phones, each quotation is prepared almost from scratch, and customer history depends on the salesperson's memory. Following design science research, three components are proposed on top of the TEAMSLASH platform: a knowledge vault in Obsidian, an artificial intelligence assistant that prepares drafts always reviewed by a person, and a verifiable log based on digital fingerprints. The design draws on theories of customer relationship management, the zone of tolerance, knowledge creation and artificial intelligence agents. As of December 7, 2026, 27 of the 32 requirements work in the proof of concept with fictitious data. The proposal is evaluated with three test cases and a two-week validation of the design in controlled experimental operation, against six goals. The economic analysis, which relies on assumptions where the company has not yet provided data, shows that the plan with the assistant is viable with a single customer (NPV of USD 380) and that it pays off for Torvesa if it recovers about two projects per year that are now lost.")
kw=copy.deepcopy(B[153]); kp=Paragraph(kw,d); limpio(kw)
r=kp.add_run('Keywords: '); r.italic=True
kp.add_run('commercial management, knowledge management, artificial intelligence, construction, design science')
B[155].addnext(kw)
sub(153,'ciencia del diseño','ciencia del diseño')

# 3. introducción y capítulos I y II
quitar(*range(157,272))
prev=None; ref=B[156]
for l in (A/'2026-12-10_Intro_Cap1_Cap2_v0.1.md').read_text(encoding='utf8').splitlines():
    l=l.strip()
    if not l: continue
    if l.startswith('### '): k,t='h3',l[4:]
    elif l.startswith('## '): k,t='h2',l[3:]
    elif l.startswith('# '): k,t=('h1b' if prev=='h1' else 'h1'),l[2:]
    elif l.startswith('- '): k,t='b','• '+l[2:]
    else: k,t='p',l
    e=nuevo(k,t); ref.addnext(e); ref=e; prev=k

# 4. capítulo III
quitar(*range(275,281))
sub(292,' con el equipo comercial o, si se acepta la propuesta de no recoger datos de personas, por los autores con datos ficticios',' con datos ficticios')
despues(308,
 nuevo('b','• Entrevistas exploratorias: dos conversaciones con profesionales de otras empresas, un jefe de equipo de ventas del sector (22 de noviembre de 2026, 35 minutos) y una especialista de compras (30 de noviembre de 2026, unos 9 minutos). Se hicieron con su permiso y sirven para entender el proceso y revisar el diseño, no para medir a Torvesa.'),
 nuevo('b','• Cuestionario de zonas de tolerancia (I4): siete preguntas cortas a los colaboradores de Torvesa que atienden clientes y a la gerencia, sobre el tiempo que desean y el máximo que aceptan en cada relación (asesor con cliente, IA con asesor, IA con gerencia y gerencia con cliente). Se aplica dentro de la empresa, con su autorización y solo para fines académicos.'))
fijar(319,'• Trabajo de campo para la línea base: encuestas en la empresa, entrevistas, cronometraje, muestra documental y prueba de recuperación inicial (diciembre de 2026).')
fijar(322,'• Casos de prueba y capacitación del equipo (diciembre de 2026).')
fijar(323,'• Validación del diseño en operación experimental controlada (dos semanas, en diciembre de 2026), según su protocolo: requisitos para empezar, roles, registro diario, criterios para detenerla y cierre (Anexo 8).')
fijar(324,'• Medición posterior, análisis antes y después y redacción de resultados (diciembre de 2026).')
sub(336,'(C1)','(Anexo 1)')

# 5. capítulo IV
despues(355,
 nuevo('h3','Lo que aportan las entrevistas exploratorias'),
 nuevo('p','Para no quedarnos solo con el punto de vista de la empresa, conversamos con dos profesionales de otras organizaciones que viven el mismo ciclo de pedido, asignación, cotización y seguimiento. Los dos aceptaron participar y aquí se nombran solo por su cargo.'),
 nuevo('b','• **Jefe de equipo de ventas de otra empresa del sector.** Revisó 16 afirmaciones sobre el flujo propuesto y, al preguntarle si hoy trabajan así, respondió "no" en 10 y "en parte" en 6, porque todo se hace a mano por Slack, WhatsApp y llamadas. Aprobó las funciones y pidió que la gerencia asigne los clientes y que el aviso se repita a los 15 y a los 30 minutos.'),
 nuevo('b','• **Especialista de compras de otra empresa.** Contó que el tiempo se pierde con los pedidos incompletos y que el historial por número de pedido es "indispensable". También advirtió que 15 minutos le parecían una presión, porque en compras se manejan unas 48 horas, y que los precios no deben salir de la empresa.'),
 nuevo('p','Las dos opiniones sobre el plazo no coinciden, y eso es útil: muestra que el tiempo aceptable depende de quién espera y de qué espera. Por eso el diseño no se queda con un solo número y fija zonas de tolerancia (capítulo V).'))
fijar(367,'La línea base de M1 y M3 se calcula con las fechas y horas de las solicitudes de los últimos tres meses, sin datos de clientes. La de M2 y M4 es la condición sin el sistema de los casos de prueba CP-01 y CP-02. Los resultados se presentan en el capítulo V.')
sub(392,' RQ-22 cambia si se acepta la propuesta de medir la usabilidad sin cuestionarios (capítulo III).','')
fijar(414,'*Nota.* Elaboración propia. En la prueba de concepto solo la gerencia aprueba los borradores.')
for r in P(414).runs: r.font.size=Pt(10)
sub(450,'La Tabla 10 resume','Entre el 6 y el 7 de diciembre se completó en cinco pasos: la página del formulario, una API con validación y límites, cuentas con rol en Slack, la bóveda sincronizada con el registro de solicitudes y el asistente que prepara borradores que la gerencia aprueba. La Tabla 10 resume')
limpio(B[454]); q=P(454)
r=q.add_run('Tabla 10. '); r.bold=True; r.font.size=Pt(10); r=q.add_run('Estado de las funciones del sistema al 7 de diciembre de 2026'); r.italic=True; r.font.size=Pt(10)
F='Funciona en la prueba de concepto'
filas(455,[('Formulario web con consentimiento y aviso de privacidad (RQ-18, RQ-26, RQ-31)',F),('Aviso al equipo con reintentos si el canal falla (RQ-02, RQ-32)',F),('Cinco estados, motivo de pérdida, recordatorio a los 15 minutos y reporte semanal (RQ-05 a RQ-08)','Funcionan; el reporte semanal solo se probó con pruebas automáticas'),('Cuentas con rol: la gerencia asigna y reasigna (RQ-04, RQ-20, RQ-25, RQ-28 a RQ-30)',F),('Hora del primer contacto (RQ-24)',F),('Registro con huellas encadenadas y su verificación (RQ-15 a RQ-17)','Funciona; detectó tres de tres alteraciones'),('Bóveda sincronizada y consulta por Slack según el rol (RQ-09, RQ-13)',F),('Borrador de cotización con el asistente, sin precios y con los documentos citados (RQ-10, RQ-11, RQ-21)','Funciona; tarda entre 14 y 22 segundos'),('Aprobación de la gerencia antes de enviar (RQ-12, RQ-27)',F),('Registro desde el celular de lo que llega por WhatsApp o teléfono (RQ-03)','Diseñado; no programado'),('Borrado o anonimización al vencer el plazo de conservación (RQ-19)','Diseñado; falta fijar el plazo')])
limpio(B[457]); runs(P(457),'*Nota.* Elaboración propia a partir de las pruebas del 6 y 7 de diciembre de 2026, con datos ficticios. Los requisitos RQ-25 a RQ-32 se agregaron después de las entrevistas exploratorias (especificación de requisitos v0.2, 1 de diciembre de 2026). De los 32 requisitos, 27 funcionan, 3 no están programados (RQ-03, RQ-14 y RQ-19) y 2 se miden en la validación (RQ-22 y RQ-23).',10)
despues(457,
 nuevo('h3','Los agentes del sistema'),
 nuevo('p','El asistente se organiza como un grupo de agentes pequeños, cada uno con una sola tarea, según la arquitectura de agentes del capítulo II. Todos comparten la bóveda y ninguno actúa fuera de su tarea:'),
 nuevo('b','• **Recepción:** ordena las solicitudes nuevas y encuentra la ficha del cliente.'),
 nuevo('b','• **Cotizaciones:** busca la plantilla y las cotizaciones anteriores y prepara el borrador, sin precios.'),
 nuevo('b','• **Historial:** responde qué pidió un cliente y qué falta.'),
 nuevo('b','• **Seguimiento:** avisa qué solicitudes siguen sin atender.'),
 nuevo('b','• **Clasificación y cuidado de datos:** revisan si una solicitud está completa y que no salgan datos personales.'),
 nuevo('b','• **Coordinación y avisos:** reparten los pedidos entre los demás y los conectan con Slack.'),
 nuevo('p','El cliente habla siempre con el asesor, el asesor se apoya en los agentes y la gerencia aprueba lo que sale. De esta forma, si un agente se equivoca, el error lo ve el equipo y no el cliente. La primera versión de la página interna, con ocho agentes, ya funciona en un computador con datos ficticios (Figura 12). Si los resultados son buenos, después puede pasar a un servidor con contraseña.'),
 nuevo('cap','@@FIG12'), nuevo('p','@@IMG12'),
 nuevo('nota','@@NF12'),
 nuevo('p','El 10 de diciembre de 2026 se hizo un ensayo con siete de los agentes y diez preguntas para cada uno. Respondieron bien 34 de 35 preguntas de su tema, derivaron al agente correcto o rechazaron 20 de 21 que no les tocaban, y no entregaron datos personales en ninguna de las 14 preguntas trampa. Es un ensayo y no el resultado de la evaluación, porque el equipo corrigió el sistema y la forma de calificar entre los tres intentos.'))
for e in body:
    if e.tag!=qn('w:p'): continue
    p=Paragraph(e,d)
    if p.text=='@@FIG12':
        limpio(e); r=p.add_run('Figura 12. '); r.bold=True; r.font.size=Pt(10); r=p.add_run('Página interna con los agentes del sistema, en la prueba de concepto'); r.italic=True; r.font.size=Pt(10)
    elif p.text=='@@IMG12':
        limpio(e); p.alignment=1; p.paragraph_format.first_line_indent=0; p.paragraph_format.line_spacing=1; p.paragraph_format.keep_with_next=True
        from docx.shared import Cm
        p.add_run().add_picture(str(C.parent/'07_Flujos_Diseno/2026-12-10_Panel_Agentes_capturas/02_oficina_gerencia.jpg'),width=Cm(15.5))
    elif p.text=='@@NF12':
        limpio(e); runs(p,'*Nota.* Elaboración propia. Captura del 10 de diciembre de 2026, con datos ficticios. Los nombres de los personajes son provisionales.',10)
t11=Table(B[461],d); celda(t11.rows[3].cells[1],'Cada borrador del asistente con sus versiones, los documentos que usó, quién lo aprobó y su huella al enviarse'); celda(t11.rows[3].cells[2],'RQ-11, RQ-12, RQ-27, RQ-15')
sub(467,' Durante la validación, la pregunta de quién figura como responsable sigue abierta.','')
quitar(473,502)
sub(484,' (decisión del equipo del 20 de noviembre de 2026)','')
sub(488,'; en la versión anterior también se sumaban al costo del mes, y por eso el Premium bajó de USD 275 a 270','')
celda(Table(B[470],d).rows[0].cells[3],'Estado')

# 6. capítulo V
sub(513,' En esta versión, los resultados de la evaluación todavía no existen: se indica qué se espera, cómo se leerá cada resultado y qué falta para obtenerlo.',' También fija las zonas de tolerancia, es decir, cuánto se puede aceptar en cada relación antes de decir que el sistema falló. Los resultados se completan con las pruebas de diciembre de 2026.')
sub(515,'se construyó el 8 de noviembre de 2026 y recorre','se construyó el 8 de noviembre de 2026, se completó el 7 de diciembre y recorre')
t=P(516).text; k=t.index(' Faltan por publicar')
fijar(516,t[:k]+' Al 7 de diciembre funcionan 27 de los 32 requisitos y el borrador tarda entre 14 y 22 segundos.')
t=P(518).text; k=t.index(' Los casos se ejecutan en el sprint 8')
fijar(518,t[:k]+' Los casos se ejecutan en diciembre de 2026.')
fijar(525,'Los resultados de CP-01, CP-02 y CP-03 se presentan al cerrar las pruebas, con una tabla por caso que muestra la mediana, el mínimo y el máximo de cada condición.')
sub(527,'previstas desde el 30 de noviembre de 2026','en diciembre de 2026')
fijar(534,'Los resultados de M1 y M3 se calculan al terminar las dos semanas, con la regla de lectura de la Tabla 19.')
tbl=copy.deepcopy(B[530])
despues(534,
 nuevo('h2','Zonas de tolerancia'),
 nuevo('p','La Tabla 20 aplica la teoría de la zona de tolerancia a cada relación que toca el sistema. El nivel deseado es lo que se busca y el mínimo aceptable es el límite: entre los dos el resultado se acepta y fuera de ellos se considera una falla que hay que corregir. Como la IA casi no interactúa con el cliente, su zona más estricta no es de tiempo, sino de control: ningún texto sale sin que una persona lo apruebe.'),
 nuevo('cap','@@CAP20'), tbl, nuevo('nota','@@NOTA20'),
 nuevo('p','Los valores son una propuesta inicial. Se confirman con el cuestionario I4 dentro de la empresa, y si los colaboradores o la gerencia responden otra cosa, se usa lo que ellos digan y se explica el cambio.'))
for e in body:
    if e.tag==qn('w:p'):
        p=Paragraph(e,d)
        if p.text=='@@CAP20':
            limpio(e); r=p.add_run('Tabla 20. '); r.bold=True; r.font.size=Pt(10); r=p.add_run('Zonas de tolerancia propuestas para cada relación'); r.italic=True; r.font.size=Pt(10)
        elif p.text=='@@NOTA20':
            limpio(e); runs(p,'*Nota.* Elaboración propia con base en Zeithaml et al. (1993, como se citó en Campos y Nóbrega, 2009). Los niveles deseados salen de las metas, de los requisitos y de las pruebas; los de 30 minutos y 48 horas, de las entrevistas exploratorias, y los de 60 segundos y 1 día son supuestos o límites de diseño por confirmar.',10)
D=[('Relación','Qué se espera','Nivel deseado','Mínimo aceptable','Si se sale de la zona'),
('Asesor con cliente','Primer contacto','Menos de 15 minutos','30 minutos','Se avisa a la gerencia, que reasigna'),
('IA con asesor','Borrador de cotización','Hasta 22 segundos','60 segundos','El asesor cotiza con la plantilla'),
('IA con gestores','Aviso de una solicitud nueva','5 segundos','60 segundos','Se reintenta y queda en una lista'),
('IA con gerencia','Aviso de solicitud sin atender','A los 15 minutos','A los 30 minutos','Se revisa el recordatorio'),
('IA con cliente','Textos sin revisión humana','Ninguno','Ninguno','Se detiene el uso del asistente'),
('Gerencia con cliente','Aprobación de la cotización','1 día laborable','48 horas','El asesor le avisa al cliente la nueva fecha')]
T=Table(tbl,d)
while len(T.rows)>len(D): tbl.remove(T.rows[-2]._tr)
while len(T.rows)<len(D): T.rows[-2]._tr.addnext(copy.deepcopy(T.rows[-2]._tr))
for r,f in zip(T.rows,D):
    for c,x in zip(r.cells,f): celda(c,x)
def anchos(tb,ws):
    g=tb._tbl.tblGrid.findall(qn('w:gridCol'))
    for x,w in zip(g,ws): x.set(qn('w:w'),str(w))
    for r in tb.rows:
        for c,w in zip(r.cells,ws): c._tc.tcPr.find(qn('w:tcW')).set(qn('w:w'),str(w))
anchos(T,[1650,1950,1650,1550,2271]); anchos(t19,[800,2271,1900,2400,1700])
for r in T.rows:
    pr=r._tr.get_or_add_trPr(); x=OxmlElement('w:cantSplit'); pr.append(x)
    for c in r.cells:
        for q in c.paragraphs: q.paragraph_format.keep_with_next=True
fijar(536,'La usabilidad (M6) se mide con el cuestionario SUS en su versión validada en español, que responden los colaboradores de Torvesa que usan el sistema. La meta es un puntaje de 68 o más (Sevilla-Gonzalez et al., 2020).')
sub(539,'los antecedentes del capítulo II','el estado del arte del capítulo II')
fijar(537,'El puntaje se presenta al cerrar las dos semanas de prueba.')

# 7. capítulo VI
sub(547,'En esta versión son provisionales: las de los objetivos OE1, OE4 y OE5 dependen del trabajo de campo y de la validación, y se reescriben con sus resultados.','Las de los objetivos OE1, OE4 y OE5 se completan con los resultados de las pruebas de diciembre de 2026.')
sub(548,' La línea base con datos de la empresa está pendiente.',' Las entrevistas a dos profesionales de otras empresas confirman que el problema no es solo de Torvesa.')
t=P(550).text; k=t.index(' Faltan cuatro')
fijar(550,t[:k]+' Al 7 de diciembre de 2026 funcionan 27 de los 32 requisitos.')
fijar(551,'**Sobre el OE4 (validación).** El diseño de la evaluación está completo: tres casos de prueba, una regla de lectura fijada antes de medir y zonas de tolerancia para cada relación. La conclusión se escribe con los resultados.')
fijar(552,'**Sobre el OE5 (documentación y transferencia).** El manual de operación y los lineamientos de uso de la información se entregan al equipo de Torvesa al cerrar las pruebas.')
for i in (550,):
    x=P(i).text; m='Sobre el OE3 (prototipo funcional de los componentes).'
    if x.startswith(m): fijar(i,'**'+m+'**'+x[len(m):])
# 8. anexos
fijar(645,'Anexo 1. Instrumentos (encuestas, guía de entrevista y cuestionario de zonas de tolerancia), consentimiento informado y pedido de autorización a la empresa.')
sub(649,'modelo financiero versión 0.2','modelo financiero versión 0.3'); sub(649,'herramientas versión 0.2','herramientas versión 0.3')
fijar(653,'Anexo 9. Casos de prueba CP-01 a CP-03.')
sub(654,' y un spike',' y una investigación corta')

# 9. referencias: agregar y quitar lo que ya no se cita
NUE=['Campos, D. F., y Nóbrega, K. C. (2009). Importance and the zone of tolerance of customer expectations of fast food services. *Journal of Operations and Supply Chain Management, 2*(2), 56–71. https://ageconsearch.umn.edu/record/289336',
'Dumas, M., Fournier, F., Limonad, L., Marrella, A., Montali, M., Rehse, J.-R., Accorsi, R., Calvanese, D., De Giacomo, G., Fahland, D., Gal, A., La Rosa, M., Völzer, H., y Weber, I. (2022). *AI-augmented business process management systems: A research manifesto* [Preprint]. arXiv. https://doi.org/10.48550/arXiv.2201.12855',
'Feng, K. J. K., McDonald, D. W., y Zhang, A. X. (2025). *Levels of autonomy for AI agents* [Preprint]. arXiv. https://doi.org/10.48550/arXiv.2506.12469',
'Haber, S., y Stornetta, W. S. (1991). How to time-stamp a digital document. *Journal of Cryptology, 3*, 99–111. https://doi.org/10.1007/BF00196791',
'Ren, Y., y Zhang, R. (2026, 28 de abril). Chatbot frustration is real: Hidden costs and best practices. *California Management Review Insights*. https://cmr.berkeley.edu/assets/documents/pdf/2026-04-chatbot-frustration-is-real-hidden-costs-and-best-practices.pdf',
'Wang, L., Ma, C., Feng, X., Zhang, Z., Yang, H., Zhang, J., Chen, Z., Tang, J., Chen, X., Lin, Y., Zhao, W. X., Wei, Z., y Wen, J.-R. (2024). A survey on large language model based autonomous agents. *Frontiers of Computer Science, 18*(6), Artículo 186345. https://doi.org/10.1007/s11704-024-40231-1']
texto='\n'.join(''.join(x.text or '' for x in e.iter(qn('w:t'))) for e in body if B.index(e)<563 or e not in B) if False else '\n'.join(''.join(x.text or '' for x in e.iter(qn('w:t'))) for e in body)
cuerpo=texto[:texto.rindex('REFERENCIAS BIBLIOGRÁFICAS')]
CLAVE={'Agile Business':'Agile Business','Amazon Web':'AWS','Asamblea Nacional':'LOPDP','Presidencia de':'Decreto Ejecutivo 904','Comisión Económica':'CEPAL','Instituto Ecuatoriano':'IESS','Servicio de Rentas':'SRI','Superintendencia de':'SCVS','National Institute':'NIST','McKinsey & Company':'McKinsey & Company','U.S. Bureau':'U.S. Bureau','Object Management':'Object Management','Salesforce Research':'Salesforce Research','Banco Central':'Banco Central','Ministerio del':'Ministerio del Trabajo','IFRS':'IFRS','Código del':'Código del Trabajo','Ley de':'Ley de Comercio','Redacción':'Redacción','CB Insights':'CB Insights','Ekos':'Ekos'}
quit=[]
for i in range(564,644):
    t=P(i).text
    k=next((v for a,v in CLAVE.items() if t.startswith(a)),re.split(r'[,.]',t)[0])
    y=re.search(r'\((\d{4}[a-z]?|s\. f\.(?:-[a-z])?)',t)
    if not y or t.startswith(('Código','Ley de','Presidencia','Asamblea')): continue
    y=y.group(1)
    ok=any(y in cuerpo[m.start():m.start()+90] for m in re.finditer(re.escape(k),cuerpo))
    if not ok: quit.append(t[:70]); quitar(i)
print('REFERENCIAS QUITADAS:',*quit,sep='\n  ')
import unicodedata
ky=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
for s in NUE:
    sobre=[B[i] for i in range(564,644) if B[i].getparent() is not None and ky(Paragraph(B[i],d).text)>ky(s)]
    e=nuevo('ref',s)
    (sobre[0].addprevious(e) if sobre else [B[i] for i in range(564,644) if B[i].getparent() is not None][-1].addnext(e))

# 9b. ajustes de Victor del 10-dic por la tarde (v0.2)
i1=next(e for e in body if e.tag==qn('w:p') and Paragraph(e,d).text.startswith('• Encuesta a colaboradores (I1)'))
t=Paragraph(i1,d).text
limpio(i1); runs(Paragraph(i1,d),t[:t.index(' Incluye la escala')]+' Meta M4.')
i4=next(e for e in body if e.tag==qn('w:p') and Paragraph(e,d).text.startswith('• Cuestionario de zonas de tolerancia (I4)'))
for x in (nuevo('b','• Ficha de datos de la empresa (I6): una hoja que llena la gerencia con cifras generales, como las solicitudes al mes o el valor de una obra, sin nombres ni datos de clientes. Sirve para reemplazar los supuestos del análisis económico.'),
          nuevo('b','• Escala de usabilidad SUS (I5): 10 preguntas en su versión validada en español (Sevilla-Gonzalez et al., 2020), solo para quienes usan el sistema durante la validación. Meta M6.')): i4.addnext(x)
k=next(e for e in body if e.tag==qn('w:p') and Paragraph(e,d).text.startswith('Como ejercicio exploratorio, el modelo de Kano'))
t=Paragraph(k,d).text
A0='el modelo de Kano se aplicó con un formulario a siete personas de otras empresas que atienden clientes o compran, ninguna de Torvesa.'
assert A0 in t
limpio(k); runs(Paragraph(k,d),t.replace(A0,'el modelo de Kano se aplicó con un formulario a siete personas de fuera de Torvesa (Tabla 2).'))
h=next(e for e in body if e.tag==qn('w:p') and Paragraph(e,d).text=='Lo que aportan las entrevistas exploratorias')
Paragraph(h,d).runs[0].text='Lo que aportan las entrevistas y la encuesta exploratoria'
for e in list(body):
    if e is h: continue
    for x in e.iter(qn('w:t')):
        if x.text and e is not k: x.text=re.sub(r'Tabla (\d+)',lambda m:'Tabla %d'%(int(m[1])+1 if int(m[1])>1 else 1),x.text)
# en el párrafo de Kano la cita a la Tabla 2 ya es la nueva
fin=next(e for e in body if e.tag==qn('w:p') and Paragraph(e,d).text.startswith('Las dos opiniones sobre el plazo'))
kt=copy.deepcopy(B[530]); K=Table(kt,d)
KD=[('Función','Obligatoria','De rendimiento','Atractiva','Indiferente'),('Registro de la solicitud',1,2,2,2),('Aviso de solicitud nueva',0,2,1,4),('Responsable y hora del primer contacto',0,3,1,3),('Recordatorio',1,2,3,1),('Historial del cliente',1,1,1,4),('Borrador de cotización con IA',2,2,1,2),('Permiso para usar los datos',1,1,1,4),('Sin datos personales en la IA',0,2,1,4),('Cuentas individuales',0,2,1,3),('Consulta sin conexión',0,2,1,4)]
while len(K.rows)<len(KD): K.rows[-2]._tr.addnext(copy.deepcopy(K.rows[-2]._tr))
anchos(K,[3171,1400,1600,1400,1500])
for r,f in zip(K.rows,KD):
    for c,x in zip(r.cells,f): celda(c,str(x))
    r._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
    for c in r.cells: c.paragraphs[0].paragraph_format.keep_with_next=True
cp=nuevo('cap',''); r=Paragraph(cp,d).add_run('Tabla 2. '); r.bold=True; r.font.size=Pt(10); r=Paragraph(cp,d).add_run('Encuesta Kano: cómo valoraron cada función siete personas'); r.italic=True; r.font.size=Pt(10)
nt=nuevo('nota',''); runs(Paragraph(nt,d),'*Nota.* Elaboración propia. Número de personas. Formulario del 22 de noviembre de 2026. En cuentas individuales hay seis respuestas válidas.',10)
ref=fin
for x in (nuevo('p','También aplicamos una encuesta con el modelo de Kano a siete personas de fuera de Torvesa, que pregunta cómo se sentirían si una función está y si falta (Tabla 2). El recordatorio fue lo que más gustó y el registro, el responsable y el borrador con IA tuvieron pocas respuestas indiferentes frente al resto. Como solo una de las siete personas trabaja en ventas y tres contestaron casi todo igual, los datos orientan el diseño, pero no hablan de Torvesa.'),cp,kt,nt):
    ref.addnext(x); ref=x
# índices: el de contenido empieza en el resumen; los de tablas y figuras pasan a los anexos
from docx.oxml.ns import qn as _q
def sin_titulo(e,txt,salto):
    p=Paragraph(e,d); p.style=d.styles['Normal']; limpio(e); p.alignment=1
    r=p.add_run(txt); r.bold=True; r.font.size=Pt(12); p.paragraph_format.page_break_before=salto
    p.paragraph_format.first_line_indent=0; p.paragraph_format.keep_with_next=True
sin_titulo(B[42],'ÍNDICE DE CONTENIDO',True)
sin_titulo(B[141],'ANEXO 11. ÍNDICE DE TABLAS',True); sin_titulo(B[143],'ANEXO 12. ÍNDICE DE FIGURAS',False)
ref=B[654]
for x in (nuevo('p','Anexo 11. Índice de tablas.'),nuevo('p','Anexo 12. Índice de figuras.')):
    x.remove(x.pPr); x.insert(0,copy.deepcopy(B[654].pPr)); ref.addnext(x); ref=x
for i in (141,142,143,144): ref.addnext(B[i]); ref=B[i]

# 10. rótulos con estilo, para los índices
st=d.styles
for n in('RotuloTabla','RotuloFigura'):
    s=st.add_style(n,1); s.base_style=st['Normal']; s.paragraph_format.keep_with_next=True
for e in body:
    if e.tag!=qn('w:p'): continue
    p=Paragraph(e,d); m=re.match(r'(Tabla|Figura) \d+\. ',p.text)
    if m and p.runs and p.runs[0].bold: p.style=st['Rotulo'+m.group(1)]
d.save(SAL)
