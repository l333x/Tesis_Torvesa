"""SRS v0.2 para personas, en el formato de los deberes de IR (UPS, Times New Roman, tablas APA)."""
import sys
from pathlib import Path
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, "F:/Obsidian/Tesis_Torvesa/99_Scripts/gestion")
from datos_srs import R, HU, DEF, SC, MODULOS  # noqa
from estilo_docx import a_pdf  # noqa

D = Path("F:/Obsidian/Tesis_Torvesa/07_Flujos_Diseno")
OUT = D / "2026-12-01_SRS_TEAMSLASH_v0.2.docx"

doc = Document()
for s in doc.sections:
    s.top_margin = s.bottom_margin = Cm(2.5); s.left_margin = s.right_margin = Cm(2.5)
st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(12)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
st.paragraph_format.line_spacing = 1.5; st.paragraph_format.space_after = Pt(6)
for n, tam in [("Heading 1", 12), ("Heading 2", 12)]:
    h = doc.styles[n]; h.font.name = "Times New Roman"; h.font.size = Pt(tam); h.font.bold = True
    h.font.color.rgb = RGBColor(0, 0, 0); rf = h.element.rPr.rFonts
    for a in ('w:asciiTheme', 'w:hAnsiTheme', 'w:eastAsiaTheme', 'w:cstheme'):
        if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]
    for a in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'): rf.set(qn(a), 'Times New Roman')
    h.paragraph_format.space_before = Pt(12); h.paragraph_format.space_after = Pt(6)
doc.styles["Heading 2"].font.italic = False

def p(txt, centrado=False, negrita=False, cursiva=False, tam=None, antes=0, despues=6, sangria=True):
    par = doc.add_paragraph()
    if centrado: par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    else: par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    par.paragraph_format.space_before = Pt(antes); par.paragraph_format.space_after = Pt(despues)
    r = par.add_run(txt); r.bold = negrita; r.italic = cursiva
    if tam: r.font.size = Pt(tam)
    return par

def vin(items):
    for t in items:
        par = doc.add_paragraph(style="List Bullet"); par.paragraph_format.space_after = Pt(2)
        par.add_run(t)

def borde(celda, lados):
    tcPr = celda._tc.get_or_add_tcPr(); b = OxmlElement("w:tcBorders")
    for lado in ("top", "left", "bottom", "right"):
        e = OxmlElement(f"w:{lado}")
        if lado in lados: e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "8"); e.set(qn("w:color"), "000000")
        else: e.set(qn("w:val"), "nil")
        b.append(e)
    tcPr.append(b)

NT = [0]
def tabla(titulo, cab, filas, anchos, tam=10, nota=None):
    NT[0] += 1
    t1 = doc.add_paragraph(); t1.paragraph_format.space_before = Pt(8); t1.paragraph_format.space_after = Pt(0)
    t1.paragraph_format.keep_with_next = True; t1.add_run(f"Tabla {NT[0]}").bold = True
    t2 = doc.add_paragraph(); t2.paragraph_format.space_after = Pt(4); t2.paragraph_format.keep_with_next = True
    t2.add_run(titulo).italic = True
    tb = doc.add_table(rows=1, cols=len(cab)); tb.alignment = WD_TABLE_ALIGNMENT.CENTER; tb.autofit = False
    for j, c in enumerate(cab):
        cel = tb.rows[0].cells[j]; cel.text = ""; r = cel.paragraphs[0].add_run(c); r.bold = True; r.font.size = Pt(tam)
        borde(cel, ("top", "bottom"))
    for k, f in enumerate(filas):
        row = tb.add_row()
        for j, c in enumerate(f):
            cel = row.cells[j]; cel.text = ""
            partes = c if isinstance(c, list) else [c]
            for i, parte in enumerate(partes):
                par = cel.paragraphs[0] if i == 0 else cel.add_paragraph()
                par.paragraph_format.line_spacing = 1.0; par.paragraph_format.space_after = Pt(2)
                if isinstance(parte, tuple):
                    txt, est = parte
                    r = par.add_run(txt); r.font.size = Pt(tam - (1 if est == "chico" else 0))
                    r.bold = est == "negrita"; r.italic = est == "chico"
                else:
                    r = par.add_run(parte); r.font.size = Pt(tam)
            borde(cel, ("bottom",) if k == len(filas) - 1 else ())
    hdr = tb.rows[0]._tr.get_or_add_trPr(); th = OxmlElement("w:tblHeader"); hdr.append(th)
    for cel in tb.rows[0].cells:
        for par in cel.paragraphs: par.paragraph_format.keep_with_next = True
    for row in tb.rows:
        tr = row._tr.get_or_add_trPr(); cs = OxmlElement("w:cantSplit"); tr.append(cs)
        for j, w in enumerate(anchos): row.cells[j].width = Cm(w)
    if nota:
        n = doc.add_paragraph(); n.paragraph_format.space_before = Pt(3)
        r = n.add_run("Nota. "); r.italic = True; r.font.size = Pt(10)
        n.add_run(nota).font.size = Pt(10)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)

NF = [0]
def figura(ruta, titulo, ancho=15.5, nota=None):
    NF[0] += 1
    t1 = doc.add_paragraph(); t1.paragraph_format.keep_with_next = True; t1.paragraph_format.space_after = Pt(0)
    t1.add_run(f"Figura {NF[0]}").bold = True
    t2 = doc.add_paragraph(); t2.paragraph_format.keep_with_next = True; t2.add_run(titulo).italic = True
    im = doc.add_paragraph(); im.alignment = WD_ALIGN_PARAGRAPH.CENTER; im.paragraph_format.keep_with_next = bool(nota)
    im.add_run().add_picture(str(ruta), width=Cm(ancho))
    if nota:
        n = doc.add_paragraph(); r = n.add_run("Nota. "); r.italic = True; r.font.size = Pt(10); n.add_run(nota).font.size = Pt(10)

def h1(t): doc.add_heading(t, level=1)
def h2(t): doc.add_heading(t, level=2)
def salto(): doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

