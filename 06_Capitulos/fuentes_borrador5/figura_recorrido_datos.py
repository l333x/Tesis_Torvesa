from playwright.sync_api import sync_playwright
import sys
N,C,G='#0D1F3A','#B87333','#5A6475'
o=[]
def caja(x,y,w,h,ls,cl=N,tx='#fff',b=C):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{cl}" stroke="{b}" stroke-width="3"/>')
    y0=y+h/2-(len(ls)-1)*13+7
    for i,l in enumerate(ls): o.append(f'<text x="{x+w/2}" y="{y0+i*26}" text-anchor="middle" fill="{tx}" font-size="21" font-weight="{700 if i==0 else 400}">{l}</text>')
def fl(p,dash=''): o.append(f'<path d="{p}" fill="none" stroke="{C}" stroke-width="3" {dash} marker-end="url(#a)"/>')
def bar(x,y,n,ls,an='middle'):
    o.append(f'<circle cx="{x}" cy="{y}" r="19" fill="#fff" stroke="{C}" stroke-width="3"/><text x="{x}" y="{y+7}" text-anchor="middle" font-size="21" font-weight="700" fill="{N}">{n}</text>')
    for i,l in enumerate(ls): o.append(f'<text x="{x}" y="{y+46+i*24}" text-anchor="{an}" font-size="19" fill="{G}">{l}</text>')
o.append(f'<text x="36" y="48" font-family="Poppins" font-size="29" font-weight="700" fill="{N}">Los datos de contacto se quedan en una carpeta y el resto circula con códigos</text>')
caja(36,250,230,120,['Cliente','llena el formulario','y da su consentimiento'])
caja(350,250,230,120,['Servidor','solicitud con hora','y responsable'])
caja(790,100,300,120,['Carpeta de contactos','nombre, teléfono y correo','la IA no la lee'],'#fff',N)
caja(790,400,300,120,['Bóveda','código, qué pide,','estado y cotizaciones'])
caja(1380,400,264,120,['Servicio de IA','propone rubros y','preguntas, sin precios'])
caja(1380,100,264,120,['Equipo','asesor: sus clientes','gerencia: todo'],C,'#fff')
fl('M268 310 H342'); fl('M582 310 H660'); fl('M702 296 L784 178'); fl('M702 324 L784 442')
bar(682,310,1,[]); 
for i,l in enumerate(['Separa los contactos','y limpia el texto']): o.append(f'<text x="648" y="{400+i*24}" text-anchor="middle" font-size="19" fill="{G}">{l}</text>')
fl('M1092 440 H1216'); fl('M1256 440 H1372'); bar(1236,440,2,[])
for i,l in enumerate(['Si halla un dato','personal, no envía']): o.append(f'<text x="1236" y="{388+i*22}" text-anchor="middle" font-size="19" fill="{G}">{l}</text>')
fl('M1372 492 H1098'); o.append(f'<text x="1236" y="518" text-anchor="middle" font-size="19" fill="{G}">borrador</text>')
fl('M1092 412 L1190 312'); fl('M1222 280 L1374 180'); bar(1206,296,3,[])
for i,l in enumerate(['Permisos','por rol']): o.append(f'<text x="1172" y="{276+i*22}" text-anchor="end" font-size="19" fill="{G}">{l}</text>')
fl('M1512 222 V286'); caja(1380,290,264,56,['4. Una persona aprueba'],'#fff',N)
o.append(f'<path d="M1378 328 H1300" stroke="{C}" stroke-width="0"/>')
o.append(f'<text x="36" y="585" font-size="19" fill="{G}">Ninguna cotización sale sola: después de aprobarla, la envía una persona. En el registro quedan códigos y huellas, sin nombres.</text>')
h=f'<html><body style="margin:0;background:#fff"><svg xmlns="http://www.w3.org/2000/svg" width="1680" height="612" font-family="Lato, Segoe UI"><defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="{C}"/></marker></defs>{"".join(o)}</svg></body></html>'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe'); g=b.new_page(viewport={'width':1680,'height':612},device_scale_factor=2); g.set_content(h); g.wait_for_timeout(300); g.screenshot(path=sys.argv[1])
