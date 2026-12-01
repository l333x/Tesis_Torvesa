---
tipo: ficha de investigación (proyecto final IR, no tesis)
fecha: 2026-12-01
version: v0.1
autor: Claude (skill investigacion-web), para revisión de Victor y Diego
estado: precios verificados en páginas oficiales el 1-dic-2026; ver «No verificado»
---

# Escalabilidad de TEAMSLASH: migrar de Vercel + Railway a un VPS propio

**Sistema actual:** formulario web en Next.js/Node (Vercel) + API (Railway) + PostgreSQL + avisos a Slack + llamadas a un LLM.
**Pregunta:** ¿conviene pasar todo a un VPS propio (tipo Hostinger)? ¿Qué plan, cuánto cuesta y qué trabajo extra trae?

Todas las páginas se consultaron el **1-dic-2026**. Los precios son «s. f.» (páginas de precios sin fecha propia) y pueden cambiar. Los de Hostinger salen de una promoción de **Cyber Week** («Last chance! Cyber Week») sin fecha de fin publicada.

## 1. Planes VPS de Hostinger vigentes

Fuente: https://www.hostinger.com/vps-hosting (consultada el 1-dic-2026).

| Plan | vCPU | RAM | Disco NVMe | Transferencia | Precio promo (USD/mes) | Plazo que exige ese precio | Pago adelantado | Renovación (USD/mes) | Precio de lista tachado |
|---|---|---|---|---|---|---|---|---|---|
| KVM 1 | 1 | 4 GB | 50 GB | 4 TB | 6,49 | 24 meses | 155,76 | 11,99 | 19,49 |
| KVM 2 | 2 | 8 GB | 100 GB | 8 TB | 8,79 | 24 meses | 210,96 | 14,99 | 24,49 |
| KVM 4 | 4 | 16 GB | 200 GB | 16 TB | 12,99 | 24 meses | 311,76 | 28,99 | 42,99 |
| KVM 8 | 8 | 32 GB | 400 GB | 32 TB | 25,99 | 24 meses | 623,76 | 49,99 | 73,99 |

