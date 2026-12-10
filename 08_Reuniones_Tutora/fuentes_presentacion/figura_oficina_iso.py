# Maqueta de la oficina vista en diagonal (10-dic-2026), para el documento de Diego v0.2.
from figuras_oficina import *
def oficina_iso(W=900,H=470):
    U,V,OX,OY=30,14.5,262,90
    P=lambda a,b,z=0:(OX+(a-b)*U,OY+(a+b)*V-z)
    pt=lambda l:" ".join(f"{x:.1f},{y:.1f}" for x,y in l)
    o=[f'<svg viewBox="0 0 {W} {H}" width="100%" font-family="Source Sans 3"><rect width="{W}" height="{H}" rx="8" fill="{PAPER}" stroke="{LINE}"/>']
    pol=lambda l,f,e="":o.append(f'<polygon points="{pt(l)}" fill="{f}" {e}/>')
    def caja(a,b,da,db,h,c1,c2,c3,z=0):
        pol([P(a,b+db,z),P(a+da,b+db,z),P(a+da,b+db,z+h),P(a,b+db,z+h)],c2); pol([P(a+da,b,z),P(a+da,b+db,z),P(a+da,b+db,z+h),P(a+da,b,z+h)],c3); pol([P(a,b,z+h),P(a+da,b,z+h),P(a+da,b+db,z+h),P(a,b+db,z+h)],c1)
    pol([P(0,0),P(12,0),P(12,0,46),P(0,0,46)],"#E3D8C2"); pol([P(0,0),P(0,8),P(0,8,46),P(0,0,46)],"#D6C9AE")
    Z=[(0,0,"GERENCIA","#EBD9B4"),(4,0,"VENTAS","#EBCBB2"),(8,0,"CLIENTES","#C9D9E6"),(0,4,"REPORTES","#F0DDBB"),(4,4,"BÓVEDA","#CFE0D2"),(8,4,"COMPRAS","#DEDCD8")]
    for a,b,t,c in Z:
        pol([P(a,b),P(a+4,b),P(a+4,b+4),P(a,b+4)],c,f'stroke="{WH}" stroke-width="3"')
        x,y=P(a+.35,b+3.75); o.append(f'<text transform="matrix(.894,.447,-.894,.447,{x:.1f},{y:.1f})" font-family="Archivo" font-weight="800" font-size="18" fill="{INK}" opacity=".5">{t}</text>')
    def puesto(a,b,ropa,pelo,piel,gris=False):
        if gris: ropa,pelo,piel="#A9A6A0","#8B8882","#C9C5BE"
        x,y=P(a+.55,b+.2)
        o.append(f'<ellipse cx="{x}" cy="{y+9}" rx="15" ry="7" fill="#000" opacity=".13"/><rect x="{x-10}" y="{y-17}" width="20" height="25" rx="8" fill="{ropa}"/><circle cx="{x}" cy="{y-24}" r="9" fill="{piel}"/><path d="M{x-9.5} {y-24}a9.5 9.5 0 0 1 19 0q-9.5 -6 -19 0z" fill="{pelo}"/>')
        d=("#C9C5BE","#A9A6A0","#B8B4AD") if gris else ("#A87446","#7C512D","#8F6038")
        caja(a,b+.65,1.7,.8,15,*d); caja(a+.95,b+.85,.14,.5,17,"#33404F",INK,"#8FB8A5" if not gris else "#8B8882",15)
        return x,y-40
    def tag(x,y,t,est):
        w=len(t)*6.6+26; c={"v":SAGE,"r":BRI,"g":"#8B8882"}[est]; w2=72 if est=="r" else 0
        o.append(f'<rect x="{x-w/2}" y="{y-14}" width="{w}" height="20" rx="4" fill="{INK}"/><circle cx="{x-w/2+11}" cy="{y-4}" r="4" fill="{"#7FC79A" if est=="v" else "#F08A73" if est=="r" else "#B8B4AD"}"/><text x="{x-w/2+20}" y="{y}" font-size="12.5" font-weight="700" fill="#fff">{t}</text>')
        if w2: o.append(f'<rect x="{x+w/2+3}" y="{y-14}" width="{w2}" height="20" rx="4" fill="{BRI}"/><text x="{x+w/2+3+w2/2}" y="{y}" text-anchor="middle" font-size="12" font-weight="700" fill="#fff">te necesita</text>')
    L=[]
    x,y=puesto(1.3,1.2,"#2E3B4B","#4a3020","#E0B08A"); L.append((x,y,"Gerencia","v"))
    x,y=puesto(4.4,1.5,SAGE,"#3b2a20","#E0B08A"); L.append((x,y,"Sofía","v"))
    x,y=puesto(6.2,.7,COP,"#1f1a17","#C98F66"); L.append((x,y,"Juan","r"))
    x,y=puesto(9.3,1.2,SKY,"#7a4a24","#F0C8A4"); L.append((x,y,"Elena","v"))
    x,y=puesto(1.3,5.2,GOLD,"#2b2b2b","#B97F58"); L.append((x,y,"Marco","v"))
    for k in range(3): caja(4.7+k*.95,4.6,.75,.5,34,"#8FB59B",SAGE,"#3E6349")
    x,y=puesto(8.4,5.6,"","","",True); L.append((x,y,"Fabián","g"))
    x,y=puesto(10.1,4.6,"","","",True); L.append((x,y,"Carla","g"))
    for l in L: tag(*l)
    # tarjeta del agente
    X=640; o.append(f'<rect x="{X}" y="16" width="244" height="372" rx="8" fill="{WH}" stroke="{COP}" stroke-width="2"/><rect x="{X}" y="16" width="244" height="42" rx="8" fill="{COP}"/><rect x="{X}" y="44" width="244" height="14" fill="{COP}"/><text x="{X+14}" y="43" font-family="Archivo" font-weight="700" font-size="16" fill="#fff">Juan · Cotizaciones</text>')
    t=lambda x,y,s,sz=13,w=400,c=INK,an="start":o.append(f'<text x="{x}" y="{y}" font-size="{sz}" font-weight="{w}" fill="{c}" text-anchor="{an}">{s}</text>')
    t(X+14,80,"Armo los borradores de cotización."); t(X+14,97,"No pongo precios ni los envío.")
    for i,(k,v,c) in enumerate([("Estado","te necesita",BRI),("Ahora","SOL-0012 por aprobar",INK),("Usó","plantilla y COT-0003",INK),("Hoy","3 borradores hechos",INK)]):
        t(X+14,124+i*21,k,12.5,400,MUTE); t(X+62,124+i*21,v,12.5,700 if i<2 else 400,c)
    o.append(f'<rect x="{X+14}" y="202" width="104" height="30" rx="5" fill="{SAGE}"/><rect x="{X+126}" y="202" width="104" height="30" rx="5" fill="{WH}" stroke="{INK2}"/>'); t(X+66,222,"Aprobar",13.5,700,"#fff","middle"); t(X+178,222,"Devolver",13.5,700,INK,"middle")
    o.append(f'<rect x="{X+60}" y="246" width="170" height="26" rx="6" fill="{SAND}"/>'); t(X+70,264,"¿Se pagó la factura 45?",12.5)
    o.append(f'<rect x="{X+14}" y="279" width="196" height="44" rx="6" fill="#F6E7DA"/>'); t(X+24,297,"Eso lo ve Fabián, de Facturas.",12.5); t(X+24,314,"¿Te llevo con él?",12.5)
    o.append(f'<rect x="{X+14}" y="340" width="216" height="32" rx="6" fill="{PAPER}" stroke="{LINE}"/>'); t(X+24,361,"Escríbele a Juan…",13,400,MUTE)
    # barra inferior
    o.append(f'<rect x="16" y="404" width="868" height="50" rx="8" fill="{INK}"/>')
    for i,(n,c,g) in enumerate([("Sofía",SAGE,0),("Juan",COP,0),("Elena",SKY,0),("Marco",GOLD,0),("Fabián","#8B8882",1),("Carla","#8B8882",1)]):
        cx=52+i*94; o.append(f'<circle cx="{cx}" cy="429" r="13" fill="{c}" {"opacity=\".5\"" if g else ""}/>'); t(cx+19,434,n,13,700,"#8B8882" if g else "#fff")
    for i,(a,b,c) in enumerate([("Tareas","5",INK2),("Bitácora","",INK2),("Te toca","1",BRI)]):
        bx=640+i*81; o.append(f'<rect x="{bx}" y="412" width="76" height="34" rx="5" fill="{c}"/>'); t(bx+38,434,f"{a} {b}".strip(),13,700,"#fff","middle")
    t(24,32,"Buenos días. Hay 3 solicitudes nuevas y 1 cosa espera tu visto bueno.",13.5,700)
    return "".join(o)+"</svg>"