MOSCOW = {"Alta": "Must", "Media": "Should", "Baja": "Could", "No entra en esta entrega": "Won't"}
ISO = {"RQ-01": "Eficiencia de desempeño (comportamiento temporal)", "RQ-02": "Eficiencia de desempeño (comportamiento temporal) y Seguridad (confidencialidad)",
       "RQ-31": "Capacidad de interacción (protección contra errores del usuario)", "RQ-32": "Fiabilidad (tolerancia a fallos)",
       "RQ-18": "Seguridad (confidencialidad)", "RQ-20": "Seguridad (autenticidad)", "RQ-29": "Seguridad (responsabilidad)",
       "RQ-12": "Seguridad (integridad)", "RQ-27": "Seguridad (responsabilidad)", "RQ-21": "Seguridad (confidencialidad)",
       "RQ-15": "Seguridad (integridad)", "RQ-16": "Seguridad (integridad)", "RQ-17": "Seguridad (confidencialidad)",
       "RQ-19": "Seguridad (confidencialidad)", "RQ-14": "Fiabilidad (disponibilidad)", "RQ-22": "Capacidad de interacción"}
iso = lambda rid: ISO.get(rid, "Adecuación funcional")
mos = lambda pri: MOSCOW[pri]

# ---------------- Portada ----------------
for _ in range(2): p("")
p("UNIVERSIDAD POLITÉCNICA SALESIANA", True, True, despues=0)
p("SEDE QUITO", True, True, despues=0)
p("CARRERA DE NEGOCIOS DIGITALES", True, True)
p("")
p("Asignatura: Ingeniería de Requerimientos, Usabilidad y UX", True)
for _ in range(3): p("")
p("Proyecto final. Especificación de requerimientos (SRS) del sistema de gestión comercial de la Constructora Torvesa, según la norma ISO/IEC/IEEE 29148:2018", True, True, tam=14)
p("Versión 0.2", True)
for _ in range(2): p("")
p("Estudiantes:", True, despues=0); p("Victor Segura Heredia", True, despues=0); p("Diego Bermeo", True)
p("")
p("Docente:", True, True, despues=0); p("Ing. Joshua Gabriel Proaño Delgado", True)
for _ in range(3): p("")
p("Quito, diciembre de 2026", True)
salto()

# ---------------- 1 Introducción ----------------
h1("1. Introducción")
h2("1.1 Datos generales")
tabla("Datos del trabajo", ["Campo", "Contenido"], [
 ["Estudiantes", "Victor Segura Heredia y Diego Bermeo"],
 ["Proyecto de titulación", "Diseño de un sistema de automatización para la gestión comercial en la Constructora Torvesa"],
 ["Solución digital", "TEAMSLASH, un sistema que recibe los pedidos de cotización, avisa al equipo comercial y guarda el historial de cada cliente"],
 ["Prototipo navegable", "https://teamslash-torvesa.vercel.app"],
 ["Versión del documento", "0.2, del 1 de diciembre de 2026"],
 ["Revisión formal", "J. S. M. A., estudiante de la UPS de otra tesis, el 30 de noviembre de 2026"],
 ["Archivo de apoyo", "Hoja de cálculo con la matriz de trazabilidad y el registro de cambios"],
], [4.5, 11.5])
h2("1.2 Propósito")
p("Este documento dice qué debe hacer el sistema de gestión comercial de Torvesa y cómo se comprueba que lo hace. Lo usamos nosotros para construir y probar el prototipo, la gerencia de Torvesa para aprobarlo, la tutora para revisar el alcance de la tesis y el docente para evaluar el proceso de ingeniería de requerimientos, que seguimos en el orden del SWEBOK v4: elicitación, análisis, especificación, validación y gestión.")
h2("1.3 De dónde sale la información")
p("Este documento no parte de cero. Desde mayo de 2026 venimos trabajando en la tesis sobre Torvesa, y todo lo que hicimos en estos meses está guardado con su fecha en la carpeta de trabajo de la tesis, que llevamos como una bóveda de notas con su historial de cambios. Ahí están el censo al personal, el primer prototipo, la elicitación de octubre, los Deberes 1 y 2 y las sesiones de validación. Para armar esta especificación juntamos esa información y la ordenamos con lo que vimos en clase, así que cada cifra que aparece aquí se puede rastrear hasta el documento de donde salió.")
p("Usamos Claude, un asistente de inteligencia artificial, como apoyo para ordenar ese material, proponer la redacción y revisar que los requerimientos no se contradigan entre sí. Las entrevistas, las decisiones de prioridad, la revisión de cada cambio y la versión final las hicimos nosotros, y por eso también respondemos por lo que dice el documento. Todas las tablas y figuras son de elaboración propia.")
h2("1.4 Términos usados")
tabla("Términos del documento", ["Término", "Qué quiere decir aquí"], [
 ["Solicitud", "Pedido de cotización o de información que hace un cliente"],
 ["Primer contacto", "El momento en que el asesor logra hablar con el cliente. Una llamada sin respuesta no cuenta"],
 ["Criterio de aceptación", "La prueba que dice si el requerimiento se cumple o no, con un número o con un sí o un no"],
 ["MoSCoW", "Forma de priorizar: Must (tiene que estar), Should (debería), Could (podría) y Won't (esta vez no)"],
 ["INVEST", "Revisión de una historia de usuario: independiente, negociable, valiosa, estimable, pequeña y que se puede probar"],
 ["Validar y verificar", "Validar es preguntar si el requerimiento es el correcto. Verificar es revisar si está bien escrito"],
 ["Solicitud de cambio (SC)", "Pedido de un usuario para cambiar algo ya especificado"],
 ["Línea base", "La versión oficial de referencia. Desde ahí todo cambio se registra"],
 ["Registro sellado", "Registro de eventos donde cada evento guarda una huella del anterior, así que cambiar uno se nota"],
 ["LOPDP", "Ley Orgánica de Protección de Datos Personales del Ecuador, de 2021"],
], [5.0, 11.0])

