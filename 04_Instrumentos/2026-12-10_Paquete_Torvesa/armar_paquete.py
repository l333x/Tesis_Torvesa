# Genera los PDF del paquete para Torvesa (HTML impreso con Chrome) y los une en uno solo.
import subprocess,pymupdf,re
from pathlib import Path
A=Path(__file__).resolve().parent
CSS='''@page{size:A4;margin:17mm 19mm}*{box-sizing:border-box}body{font:11pt/1.42 "Times New Roman",serif;color:#000;margin:0}
h1{font-size:15pt;margin:0 0 2mm;text-align:center}h2{font-size:11.5pt;margin:4.5mm 0 1.5mm;border-bottom:1px solid #000;padding-bottom:.8mm;break-after:avoid}
p{margin:0 0 2.4mm}.c{text-align:center}.j p,.j li{text-align:justify}.intro{border:1px solid #000;padding:2.5mm 3mm;margin:2mm 0 3mm;font-size:10.5pt}
.q{margin:0 0 3mm;break-inside:avoid}.q b{display:block;margin-bottom:.8mm}.o{display:inline-block;margin-right:6mm;white-space:nowrap}
table{border-collapse:collapse;width:100%;font-size:10.5pt;margin:1.5mm 0 3mm}th,td{border:1px solid #000;padding:1.5mm 2mm;text-align:left;vertical-align:middle}th{background:#eee}tr{break-inside:avoid}
td.n,th.n{text-align:center;width:11mm}.ln{border-bottom:1px solid #000;height:7.5mm}.f{display:flex;gap:14mm;margin-top:20mm}.f div{flex:1;border-top:1px solid #000;padding-top:1.5mm;font-size:10.5pt;line-height:1.5}.s{font-size:9.5pt;margin-top:3mm}'''
def op(*x): return ''.join(f'<span class="o">☐ {i}</span>' for i in x)
n=0
def q(t,*x,lin=0):
    global n; n+=1
    return f'<div class="q"><b>{n}. {t}</b>{op(*x)}{"<div class=ln></div>"*lin}</div>'
def ini(min_,quien):
    global n; n=0
    return f'<div class="intro"><b>Para:</b> {quien}. <b>Dura:</b> {min_} minutos.<br>Somos Diego Bermeo y Victor Segura, estudiantes de la Universidad Politécnica Salesiana. Esta hoja es solo para nuestra tesis. No escriba su nombre. Puede dejar de responder cuando quiera y los resultados se presentan en grupo, sin decir quién respondió qué.<br><br>☐ Acepto participar.&nbsp;&nbsp;&nbsp; Código: _________ &nbsp;&nbsp; Fecha: ____ / 12 / 2026 &nbsp;&nbsp; <span style="white-space:nowrap">(el código lo pone quien reparte la hoja)</span></div>'
def esc(items):
    return '<table><tr><th>Marque con una X</th>'+''.join(f'<th class=n>{i}</th>' for i in range(1,6))+'</tr>'+''.join(f'<tr><td>{t}</td>'+'<td class=n></td>'*5+'</tr>' for t in items)+'</table>'