- **El precio mensual solo sale con descuento y pagando 24 meses por adelantado.** La página dice: «All plans are paid upfront» y «The monthly rate reflects the total plan price divided by the number of months in your plan». Hay garantía de devolución de 30 días.
- **Impuestos:** la página no los menciona.
- **Copias de seguridad:** la página anuncia «Free weekly backups» en los cuatro planes. El artículo de soporte (https://www.hostinger.com/support/1583232-how-to-back-up-or-restore-a-vps, modificado el 16-nov-2026) dice: «By default, your VPS is backed up automatically every week»; las diarias son de pago; **se guarda una sola instantánea manual a la vez** («Only one snapshot is stored at a time») y no se pueden descargar a un equipo local.
- **Centros de datos para VPS:** Francia, Alemania, Lituania, Reino Unido, India, Indonesia, Malasia, **EE. UU. (Phoenix y Boston)** y **Brasil**. Fuente: https://www.hostinger.com/support/1583267-where-are-hostinger-servers-located/ (modificado el 23-nov-2026). Lo más cercano a Ecuador: **Brasil** (ciudad no indicada en ese artículo) o **Boston/Phoenix**. La ubicación **queda fija después de instalar**; cambiarla obliga a reinstalar, y eso borra datos, respaldos e instantáneas.

## 2. Tabla comparativa (plan equivalente al recomendado)

| Proveedor y plan | vCPU | RAM | Disco | Transferencia | Precio | Plazo / condición | Renovación | Respaldos | Centro de datos más cercano | Fuente (URL) y fecha |
|---|---|---|---|---|---|---|---|---|---|---|
| **Hostinger KVM 1 (recomendado)** | 1 | 4 GB | 50 GB NVMe | 4 TB | **USD 6,49/mes** (USD 155,76 por 24 meses) | Promo Cyber Week, pago adelantado de 24 meses | USD 11,99/mes | Semanal gratis; 1 instantánea manual | Brasil o EE. UU. (Boston, Phoenix) | https://www.hostinger.com/vps-hosting y artículo de soporte de ubicaciones, 1-dic-2026 |
| Hostinger KVM 2 (si se compila en el servidor o crece) | 2 | 8 GB | 100 GB NVMe | 8 TB | USD 8,79/mes (USD 210,96 por 24 meses) | Igual | USD 14,99/mes | Igual | Igual | https://www.hostinger.com/vps-hosting, 1-dic-2026 |
| DigitalOcean Droplet Basic | 2 | 4 GiB | 80 GiB SSD | 4.000 GiB | **USD 24,00/mes** (USD 0,03571/h) | Por hora, sin plazo | Igual (no hay promo) | Pago: 20 % del Droplet (semanal) o 30 % (diario); instantáneas USD 0,06/GB-mes | EE. UU. (Nueva York, Atlanta, etc.) o Toronto; no hay en Sudamérica | https://www.digitalocean.com/pricing/droplets y /products/droplets, 1-dic-2026 |
| Hetzner Cloud CPX21 (EE. UU.) | 3 | 4 GB | 80 GB NVMe | 2 TB | **EUR 32,49/mes** sin IVA, incl. IPv4 | Por hora, sin plazo | Igual | Desde EUR 1,0980/mes «related to instance»; instantáneas EUR 0,0143/GB-mes | Ashburn (Virginia) o Hillsboro (Oregón) | https://www.hetzner.com/cloud/regular-performance, 1-dic-2026 |
| Hetzner Cloud CPX22 (Europa, referencia) | 2 | 4 GB | 80 GB NVMe | 20 TB | EUR 19,99/mes (Núremberg) o EUR 16,99 (Helsinki), sin IVA | Por hora | Igual | Igual | Alemania o Finlandia | Misma página, 1-dic-2026 |
| Contabo Cloud VPS 4 (referencia) | 4 | 8 GB | 100 GB SSD | Ilimitado («fair use») | EUR 4,40/mes sin IVA (EUR 5,50 con IVA) | Plazo de 24 meses; mensual con cargo de instalación (monto no publicado) | No indicada | 1 instantánea incluida; Auto Backup de pago | La página no dice si el precio aplica a EE. UU. | https://contabo.com/en/vps/, 1-dic-2026 |

Notas:
- **Moneda:** Hetzner y Contabo publican solo en **euros**; no se convirtió a USD para no inventar un tipo de cambio.
- **Hetzner subió y separó precios por región:** en EE. UU. el plan de 4 GB cuesta EUR 32,49, mucho más que en Europa.
- **DigitalOcean** es el único sin plazo ni promo: lo que se ve es lo que se paga cada mes.

## 3. Lo que se usa hoy (Vercel y Railway)

| Servicio | Plan | Precio | Qué incluye | Fuente (URL) y fecha |
|---|---|---|---|---|
| Vercel | Hobby | USD 0/mes | 100 GB de transferencia, 1 M invocaciones, 4 h de CPU activa, 360 GB-h de memoria; si se pasa, se pausa hasta 30 días; no se puede comprar más uso | https://vercel.com/pricing y https://vercel.com/docs/plans/hobby (act. 12-nov-2026), 1-dic-2026 |
| Vercel | Pro | USD 20/mes; asiento de desarrollador USD 20 por usuario al mes | USD 20 de crédito de uso, 1 TB de transferencia, 10 M peticiones CDN | Mismas páginas, 1-dic-2026 |
| Railway | Free | USD 0 | USD 1/mes de crédito; 1 vCPU / 0,5 GB por servicio; sin dominio propio | https://railway.com/pricing, 1-dic-2026 |
| Railway | Hobby | **USD 5/mes** | USD 5/mes de crédito incluido; volúmenes de 5 GB; 2 dominios propios | Misma página |
| Railway | Pro | USD 20/mes por espacio de trabajo | USD 20/mes de crédito | Misma página |
| Railway | Uso adicional | RAM ≈ USD 10/GB-mes; CPU ≈ USD 20/vCPU-mes; disco USD 0,15/GB-mes; salida USD 0,05/GB | Se cobra por segundo, encima de la cuota | Misma página |

**Costo actual estimado:** con Vercel Hobby + Railway Hobby, el piso es **USD 5/mes (USD 60/año)**. Puede subir si la API y PostgreSQL gastan más de los USD 5 de crédito. Para pasar de ese piso hace falta la factura real de Railway (ver «No verificado»).

## 4. Recomendación

**Plan recomendado: Hostinger KVM 1**: 1 vCPU, 4 GB de RAM, 50 GB NVMe y 4 TB de transferencia, en el centro de datos de **Brasil** o de **EE. UU.**

Por qué alcanza: 20 usuarios internos y unas cien solicitudes al mes son una carga muy baja. Node, PostgreSQL y Nginx con HTTPS caben en 4 GB, y sobra espacio. El trabajo pesado (el LLM) corre en el servicio externo, no en el VPS. Slack también queda afuera.

Cuándo subir a **KVM 2** (USD 8,79/mes promo, USD 14,99 al renovar): si la aplicación Next.js se compila dentro del servidor y la compilación se queda sin memoria, o si se agregan más módulos. Es una inferencia técnica y no está medida: hay que probarla.

### Costo anual estimado (USD, sin impuestos)

| Opción | Año 1 | Años 2 | Año 3 (renovación) | Comentario |
|---|---|---|---|---|
| Hoy: Vercel Hobby + Railway Hobby | 60 | 60 | 60 | Piso; sube con el uso de Railway |
| **Hostinger KVM 1** | **77,88** (155,76 se pagan de una vez por 2 años) | 77,88 | **143,88** (11,99 × 12) | Respaldo semanal incluido |
| Hostinger KVM 2 | 105,48 (210,96 por 2 años) | 105,48 | 179,88 | |
| DigitalOcean 2 vCPU / 4 GiB + respaldo semanal | 345,60 (24 × 12 + 20 %) | 345,60 | 345,60 | Sin plazo |
| Hetzner CPX21 EE. UU. | EUR 389,88 sin IVA ni respaldo | Igual | Igual | En euros |

Costos que se suman en cualquier VPS: el **dominio** (Hostinger no lo incluye en esta página), los **respaldos externos** (copia de la base fuera del VPS) y el **LLM**, que se sigue pagando aparte. El precio no incluye impuestos.

**Lectura honesta:** con este volumen, el VPS **no ahorra dinero** frente a Railway Hobby (USD 5/mes). Lo que gana es control, un precio fijo y que todo quede en un solo lugar. Lo que pierde es tiempo de operación (sección 5). Para el proyecto se justifica si el criterio es **escalar con costo previsible**, no si el criterio es bajar el costo actual.

## 5. Tareas de operación que agrega un VPS

En Vercel y Railway la plataforma hace esto. En un VPS lo hacen Diego o Victor:

| Tarea | Qué hay que hacer | Frecuencia |
|---|---|---|
| Actualizaciones | Parches del sistema (Ubuntu), de Node, de PostgreSQL y de Nginx; activar las actualizaciones de seguridad automáticas | Semanal o mensual |
| Respaldos | Copia diaria de la base (`pg_dump`) a un lugar fuera del VPS, más la semanal de Hostinger; **probar una restauración** de vez en cuando | Diaria; prueba mensual |
| Seguridad | Entrar por SSH solo con llave, cerrar la entrada con contraseña y la de root, cortafuegos con solo los puertos 22, 80 y 443, bloqueo de intentos repetidos (fail2ban), secretos fuera del código | Al inicio y en cada revisión |
| HTTPS | Certificado de Let's Encrypt con Certbot y renovación automática; revisar que se renueve (dura 90 días) | Revisión mensual |
| Monitoreo | Aviso si la página se cae (un monitor externo de disponibilidad), uso de disco, memoria y CPU, y registros de errores con rotación | Continuo |
| Despliegues | Hoy Vercel despliega solo al hacer push; en el VPS hay que armar el despliegue (script o GitHub Actions) y mantener el proceso vivo (pm2 o systemd) | En cada cambio |
| Escalar | Si crece, subir de plan a mano; no hay escalado automático | Cuando haga falta |
| Continuidad | Un solo servidor es un solo punto de falla: si se cae, se cae todo | Plan de recuperación escrito |

## 6. Pasos de migración (lenguaje simple)

1. **Contratar** el VPS KVM 1 y elegir el centro de datos (Brasil o EE. UU.). Esa elección no se puede cambiar después sin reinstalar.
2. **Instalar** Ubuntu LTS y crear un usuario propio. Entrar solo con llave SSH y activar el cortafuegos.
3. **Instalar** Node, PostgreSQL y Nginx en el mismo servidor.
4. **Copiar la base:** sacar una copia de PostgreSQL desde Railway y cargarla en el VPS; comparar que las tablas y los registros coincidan.
5. **Subir la API y el formulario:** dejar la API y Next.js corriendo como servicios que se reinician solos.
6. **Configurar Nginx** para que reciba las visitas y las pase a la aplicación.
7. **Activar HTTPS** con Let's Encrypt (Certbot) y comprobar que se renueva solo.
8. **Pasar las llaves** de Slack y del LLM a variables de entorno del servidor, nunca al código.
9. **Probar** con los casos de prueba del proyecto, con datos simulados y no reales.
10. **Cambiar el dominio** (DNS) para que apunte al VPS. Dejar Vercel y Railway encendidos unos días por si hay que volver atrás.
11. **Programar los respaldos diarios** de la base fuera del VPS y hacer una prueba de restauración.
12. **Apagar** Vercel y Railway cuando todo funcione una o dos semanas.

## 7. LOPDP: ¿importa dónde está el centro de datos?

**Sí puede importar, con matices.** Lo que dicen las fuentes oficiales y serias:

- **LOPDP, Capítulo IX** (Quinto Suplemento del Registro Oficial n.º 459, 26-may-2021; texto leído en https://consejodecomunicacion.gob.ec/wp-content/uploads/downloads/2021/07/lotaip/Ley Orgánica de Protección de Datos Personales.pdf, págs. 27-30, 1-dic-2026):
  - **Art. 56:** se puede transferir a países que tengan un «nivel adecuado de protección», y la Autoridad lo declara con una «resolución motivada».
  - **Art. 57:** si el país no tiene esa declaración, se puede transferir con «garantías adecuadas» sustentadas en un «instrumento jurídico [...] vinculante».
  - **Art. 59:** en los demás casos hace falta autorización de la Autoridad, y las transferencias internacionales «deberán ser registradas previamente en el Registro Nacional de Protección de Datos Personales».
  - **Art. 60:** hay excepciones, entre ellas el consentimiento explícito del titular y la ejecución de un contrato con el titular.
- **Norma General de Transferencias, Resolución SPDP-SPD-2026-0004-R** (28-ene-2026), según el resumen del estudio NMS (https://nmslaw.com.ec/blog/2026/02/02/spdp-transferencias-comunicaciones-datos-personales-ecuador-internacionales/, 2-feb-2026, consultado el 1-dic-2026):
  - los países de la **CAN** (Colombia, Perú y Bolivia) se tratan como de nivel adecuado; el resumen **no trae una lista** que incluya a Brasil ni a EE. UU.;
  - se aceptan como garantía las cláusulas contractuales tipo de la Red Iberoamericana y la certificación;
  - existe un Registro Nacional de Transferencias Internacionales;
  - el resumen dice que las obligaciones de los encargados aplican «incluso cuando estas se ejecuten fuera del territorio ecuatoriano», pero **no dice expresamente** que alojar datos en un proveedor extranjero sea una transferencia internacional.

**Consecuencia práctica (inferencia, no dictamen legal):**
- Brasil y EE. UU. no aparecen como «nivel adecuado» en lo leído. Si el VPS guarda datos personales reales de Torvesa, habría que apoyarse en el contrato o las cláusulas del proveedor (art. 57) o en otra vía del art. 60, y revisar la obligación de registro (art. 59).
- **Ojo:** esto **ya pasa hoy** con Vercel, Railway, Slack y el LLM, que también están fuera de Ecuador. Migrar al VPS no crea el problema; puede **reducir** el número de proveedores extranjeros (de dos a uno para la base y la API).
- Para el proyecto de clase, con datos simulados, no aplica. Para la operación real, consultar con un abogado o con la SPDP.

## 8. Riesgos

| Riesgo | Efecto | Mitigación |
|---|---|---|
| Precio de renovación casi el doble (KVM 1: USD 6,49 → 11,99) | El costo sube en el año 3 | Presupuestar con el precio de renovación |
| Promo de Cyber Week sin fecha de fin | El precio puede cambiar antes de comprar | Volver a verificar el día de la compra |
| Pago adelantado de 24 meses | Se inmoviliza dinero; si el proyecto se cae, se pierde (salvo los 30 días de garantía) | Decidir después de probar |
| Un solo servidor | Si se cae, se cae todo | Respaldos fuera del VPS y plan de recuperación |
| Operación manual | Parches olvidados = huecos de seguridad | Actualizaciones automáticas y una lista mensual |
| Ubicación fija | Cambiar de país obliga a reinstalar y borra los respaldos | Elegir bien desde el inicio |
| Una sola instantánea manual | Un error pisa la anterior | Respaldo propio de la base |
| LOPDP | Datos reales fuera de Ecuador sin la base legal | Revisión legal antes de usar datos reales |

## No verificado

- **Precio de Hostinger con plazo de 1 mes o de 12 meses:** la página solo muestra el de 24 meses. Tampoco se verificó si el sitio para Ecuador muestra otros precios ni si cobra IVA.
- **Precio de los respaldos diarios de Hostinger:** un buscador citó USD 6,00/mes desde el artículo de soporte, pero la página abierta no muestra el monto. No se cita.
- **Ciudad del centro de datos de Brasil** (un agregador dice São Paulo y un blog de Hostinger anunció São Paulo; el artículo oficial de ubicaciones solo dice «Brazil»). Tampoco se verificó si los cuatro planes se ofrecen en todas las ubicaciones.
- **Si Vercel Hobby permite uso comercial:** la página de precios y la del plan no lo dicen; habría que leer los Términos de Servicio.
- **Gasto real de Railway** de TEAMSLASH: hace falta la factura o el panel de uso (lo tiene Diego).
- **Recargo regional de Contabo en EE. UU.** y monto del cargo de instalación mensual: la página no los publica.
- **Precio exacto del respaldo de Hetzner** como porcentaje: la página da «desde EUR 1,0980».
- **Texto oficial de la Resolución SPDP-SPD-2026-0004-R:** solo se leyó el resumen de un estudio jurídico y una nota de LexLatin (6-may-2026). Falta abrir el Registro Oficial; un buscador lo ubicó en el Tercer Suplemento n.º 225 del 13-feb-2026, sin abrirlo.
- **Tipo de cambio EUR→USD:** no se aplicó.