# ---------------- 2 Descripción general ----------------
salto()
h1("2. Descripción general")
h2("2.1 El problema")
p("En Torvesa los pedidos de cotización llegan sobre todo al WhatsApp personal de los socios y los ingenieros, que pasan buena parte del día en obra. En el censo que hicimos en mayo de 2026 a las 5 personas de la gerencia y la operación, 4 dijeron que reciben clientes en su celular personal, el 40 % revisa los mensajes cada 3 o 4 horas y el 20 % solo al llegar a casa. El resultado es que nadie se entera a tiempo, no hay un responsable claro y, si un vendedor se va, el historial del cliente se va con su teléfono. Además, 4 de las 5 personas dijeron que un cliente se enfría si no se le contesta en menos de 15 minutos, y de ahí sale la meta de tiempo que usamos en todo el documento.")
h2("2.2 Objetivos de la solución")
p("La solución busca 5 resultados, que son los mismos que mide la tesis:")
vin(["responder a cada solicitud en menos de 15 minutos", "cotizar más rápido, sin empezar cada cotización desde cero",
     "perder menos clientes antes del primer contacto", "que el historial de cada cliente sea de la empresa y no de cada vendedor",
     "poder probar que el registro de lo que pasó con cada solicitud no se alteró"])
h2("2.3 Alcance y solución digital")
p("La tesis no traía un software terminado, así que delimitamos la solución digital así. TEAMSLASH parte de un primer prototipo que ya está en línea, con un formulario web, un servidor propio con su base de datos y avisos al equipo por un servicio de mensajería. El sistema que especificamos hace 4 cosas, en este orden:")
vin(["recibe la solicitud desde el formulario web y le confirma al cliente que lo van a contactar",
     "avisa al equipo comercial en segundos y deja que una persona la tome como responsable",
     "guarda la ficha y el historial de cada cliente, para que cualquiera del equipo pueda retomarlo, con un asistente de IA que propone borradores de cotización que siempre revisa una persona",
     "registra lo que pasa con cada solicitud de forma que no se pueda cambiar sin que se note"])
p("Quedan fuera la negociación, la facturación, el avance de obra, el envío automático de cotizaciones y una aplicación móvil propia, porque no son parte de la atención comercial o porque no se pueden construir antes del 4 de enero de 2027. La sección 7.2 explica cada caso.")
h2("2.4 Partes interesadas")
p("Antes de escribir los requerimientos ubicamos a todos los que tienen algo que ver con el sistema. La Tabla 3 dice qué papel tiene cada uno, qué le interesa y cuánto puede influir en el proyecto, y la Figura 1 los ordena por qué tan cerca están del uso diario. Eso nos sirvió para decidir a quién validar: no tenía sentido preguntarle a la tutora cómo se toma una solicitud, pero sí a alguien que atiende pedidos todos los días.")
tabla("Partes interesadas con su rol, interés e influencia", ["Parte interesada", "Rol", "Qué le interesa", "Interés", "Influencia"], [
 ["Gerencia de Torvesa", "Autoriza, financia y decide si se adopta", "Saber qué pasa con cada cliente sin preguntar a cada vendedor", "Alto", "Alta"],
 ["Coordinadores comerciales", "Reciben el aviso y hacen el primer contacto, muchas veces desde la obra", "Enterarse a tiempo sin saturarse de mensajes", "Alto", "Media"],
 ["Quien cotiza", "Prepara las cotizaciones", "No empezar de cero y que la IA no invente precios", "Alto", "Media"],
 ["Otros colaboradores", "Consultan el historial cuando el titular no está", "Encontrar el historial completo", "Medio", "Baja"],
 ["Clientes y prospectos", "Llenan el formulario y son los dueños de sus datos", "Respuesta rápida y privacidad", "Medio", "Media"],
 ["Equipo de titulación", "Diseña, construye y mantiene el sistema", "Que funcione y que se pueda medir", "Alto", "Alta"],
 ["Tutora de la tesis", "Autoridad académica", "Que el alcance sea realizable y esté sustentado", "Medio", "Alta"],
 ["Superintendencia de Protección de Datos", "Ente de control", "Que se cumpla la LOPDP", "Bajo", "Alta"],
 ["Proveedores de servicios", "Mensajería, IA y servidores que usa el sistema", "Sus condiciones de uso y precio", "Bajo", "Media"],
], [3.6, 4.2, 4.6, 1.6, 2.0], 9.5)
figura(D / "2026-12-01_Cebolla_Interesados_v0.2.png", "Diagrama de cebolla de los interesados del sistema", 16)
h2("2.5 Restricciones")
tabla("Restricciones tecnológicas, del entorno, normativas y de proyecto", ["Restricción", "Tipo"], [
 ["Construir sobre lo que ya tiene el primer prototipo: formulario en Vercel, servidor en Railway, base de datos PostgreSQL y avisos en Slack", "Tecnológica"],
 ["La bóveda de conocimiento va en Obsidian, en archivos de texto (Markdown)", "Tecnológica"],
 ["El registro sellado usa huellas SHA-256 encadenadas, sin cadena de bloques", "Tecnológica"],
 ["Obsidian no da permisos por usuario dentro de una misma bóveda", "Tecnológica"],
 ["La señal en obra es limitada", "Del entorno"],
 ["Cumplir la LOPDP y su reglamento", "Normativa"],
 ["El documento final de la tesis se entrega el 4 de enero de 2027", "De proyecto"],
 ["Somos 2 estudiantes con un presupuesto limitado", "De proyecto"],
 ["No se recogen datos de personas de Torvesa hasta tener la autorización, así que las técnicas con personas se hicieron con personas de otras empresas y con su consentimiento", "De proyecto"],
], [13.0, 3.0])
h2("2.6 Supuestos")
vin(["la gerencia de Torvesa autoriza la validación del diseño en operación experimental controlada, que gestiona Diego",
     "el volumen semanal de solicitudes es bajo pero de alto valor, según el primer prototipo",
     "los servicios de mensajería y de IA mantienen sus condiciones de uso y su precio, y el costo por consulta a la IA se estima antes de la versión 1.0"])