D={}
D['1_Carta_Torvesa_para_firmar']='''<div class=j style="font-size:11pt"><p>Quito, ____ de diciembre de 2026</p><br><p>Ingeniero<br><b>Mentor Eduardo Torres Cunalata</b><br>Representante Legal<br><b>Constructora Torvesa</b><br>Presente</p>
<p><b>Asunto:</b> autorización para usar información con fines académicos</p>
<p>De nuestra consideración:</p>
<p>Somos Diego Jhoel Bermeo Torres y Victor Alexander Segura Heredia, estudiantes de Negocios Digitales de la Universidad Politécnica Salesiana. Realizamos la tesis "Diseño de un sistema de automatización para la gestión comercial en la Constructora Torvesa", con la tutoría de la Ing. Tania Chicaiza.</p>
<p>Le agradecemos la autorización que nos dio en septiembre. Para cerrar el trabajo, le pedimos su permiso para lo siguiente, durante diciembre de 2026:</p>
<ol><li>Aplicar encuestas anónimas y cortas al personal y a la gerencia de la empresa.</li><li>Recibir cifras generales de la empresa y las fechas y horas de las solicitudes de los últimos tres meses, sin nombres, teléfonos ni datos de clientes.</li><li>Probar el sistema con el equipo comercial durante dos semanas, en operación experimental controlada.</li></ol>
<p>La información se usará solo para la tesis. El nombre de la empresa aparecerá en el documento, pero no se publicarán nombres del personal que responda, datos de clientes ni precios de cotizaciones. La participación es voluntaria y la empresa puede detenerla cuando quiera.</p>
<p>Si está de acuerdo, le pedimos firmar esta carta en señal de autorización.</p><p>Atentamente,</p>
<div class=f style="margin-top:14mm"><div><b>Diego Jhoel Bermeo Torres</b><br>Estudiante, UPS</div><div><b>Victor Alexander Segura Heredia</b><br>Estudiante, UPS</div></div>
<h2 style="margin-top:5mm">Autorización de la empresa</h2><p>En nombre de la Constructora Torvesa, autorizo lo que se pide en esta carta.</p>
<div class=f style="margin-top:17mm"><div><b>Ing. Mentor Eduardo Torres Cunalata</b><br>Representante Legal, Constructora Torvesa<br>C.I.: ______________________</div><div>Fecha: ____ / ____ / 2026<br>Sello de la empresa:</div></div></div>'''
h='<h1>Encuesta 1. Cómo atendemos hoy a los clientes</h1>'+ini(6,'todo el personal de Torvesa')
h+=q('¿En qué área trabaja?','Comercial o ventas','Gerencia','Obra o técnica','Administrativa','Otra')
h+=q('¿Cuánto de su jornada pasa en obra?','Nada','Menos de la mitad','Más o menos la mitad','Más de la mitad')
h+=q('¿Atiende clientes o prepara cotizaciones?','Sí, es mi tarea principal','Sí, a veces','No <i>(pase a la pregunta 9)</i>')
h+=q('¿Cada cuánto revisa los mensajes de los clientes?','Al momento','Cada hora','Cada 3 o 4 horas','Al llegar a casa','Otro')
h+=q('¿Por dónde le escriben más los clientes? (marque una)','Mi WhatsApp personal','WhatsApp de la empresa','Llamada','Correo','Otro')
h+=q('¿Dónde guarda lo que habla con cada cliente? (puede marcar varias)','Chat','Cuaderno','Excel','Correo','De memoria','Otro')
h+=q('¿Cuánto trabajo le toma preparar una cotización normal?','Menos de 1 hora','1 a 2 horas','3 a 4 horas','Más de 4 horas','No preparo')
h+=q('¿En qué momento se pierden más clientes? (marque una)','Antes de contestarles','Antes de cotizar','Después de cotizar','Por el precio','No sé')
h+=q('¿Qué tan importante es revisar cada semana por qué se pierden clientes?','Nada','Poco','Importante','Muy importante')
n+=1; h+=f'<div class=q style="break-before:page"><b>{n}. ¿Qué tan de acuerdo está?</b> 1 = nada de acuerdo, 5 = muy de acuerdo. Si no le aplica, déjelo vacío.'+esc(['Cuando llega una solicitud, está claro quién la atiende.','Encuentro rápido el historial de un cliente anterior.','Si un compañero falta, puedo seguir con sus clientes.','Sé qué clientes debo volver a contactar.','Encuentro rápido las cotizaciones anteriores.','La información de obra llega a tiempo a la oficina.'])+'</div>'
h+=q('Elija las 3 funciones que más le ayudarían','Aviso al celular de cada solicitud','Historial del cliente en un solo lugar','Recordatorio de seguimiento','Borrador de cotización con IA','Asignar un responsable','Consultar sin internet','Reporte semanal')
h+=q('¿Qué cambiaría de la forma en que se atiende a los clientes? (sin nombres)',lin=2)+'<p class="c s">Gracias por su ayuda.</p>'
D['2_Encuesta_1_Atencion_al_cliente']=h
h='<h1>Encuesta 2. Cuánto tiempo es aceptable</h1>'+ini(3,'quienes atienden clientes o cotizan, y la gerencia')
h+=q('¿Cuál es su función?','Atiendo clientes o cotizo','Gerencia','Coordinación u otra')
h+='<p>En cada situación escriba dos tiempos, en minutos, horas o días: el que <b>le gustaría</b> y el <b>máximo</b> que aceptaría antes de decir que el servicio falló.</p><table><tr><th>Situación</th><th style="width:32mm">Me gustaría</th><th style="width:32mm">Máximo que acepto</th></tr>'
for i,t in enumerate(['Un cliente escribe por primera vez y un asesor le contesta.','El asesor pide al asistente (IA) un borrador de cotización y lo recibe.','Llega una solicitud nueva y el sistema avisa al equipo.','Nadie atiende una solicitud y el sistema avisa a la gerencia.','La gerencia revisa y aprueba una cotización antes de enviarla al cliente.'],2): h+=f'<tr style="height:14mm"><td><b>{i}.</b> {t}</td><td></td><td></td></tr>'
n=6; h+='</table>'+q('¿Quién debería hablar con el cliente?','Siempre una persona','La IA solo para confirmar que llegó el mensaje','La IA en todo')
h+='<div class=q><b>¿Por qué?</b><div class=ln></div></div><p class="c s">Gracias por su ayuda.</p>'
D['3_Encuesta_2_Tiempos_aceptables']=h
h='<h1>Encuesta 3. Qué tal es usar el sistema</h1>'+ini(3,'solo quienes probaron el sistema. Se llena al terminar las pruebas')
n=1; h+='<p>Seleccione en cada enunciado la opción que mejor describa su experiencia con la herramienta. <b>1</b> = totalmente en desacuerdo, <b>3</b> = neutral, <b>5</b> = totalmente de acuerdo. Por favor responda los 10.</p>'
h+=esc([f'{i}. {t}' for i,t in enumerate(['Me gustaría usar esta herramienta frecuentemente.','Considero que esta herramienta es innecesariamente compleja.','Considero que la herramienta es fácil de usar.','Considero necesario el apoyo de personal experto para poder utilizar esta herramienta.','Considero que las funciones de la herramienta están bien integradas.','Considero que la herramienta presenta muchas contradicciones.','Imagino que la mayoría de las personas aprenderían a usar esta herramienta rápidamente.','Considero que el uso de esta herramienta es tedioso.','Me sentí muy confiado al usar la herramienta.','Necesité saber bastantes cosas antes de poder empezar a usar esta herramienta.'],1)])
h+='<div class=q><b>¿Qué fue lo mejor y qué cambiaría?</b><div class=ln></div><div class=ln></div></div><p class=s>Escala SUS, versión en español de Sevilla-Gonzalez et al. (2020).</p>'
D['5_Encuesta_3_Uso_del_sistema']=h
fil=['Personas que trabajan en la empresa','Clientes en la cartera actual','Personas que atienden clientes o cotizan','Horario de atención de la oficina','Solicitudes de clientes que llegan al mes','De cada 10 solicitudes, cuántas se cotizan','De cada 10 solicitudes, cuántas se pierden antes de contestarlas','De cada 10 solicitudes, cuántas llegan por WhatsApp o teléfono','De cada 10 solicitudes bien atendidas, cuántas terminan en obra','Horas de trabajo para preparar una cotización','Minutos para decidir quién atiende una solicitud','Minutos de seguimiento por cada cotización','Horas por semana que una persona busca datos de clientes','Sueldo mensual promedio de quien atiende o cotiza (USD, opcional)','Valor promedio de una obra (USD, puede ser un rango)','De cada USD 100 de una obra, cuánto queda de ganancia (opcional)']
D['4_Ficha_datos_de_la_empresa']='<h1>Ficha de datos de la empresa</h1><div class=intro>La llena una sola vez la gerencia o la persona que ella designe. Sirve para reemplazar los supuestos de la tesis por datos reales. <b>No escriba nombres ni datos de clientes.</b> Si no sabe un dato, ponga "no sé". Marque si es exacto (sale de un registro) o aproximado.</div><table><tr><th class=n>N.º</th><th>Dato</th><th style="width:34mm">Respuesta</th><th style="width:19mm">Exacto</th><th style="width:19mm">Aprox.</th></tr>'+''.join(f'<tr><td class=n>{i}</td><td>{t}</td><td></td><td class=c>☐</td><td class=c>☐</td></tr>' for i,t in enumerate(fil,1))+'</table><div class=f style="margin-top:17mm"><div>Firma de quien entrega los datos<br>Nombre y cargo: _________________________</div><div style="border:0">Fecha: ____ / 12 / 2026</div></div>'
D['6_Constancia_para_firmar']='<h1>Constancia de aplicación</h1><p class=c>Se llena y se firma al terminar cada encuesta o prueba</p><div class=j><p>La Constructora Torvesa deja constancia de que los estudiantes Diego Jhoel Bermeo Torres y Victor Alexander Segura Heredia, de la Universidad Politécnica Salesiana, aplicaron en la empresa lo que se detalla aquí. Las personas participaron de forma voluntaria y sin dar su nombre en las hojas.</p></div><table><tr><th>Actividad</th><th style="width:27mm">Fecha</th><th style="width:27mm">Personas que respondieron</th><th style="width:37mm">Códigos (de, a)</th></tr>'+''.join(f'<tr style="height:12mm"><td>{t}</td><td></td><td></td><td></td></tr>' for t in ['Encuesta 1. Atención al cliente','Encuesta 2. Tiempos aceptables','Ficha de datos de la empresa','Prueba del sistema','Encuesta 3. Uso del sistema'])+'</table><p><b>Observaciones:</b></p><div class=ln></div><div class=ln></div><div class=f style="margin-top:24mm"><div><b>Por la Constructora Torvesa</b><br>Nombre: ______________________<br>Cargo: _______________________<br>Fecha y sello:</div><div><b>Diego Jhoel Bermeo Torres</b><br>Estudiante, UPS</div><div><b>Victor Alexander Segura Heredia</b><br>Estudiante, UPS</div></div>'
todo=pymupdf.open()
for k in sorted(D):
    f=A/(k+'.html'); f.write_text(f'<!doctype html><html lang=es><meta charset=utf-8><title>{k[2:].replace("_"," ")}</title><style>{CSS}</style><body>{D[k]}',encoding='utf8')
    subprocess.run(['C:/Program Files/Google/Chrome/Application/chrome.exe','--headless=new','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={A/(k+".pdf")}',f.as_uri()],check=True,capture_output=True)
    f.unlink(); x=pymupdf.open(A/(k+'.pdf')); print(k,len(x)); todo.insert_pdf(x)
todo.save(A/'0_TODO_para_imprimir.pdf'); print(len(todo))