# ---------------- 3 Elicitación ----------------
salto()
h1("3. Elicitación")
p("Usamos 8 técnicas. Cuatro fueron con personas reales: el censo al personal de Torvesa, el cuestionario y las dos entrevistas con usuarios de otras empresas. Las otras cuatro fueron con documentos y modelos. La Tabla 5 dice cómo se planificó cada una, dónde está la evidencia y qué encontramos, y las evidencias que no están en otros documentos van en los anexos.")
tabla("Técnicas de elicitación aplicadas", ["Técnica", "Planificación", "Evidencia", "Hallazgos"], [
 ["Entrevista estructurada en censo", "Mayo de 2026. 8 preguntas a las 5 personas clave de la gerencia y la operación de Torvesa. La hicimos Victor y Diego", "Informe final del primer prototipo, pp. 9-10, Tabla 1", "4 de 5 reciben clientes en su WhatsApp personal, el 40 % revisa mensajes cada 3 o 4 horas, 4 de 5 ponen 15 minutos como límite, 3 de 5 quieren saber por qué se pierden clientes y 4 de 5 pidieron un módulo de avance de obra, que se descartó"],
 ["Prototipo funcional (primera versión)", "Julio de 2026, en el proyecto integrador. 10 envíos de prueba desde la red móvil de una obra", "Informe final del primer prototipo, pp. 23-24, Tabla 3", "El aviso llegó en 3,2 segundos en promedio, el primer contacto tomó de 4 a 11 minutos y se registraron el 100 % de los envíos. De ahí salió el botón para abrir la ficha"],
 ["Cuestionario de funciones (modelo Kano)", "22 de noviembre de 2026, por Google Forms. Las 10 funciones del Deber 1, con importancia de 1 a 5 y preguntas abiertas. 7 personas de fuera de Torvesa", "Respuestas y tablas del Deber 1 y Anexo B", "6 de las 10 funciones salieron indiferentes, el recordatorio fue la que más gustó y el borrador con IA salió como básico. Solo una de las 7 personas trabaja en ventas, así que se toma como orientación"],
 ["Entrevista semiestructurada y recorrido guiado", "22 de noviembre de 2026, por videollamada, 35 minutos. 12 preguntas abiertas y 16 frases sobre las historias, con guion y acta preparados antes", "Cuestionario y acta firmados con firma electrónica por C. A. R. S. y captura de la reunión (Anexo A)", "Definición de cliente atendido, asignación por la gerencia, aviso a los 15 y 30 minutos y los datos del aviso y de la ficha. Salieron las solicitudes de cambio SC-01 a SC-04"],
 ["Análisis de documentos y de la ley", "Del 11 al 25 de octubre de 2026, Victor", "Matriz de afirmaciones y fichas de fuentes de la tesis", "La LOPDP pide consentimiento, usar los datos mínimos y fijar un plazo de conservación. Ninguna fuente respalda un plazo exacto de respuesta, por eso los 15 minutos son una meta de diseño"],
 ["Análisis de herramientas que ya existen", "Del 19 al 25 de octubre de 2026, Diego", "Inventario de herramientas de la tesis", "Solo una herramienta integra el WhatsApp oficial y exige un contrato de 6 meses. Otras dos tienen planes gratis para 2 o 3 usuarios"],
 ["Modelado del proceso actual", "25 de octubre de 2026, Diego", "Diagrama del proceso actual de la tesis", "5 puntos donde se pierde tiempo o información: la espera, la asignación informal, la cotización desde cero, el seguimiento de memoria y el historial en celulares"],
 ["Entrevista corta y prueba del prototipo", "30 de noviembre de 2026, en persona, unos 9 minutos de grabación. 5 preguntas y el recorrido del flujo, con guion preparado antes", "Informe firmado por A. C. y fotos (Anexo C y sección 6.3)", "Los pedidos incompletos son donde más tiempo se pierde (SC-05), propuso asignar por área (SC-06) y confirmó el historial y que los precios de los proveedores no salen de la empresa"],
], [3.0, 4.0, 3.4, 5.6], 9)

# ---------------- 4 Análisis ----------------
h1("4. Análisis")
h2("4.1 Clasificación de los requerimientos")
nf = [x for x in R if x[4].startswith("No funcional")]
tabla("Clasificación de los requerimientos", ["Clase", "Cantidad", "Cuáles"], [
 ["Funcionales de producto", str(sum(1 for x in R if x[4] == "Funcional")), "Lo que el sistema hace: registrar, avisar, tomar, asignar, recordar, reportar, la ficha, las plantillas y el borrador"],
 ["No funcionales de producto", str(len(nf)), "Cómo debe comportarse: " + ", ".join(x[0] for x in nf) + ". De ellos, RQ-17, RQ-18, RQ-19 y RQ-21 los exige la LOPDP"],
 ["De proyecto", str(sum(1 for x in R if x[4] == "De proyecto")), "RQ-23, la prueba de 2 semanas con solicitudes reales"],
 ["Restricciones tecnológicas y de proyecto", "9", "Las de la Tabla 4"],
], [4.5, 2.0, 9.5])
p("Las restricciones de calidad de servicio dicen qué tan bien tiene que funcionar el sistema, y por eso tienen 3 niveles: el peor valor que todavía se acepta, la meta y el ideal. La Tabla 7 las resume.")
tabla("Restricciones de calidad de servicio", ["Requerimiento", "Qué se mide", "Peor aceptable", "Meta", "Ideal"], [
 ["RQ-02", "Segundos entre el registro y el aviso", "Ningún aviso pasa de 60 s", "19 de cada 20 en 5 s o menos (el primer prototipo midió 3,2 s)", "1 s o menos"],
 ["RQ-06 y RQ-24", "Tiempo típico hasta el primer contacto", "Igual que hoy", "Menos de 15 minutos (meta de diseño)", "Menos de 5 minutos"],
 ["RQ-13", "Minutos para encontrar el historial de un cliente ajeno", "Igual que hoy", "2 minutos o menos", "30 segundos o menos"],
 ["RQ-16", "Alteraciones detectadas", "100 %", "100 %", "100 %"],
], [2.4, 4.4, 3.0, 3.8, 2.4], 9.5)
p("Los no funcionales, y los funcionales que tienen un límite de tiempo o de seguridad, se relacionan con las características de calidad de la norma ISO/IEC 25010:2023 en la Tabla 8. Usamos los nombres de la versión 2023, que cambió \"usabilidad\" por \"capacidad de interacción\" y suma 9 características. Los funcionales que no aparecen en la tabla corresponden a la adecuación funcional.")
tabla("Relación con la norma ISO/IEC 25010:2023", ["ID", "Requerimiento", "Tipo", "Característica (subcaracterística)"],
      [[r[0], r[2], r[4], ISO[r[0]]] for r in R if r[0] in ISO], [1.7, 5.3, 3.4, 5.6], 9.5)
h2("4.2 Conflictos y cómo se resolvieron")
p("Las dos personas que validaron el sistema trabajan en cosas parecidas pero no iguales, porque una vende y la otra compra, y en 3 puntos dijeron cosas distintas. Lo resolvimos con lo que ellos mismos explicaron y no por gusto nuestro. Hubo un cuarto conflicto dentro del equipo, sobre cuántos requerimientos debían ser Must, que se explica en la sección 5.3.")
tabla("Conflictos y cómo se resolvieron", ["Tema", "Qué dijo cada uno", "Cómo lo resolvimos"], [
 ["Plazo para contactar al cliente", "El jefe de ventas dijo que 15 minutos es realista. A. C. dijo que en compras sería presión, porque allá tienen unas 48 horas", "Se quedan los 15 minutos, porque el sistema atiende a clientes de afuera que pueden irse con otra constructora. La meta no aplica a compras internas"],
 ["Quién asigna la solicitud", "El jefe de ventas quiere que asigne el jefe según la carga. A. C. propuso asignar en automático según el área", "Asigna la gerencia a mano, porque en un equipo pequeño la carga cambia cada día. La asignación automática queda para después"],
 ["Teléfono en el aviso", "El jefe de ventas lo quería para llamar más rápido. La LOPDP pide mostrar solo lo necesario", "El teléfono queda en la ficha del cliente, a un clic del aviso"],
], [3.3, 6.2, 6.5])
h2("4.3 Modelos de análisis")
p("El diagrama de casos de uso de la Figura 2 muestra quién hace qué con el sistema. Los actores de la izquierda y la derecha son las personas y los sistemas externos, y cada óvalo es algo que el sistema hace por ellos. Los códigos ESC son los escenarios de la elicitación de octubre. La Figura 3 agrega el caso CU-13, que salió de la validación del 22 de noviembre.")
figura(D / "2026-10-31_Casos_Uso_v0.1.png", "Diagrama de casos de uso del sistema (CU-01 a CU-12)", 16)
figura(D / "2026-12-01_CU-13_v0.1.png", "Caso de uso CU-13, asignar y reasignar una solicitud", 15)

# ---------------- 5 Especificación ----------------
salto()
h1("5. Especificación de requerimientos")
h2("5.1 Cómo leer las tablas")
p("Cada requerimiento tiene los atributos que pide la norma ISO/IEC/IEEE 29148 y los que vimos en clase: un identificador único, un título, la descripción, el tipo, la prioridad MoSCoW, la fuente de donde salió, el estado, el criterio de aceptación, el actor que lo usa y de qué otros requerimientos depende. Todos se escriben como \"el sistema deberá\" y ninguno nombra un producto comercial, porque el requerimiento dice qué se necesita y no con qué se programa.")
p("El estado dice si el requerimiento ya lo revisó una persona que hace este trabajo (validado), si todavía no (propuesto) o si quedó para después (postergado).")
p("Son 32 requerimientos, y conviene explicar de dónde sale ese número. En el Deber 1 teníamos 10, que eran los del flujo principal. Al juntarlos con la elicitación de octubre y con lo que pidió el jefe de ventas en la validación del 22 de noviembre llegamos a 25 en la versión 0.1. La revisión formal encontró que 3 de ellos pedían dos o más cosas a la vez, así que los separamos y salieron 5 nuevos, y se sumaron 2 más: el que pidió A. C. en la validación del 30 de noviembre y el que corrige qué pasa cuando falla un aviso. Para no mezclar formatos de identificador, los 25 originales conservan su número y los nuevos van del RQ-26 al RQ-32.")
p("Los requerimientos están agrupados en 7 módulos y en el orden en que unos habilitan a otros. Por ejemplo, sin el registro de la solicitud (RQ-01) no hay nada que avisar (RQ-02), y sin las cuentas individuales (RQ-20) no se puede saber quién tomó una solicitud (RQ-04).")
h2("5.2 Requerimientos por módulo")
for mid, mnom, mtxt in MODULOS:
    filas = []
    for r in [x for x in R if x[1] == mid]:
        (rid, _, tit, desc, tipo, pri, crit, actor, dep, orig, nec, hu, pant, est, val, cam) = r
        meta = f"Tipo: {tipo.lower()}. Calidad (ISO/IEC 25010): {iso(rid).lower()}. Actor: {actor.lower() if actor != 'Sistema' else 'el propio sistema'}. Depende de: {dep}. Fuente: {orig}."
        filas.append([rid, [(tit, "negrita"), desc, (meta, "chico")], [mos(pri), (est, "chico")], crit])
    tabla(f"Módulo {mid}. {mnom}", ["ID", "Requerimiento", "MoSCoW y estado", "Criterio de aceptación"], filas, [1.7, 8.0, 2.2, 4.6], 10, nota=mtxt)

h2("5.3 Priorización MoSCoW")
cuenta = {k: sum(1 for x in R if mos(x[5]) == k) for k in ("Must", "Should", "Could", "Won't")}
tabla("Requerimientos por prioridad MoSCoW", ["Prioridad", "Cantidad", "Qué incluye"], [
 ["Must", str(cuenta["Must"]), "Registrar la solicitud y confirmar al cliente, el consentimiento, el aviso al equipo, las cuentas individuales, la toma con un solo responsable y la hora del primer contacto"],
 ["Should", str(cuenta["Should"]), "Asignación por la gerencia, recordatorio de los 15 minutos, estados, ficha e historial, registro sellado, borrado de datos y la prueba de 2 semanas"],
 ["Could", str(cuenta["Could"]), "Reporte de los lunes y todo lo del borrador de cotización con IA"],
 ["Won't", str(cuenta["Won't"]), "Uso sin señal y la medición de facilidad de uso"],
], [3.0, 2.0, 11.0])
p("No todo puede ser prioritario, así que dejamos en Must solo lo que hace falta para que una solicitud llegue, alguien se entere y quede claro quién la atiende. La regla que usamos es que los Must no pasen del 60 % del esfuerzo (Agile Business Consortium, s. f.) y que un Must no dependa de algo con menor prioridad. Con los 10 requerimientos del Deber 1, que son los que tienen horas estimadas, los Must suman 40 de 130 horas, es decir el 30,8 %. Hubo un desacuerdo dentro del equipo, porque Victor proponía 4 Must y Diego 6, y lo resolvimos con la regla de dependencias: la toma de la solicitud necesita saber quién la tomó, así que las cuentas individuales también tenían que ser Must. El borrador con IA quedó en Could para esta entrega porque es lo más caro de construir y depende de un servicio externo, pero sigue siendo parte de la tesis.")
tabla("Por qué cada Must no puede faltar", ["ID", "Requerimiento", "Por qué es Must"], [
 ["RQ-01", "Registro de la solicitud", "Sin el registro no hay hora de llegada y no se puede medir el tiempo de respuesta"],
 ["RQ-26", "Mensaje de confirmación", "Es la promesa al cliente de los 15 minutos. Antes era parte de RQ-01"],
 ["RQ-02", "Aviso al equipo", "Es lo que permite llamar al cliente a tiempo, que es el problema central"],
 ["RQ-04", "Tomar la solicitud", "Hoy dos asesores pueden llamar al mismo cliente, y sin un responsable no hay seguimiento"],
 ["RQ-24", "Hora del primer contacto", "Es el dato con el que se mide la meta de 15 minutos"],
 ["RQ-18", "Consentimiento del cliente", "Lo exige la LOPDP: sin permiso no se pueden guardar los datos del cliente"],
 ["RQ-20", "Cuentas individuales", "RQ-04 tiene que saber quién tomó la solicitud, y un Must no puede depender de algo de menor prioridad"],
], [1.7, 4.3, 10.0])

h2("5.4 Historias de usuario")
p("Las historias siguen la plantilla de Cohn (2004): quién la usa, qué quiere y para qué. Cada una tiene criterios de aceptación en formato Dado, Cuando, Entonces, que incluyen también el caso en que algo sale mal. La estimación está en puntos de historia, comparando unas con otras.")
filas = []
for (hid, tit, hist, crits, rqs, pri, pts) in HU:
    filas.append([hid, [(tit, "negrita"), hist], [f"{i}. {c}" for i, c in enumerate(crits, 1)], [rqs, (f"Prioridad {pri.lower()}, {pts} puntos", "chico")]])
tabla("Historias de usuario con sus criterios de aceptación", ["ID", "Historia", "Criterios de aceptación", "Requerimientos"], filas, [1.5, 5.0, 7.0, 3.0], 9.5)
h2("5.5 Revisión INVEST")
p("Revisamos cada historia con los 6 criterios de Wake (2003). La HU-06 pedía 3 cosas a la vez y no cabía en un sprint, así que la tratamos como épica y la dividimos en 3 historias. Las que salen parcialmente independientes dependen de un dato que produce otra historia, y no las forzamos a separarse porque el flujo va del registro al aviso y del aviso a la toma, y el orden de los sprints respeta esa cadena.")
S_, P_, N_ = "Sí", "Parcial", "No"
tabla("Revisión INVEST de las historias", ["Historia", "I", "N", "V", "E", "S", "T", "Observación"], [
 ["HU-01", P_, S_, S_, S_, S_, S_, "Necesita el consentimiento de la HU-07"],
 ["HU-02", P_, S_, S_, S_, S_, S_, "Necesita una solicitud registrada"],
 ["HU-03", P_, S_, S_, S_, S_, S_, "Se toma desde el aviso de la HU-02"],
 ["HU-04", P_, S_, S_, S_, S_, S_, "Usa la hora del primer contacto de la HU-03"],
 ["HU-05", S_, S_, S_, S_, S_, S_, "Ninguna"],
 ["HU-06 (épica)", S_, S_, S_, P_, N_, S_, "Pedía 3 cosas y no cabía en un sprint: se dividió en 3 historias de 5, 2 y 3 puntos"],
 ["HU-07", S_, S_, S_, S_, S_, S_, "Ninguna"],
 ["HU-08", S_, S_, S_, S_, S_, S_, "La lista de cuentas la aprueba la gerencia"],
 ["HU-09", P_, S_, S_, S_, S_, S_, "Necesita las cuentas de la HU-08"],
], [2.6, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 6.2], 9.5)

# ---------------- 6 Validación ----------------
salto()
h1("6. Validación y verificación")
p("Son dos revisiones distintas y por eso las hicimos con personas distintas. Validar es preguntarle a quien va a usar el sistema si lo que pedimos le sirve, y verificar es revisar si lo que escribimos está bien escrito, sin ambigüedades y con una prueba clara. Para validar buscamos a personas que hacen este trabajo todos los días, y para verificar a un compañero de otra tesis, que mira el documento sin conocer el caso.")
h2("6.1 Revisión formal de un compañero")
p("La revisión la hizo J. S. M. A., estudiante de la UPS cuya tesis trata sobre la gestión de talento humano en pequeñas empresas. Le tomó unos 30 minutos. Usó una lista de 20 preguntas: las 10 características de un buen requerimiento de la norma ISO/IEC/IEEE 29148, las 7 que pidió el docente en clase (un solo formato de identificador, métricas que no se contradicen, los mismos términos, casos de excepción, factibilidad, valor real y sin productos comerciales) y 3 sobre el documento completo. Encontró 12 defectos, los revisamos uno por uno contra el documento y todos se corrigieron en esta versión. El 1 de diciembre el revisor confirmó que los 12 quedaron corregidos y aceptó que aparezcan sus iniciales y el tema de su tesis.")
tabla("Defectos de la revisión formal y su corrección", ["N.º", "Dónde", "Qué encontró", "Cómo lo corregimos", "Gravedad"],
      [[str(n), d, q, c, g] for (n, d, q, c, g) in DEF], [0.9, 1.9, 5.5, 5.5, 2.2], 9.5,
      nota="La gravedad la puso el revisor: alta si cambia lo que se construye, media si confunde y baja si es de forma. El defecto más importante fue el 9, porque un aviso que falla en silencio es justo el problema que el sistema quiere resolver.")
p("Un segundo compañero, M. C., también devolvió la lista el 30 de noviembre. La está completando, y su revisión se suma en la siguiente versión.")
h2("6.2 Validación del prototipo con usuarios")
p("El prototipo navegable está en https://teamslash-torvesa.vercel.app, con datos ficticios. Lo validamos con 2 personas que hacen este trabajo en otras empresas.")
tabla("Sesiones de validación", ["Dato", "Primera sesión", "Segunda sesión"], [
 ["Fecha", "22 de noviembre de 2026", "30 de noviembre de 2026"],
 ["Participante", "C. A. R. S., jefe de equipo de ventas de otra empresa del sector", "A. C., especialista de compras de otra empresa"],
 ["Cómo se hizo", "Entrevista por videollamada (35 minutos) con un cuestionario de 16 frases sobre las historias", "Entrevista de 5 preguntas en persona, recorrido guiado del prototipo y, al final, ella lo usó por unos minutos"],
 ["Observaciones y cambios", "La definición de cliente atendido, la asignación por la gerencia, el aviso a los 15 y 30 minutos y los datos del aviso y de la ficha", "El formulario pide los datos mínimos del pedido (RQ-31). Confirmó el historial, el borrador como referencia y que los precios de proveedores no salen de la empresa"],
 ["Respaldo", "Cuestionario e informe firmados con firma electrónica (Anexo A)", "Informe firmado (Anexo C) y fotos"],
], [3.0, 6.5, 6.5])
p("Ninguna de las dos personas trabaja en Torvesa. Las usamos como usuarios representativos porque todavía no tenemos la autorización para recoger datos de personas dentro de la empresa, así que sus respuestas validan que el flujo se entiende y sirve, pero no reemplazan los datos de Torvesa.")
figura(D / "evidencias_IR/foto1_anexoH.jpg", "Recorrido guiado del prototipo con A. C. el 30 de noviembre de 2026", 10.5)
figura(D / "evidencias_IR/foto4_anexoH.jpg", "Al final de la sesión, A. C. usa el prototipo", 10.5, "Las caras están difuminadas. Los originales los guarda el equipo y no se publican.")
h2("6.3 Estado del prototipo frente a los requerimientos")
p("El 1 de diciembre revisamos el prototipo publicado contra esta especificación, para saber qué parte ya está construida. El prototipo es anterior a los cambios de noviembre, así que era de esperar que esos cambios todavía no estén en el código. Lo que encontramos lo declaramos como defectos conocidos, y Diego ya tiene la lista ordenada por prioridad.")
tabla("Estado del prototipo frente a los requerimientos", ["Ya funciona", "Todavía falta"], [
 ["Consentimiento con aviso de privacidad (RQ-18)", "Quitar el teléfono y el correo del aviso al equipo (RQ-02)"],
 ["Registro de la solicitud en menos de 1 segundo en la prueba (RQ-01)", "Pedir el tipo de obra y la descripción (RQ-31) y reintentar el aviso si falla (RQ-32)"],
 ["Un solo responsable al tomar la solicitud (RQ-04)", "Cuentas individuales y asignación por la gerencia (RQ-20, RQ-25 y RQ-28 a RQ-30)"],
 ["Motivo de pérdida obligatorio (RQ-07)", "Aviso a la gerencia a los 30 minutos y no a los 15 (RQ-06)"],
 ["Registro de eventos sellado y su revisión (RQ-15 a RQ-17)", "Los nombres de los estados (RQ-05) y el enlace a la ficha del cliente"],
], [8.0, 8.0])

# ---------------- 7 Gestión ----------------
salto()
h1("7. Gestión de requerimientos")
h2("7.1 Matriz de trazabilidad")
p("Cada requerimiento se puede seguir hacia atrás, hasta la necesidad y la persona que lo pidió, y hacia adelante, hasta la historia, la parte del prototipo donde se ve y su criterio de aceptación. Por ejemplo, la necesidad de tener un solo registro de solicitudes da origen al RQ-31, que se cuenta en la HU-01, se ve en el formulario y se prueba con 10 envíos sin descripción, y fue A. C. quien lo pidió. La Tabla 24 resume la matriz, y la hoja de cálculo la tiene completa, con la necesidad, el criterio de aceptación, lo que dijeron en la validación y el cambio que hizo la revisión.")
tabla("Matriz de trazabilidad (resumen)", ["ID", "Fuente", "Historia", "Elemento del prototipo"],
      [[r[0], r[9], r[11], r[12]] for r in R], [1.7, 8.0, 2.0, 4.3], 9)
h2("7.2 Depuración del alcance")
p("Para que el trabajo quepa antes del 4 de enero de 2027, la entrega se concentra en los Must y en los Should del flujo de atención. Lo demás se descarta o se posterga así:")
tabla("Requerimientos y pedidos descartados o postergados", ["Pedido o requerimiento", "Decisión", "Por qué"], [
 ["Módulo de avance de obra con fotos", "Descartado", "Es gestión de obra y no atención comercial"],
 ["Envío automático de cotizaciones sin revisión", "Descartado", "La IA puede equivocarse en los precios, y contradice RQ-12"],
 ["Aplicación móvil propia", "Descartado", "Cuesta demasiado y toma meses de desarrollo"],
 ["Reasignación automática al minuto 15", "Descartado", "El jefe de ventas prefiere que asigne el jefe, y quedó como RQ-25 manual"],
 ["Integración con WhatsApp oficial", "Postergado", "La única herramienta que la tiene exige un contrato de 6 meses"],
 ["RQ-14, uso sin señal", "Postergado (Won't)", "El prototipo funciona con señal, y esto cuesta unas 24 horas"],
 ["RQ-22, facilidad de uso medida", "Postergado (Won't)", "El cuestionario recoge datos de personas de Torvesa y todavía no hay autorización"],
 ["Recordatorios hasta cerrar la venta (SC-04)", "Postergado", "Es un flujo nuevo que no cabe antes del 4 de enero"],
 ["Asignación automática por área (SC-06)", "Postergado", "Choca con la asignación manual que pidió el jefe de ventas"],
 ["Vista de la carga de cada asesor", "Postergado", "La pidió el jefe de ventas, pero no tiene una meta que la mida"],
 ["Borrador con IA y reporte (RQ-08, RQ-10 a RQ-12, RQ-21 y RQ-27)", "Could: entran si sobra tiempo", "Es lo más caro de construir (unas 30 horas) y depende de un servicio externo"],
], [5.5, 3.3, 7.2], 9.5)
h2("7.3 Solicitudes de cambio")
p("Cada pedido de cambio de un usuario pasó por los mismos pasos que vimos en clase: se anotó la solicitud, se analizó su impacto (a qué afecta, cuánto esfuerzo y qué riesgo tiene, y si cambia el plazo), el equipo decidió si se acepta, se rechaza o se deja para después, se actualizó el documento y se le comunicó a Diego para el prototipo.")
IMP = {"SC-01": ("3 puntos", "Medio: cambia los permisos y la regla de la toma", "Entra primero en el sprint 3"),
       "SC-02": ("Sin cambio, la historia sigue en 2 puntos", "Bajo", "Ninguno"),
       "SC-03": ("Ninguno", "Alto si se aceptaba: datos personales en un servicio externo", "Ninguno"),
       "SC-04": ("Sin estimar, porque no entra", "Alto para el plazo: es un flujo nuevo", "No cabe antes del 4 de enero"),
       "SC-05": ("1 punto", "Bajo: un formulario más largo puede espantar al cliente, por eso son solo 2 datos", "Ninguno"),
       "SC-06": ("5 puntos", "Medio: contradice la SC-01", "No cabe antes del 4 de enero")}
tabla("Solicitudes de cambio con su análisis de impacto", ["N.º", "Pedido", "Análisis de impacto", "Decisión"],
      [[s[0], [s[3], (f"{s[2]}, {s[1]}", "chico")], [f"Afecta a: {s[5]}.", f"Esfuerzo: {IMP[s[0]][0]}.", f"Riesgo: {IMP[s[0]][1]}.", f"Plazo: {IMP[s[0]][2]}."], s[4]] for s in SC],
      [1.4, 4.6, 6.4, 3.6], 9.5)
h2("7.4 Control de versiones")
tabla("Control de versiones", ["Versión", "Fecha", "Quién", "Qué cambió"], [
 ["0.1", "30-nov-2026", "Victor Segura y Diego Bermeo", "Primera versión completa, con las dos validaciones. Se envió a la revisión formal"],
 ["0.2", "1-dic-2026", "Victor Segura y Diego Bermeo", "Corrige los 12 defectos de la revisión, agrega el pedido de A. C. y el aviso que falla, y usa un solo formato de identificador"],
 ["1.0", "Al probar el prototipo", "El equipo, con la aprobación de la gerencia de Torvesa", "Línea base: la primera versión probada. Desde ahí, todo cambio pasa por el registro de cambios"],
], [1.8, 2.8, 4.2, 7.2])

h1("8. Siguiente fase")
p("Hoy el prototipo corre en dos servicios en la nube que se encargan solos del servidor. Cuando el sistema esté estable, lo vamos a pasar a un servidor privado virtual propio (VPS), por ejemplo uno de Hostinger, para tener un costo fijo y todo en un solo lugar. Esto no cambia ningún requerimiento, porque el sistema hace lo mismo y solo cambia dónde corre, pero sí suma trabajo para nosotros, como las actualizaciones y las copias de seguridad, y antes de usar datos reales hay que revisar lo que pide la LOPDP sobre guardarlos fuera del país.")

# ---------------- Referencias y anexos ----------------
h1("Referencias")
for ref in [
 "Agile Business Consortium. (s. f.). MoSCoW prioritisation. https://www.agilebusiness.org/?p=1907",
 "Asamblea Nacional del Ecuador. (2021). Ley Orgánica de Protección de Datos Personales. Registro Oficial, Quinto Suplemento n.º 459, 26 de mayo de 2021.",
 "Cohn, M. (2004). User stories applied: For agile software development. Addison-Wesley.",
 "ISO/IEC. (2023). ISO/IEC 25010:2023. Systems and software engineering. Systems and software Quality Requirements and Evaluation (SQuaRE). Product quality model.",
 "ISO/IEC/IEEE. (2018). ISO/IEC/IEEE 29148:2018. Systems and software engineering. Life cycle processes. Requirements engineering.",
 "Kano, N., Seraku, N., Takahashi, F. y Tsuji, S. (1984). Attractive quality and must-be quality. Journal of the Japanese Society for Quality Control, 14(2), 147-156. https://doi.org/10.20684/quality.14.2_147",
 "Proaño, J. (2026). Especificación de requerimientos [Diapositivas de clase]. Ingeniería de Requerimientos, Usabilidad y UX, Universidad Politécnica Salesiana.",
 "Wake, B. (2003, 17 de agosto). INVEST in good stories, and SMART tasks. XP123. https://xp123.com/invest-in-good-stories-and-smart-tasks/",
]:
    par = doc.add_paragraph(ref); par.paragraph_format.left_indent = Cm(1.27); par.paragraph_format.first_line_indent = Cm(-1.27)

salto()
h1("Anexos: evidencias de elicitación")
h2("Anexo A. Entrevista y validación con C. A. R. S. (22 de noviembre de 2026)")
p("Captura de la reunión por videollamada. El nombre del participante se reemplazó por sus iniciales. El cuestionario y el acta firmados con firma electrónica los guarda el equipo.")
im = doc.add_paragraph(); im.alignment = WD_ALIGN_PARAGRAPH.CENTER; im.add_run().add_picture(str(D / "evidencias_IR/E7_teams_22nov.png"), width=Cm(15))
h2("Anexo B. Resultado del cuestionario de funciones (22 de noviembre de 2026)")
p("Categoría Kano de cada función del Deber 1, según las 7 respuestas. Mientras más larga es la parte verde, más gusta la función, y la gris quiere decir que les da igual.")
im = doc.add_paragraph(); im.alignment = WD_ALIGN_PARAGRAPH.CENTER; im.add_run().add_picture(str(D / "evidencias_IR/kano_figura.png"), width=Cm(15))
salto()
h2("Anexo C. Informe firmado de la sesión con A. C. (30 de noviembre de 2026)")
p("La firma y el nombre están tapados. El original lo guarda el equipo.")
for i in (1, 2):
    im = doc.add_paragraph(); im.alignment = WD_ALIGN_PARAGRAPH.CENTER
    im.add_run().add_picture(str(D / f"evidencias_IR/informe_AC_p{i}.png"), width=Cm(14.5))

sec = doc.sections[0]; fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
r = fp.add_run(); f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin"); it = OxmlElement("w:instrText"); it.text = "PAGE"
f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end"); r._r.append(f1); r._r.append(it); r._r.append(f2)
doc.core_properties.title = "SRS TEAMSLASH v0.2"; doc.core_properties.author = "Victor Segura Heredia y Diego Bermeo"
doc.save(OUT); print("docx", OUT)
print("pdf", a_pdf(OUT))
