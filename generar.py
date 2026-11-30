"""Genera index.html con el mapa de Argentina inline (datos: web/assets/mapa-argentina.json, IGN via Georef)."""
import json, html

MAP = json.load(open("datos/mapa-argentina.json"))
W, H = MAP["w"], MAP["h"]


def mapa_svg():
    """Mapa de origen: la foto del viñedo (.mapa-foto) se recorta con la silueta del país, como las letras del título.
    El recorte es un clipPath dentro de la misma página (reusa las provincias con <use>), así funciona también
    abriendo el archivo directo (file://), donde Chrome bloquea las máscaras que cargan un SVG externo."""
    nombres = [n for n in MAP["paths"] if n != "Mendoza"]
    otros = "".join(f'<path id="mp{i}" d="{MAP["paths"][n]}"/>' for i, n in enumerate(nombres))
    usos = "".join(f'<use href="#mp{i}"/>' for i in range(len(nombres))) + '<use href="#mp-mza"/>'
    sx, sy = MAP["sanrafael"]
    return (
        f'<div class="mapa-fondo" style="--fx:{sx/W:.4f};--fy:{sy/H:.4f};--ar:{W/H:.4f}">'
        f'<div class="mapa-foto" aria-hidden="true"></div>'
        f'<svg class="mapa-svg" viewBox="0 0 {W:.0f} {H:.0f}" preserveAspectRatio="none" role="img" '
        f'aria-label="Mapa de Argentina con la provincia de Mendoza resaltada y San Rafael marcado">'
        f'<defs><clipPath id="mapa-recorte" clipPathUnits="objectBoundingBox" transform="scale({1/W:.8f} {1/H:.8f})">{usos}</clipPath></defs>'
        f'<g class="mapa__prov">{otros}</g>'
        f'<path class="mapa__mza" id="mp-mza" d="{MAP["paths"]["Mendoza"]}"/>'
        f'<circle class="mapa__pt-o" cx="{sx:.0f}" cy="{sy:.0f}" r="13"/>'
        f'<circle class="mapa__pt-i" cx="{sx:.0f}" cy="{sy:.0f}" r="6.5"/>'
        f'<text class="mapa__rotulo" x="{sx+19:.0f}" y="{sy+7:.0f}">San Rafael</text>'
        f'</svg></div>'
    )


WA = "https://wa.me/message/XOJZ5AEVAY3NC1"
LEGAL = "Beber con moderación. Prohibida su venta a menores de 18 años."


def btn(txt="Pedir por WhatsApp", extra=""):
    return f'<a class="btn btn--wa {extra}" href="{WA}" target="_blank" rel="noopener"><span>{txt}</span><span class="vh"> (se abre en una pestaña nueva)</span></a>'


# ---------- datos para buscadores e IA (solo datos ya visibles en el sitio) ----------
BASE = "https://rugido-de-leon.vercel.app/"  # cambiar cuando haya dominio propio
FECHA = "2026-11-30"
IG = "https://www.instagram.com/rugidodeleon.oficial/"
DESC = "Rugido de León es un Malbec 2025 de San Rafael, Mendoza, elaborado por Almabras S.A. y comercializado por Quilam S.A.S."
ORG = {"@type": "Organization", "@id": BASE + "#org", "name": "Rugido de León", "legalName": "Quilam S.A.S.",
       "taxID": "30-71623577-3", "url": BASE, "logo": BASE + "assets/og.jpg", "description": DESC,
       "email": "rugidodeleonoficialsf@gmail.com", "telephone": "+54 3564 675441", "sameAs": [IG],
       "address": {"@type": "PostalAddress", "streetAddress": "Belgrano 4016", "postalCode": "2400",
                   "addressLocality": "San Francisco", "addressRegion": "Córdoba", "addressCountry": "AR"},
       "areaServed": ["San Francisco", "Córdoba", "Ciudad Autónoma de Buenos Aires", "Rosario", "Rafaela"]}
VINO = {"@type": "Product", "name": "Rugido de León Malbec 2025", "category": "Vino tinto Malbec",
        "description": "Malbec seco de San Rafael, Mendoza: frutas rojas, toques de madera y taninos suaves.",
        "image": BASE + "assets/og.jpg", "brand": {"@type": "Brand", "name": "Rugido de León"},
        "additionalProperty": [{"@type": "PropertyValue", "name": n, "value": v} for n, v in
            [("Cepa", "Malbec"), ("Alcohol", "13,1%"), ("Estilo", "Seco"), ("Cosecha", "2025"), ("Medida", "750 ml")]]}
WEB = {"@type": "WebSite", "name": "Rugido de León", "url": BASE, "inLanguage": "es-AR", "publisher": {"@id": BASE + "#org"}}


def ld(*nodos):
    j = json.dumps({"@context": "https://schema.org", "@graph": list(nodos)}, ensure_ascii=False)
    return '<script type="application/ld+json">' + j + "</script>"


LD_HOME = ld(ORG, WEB, VINO, {"@type": "WebPage", "url": BASE, "name": "Rugido de León", "dateModified": FECHA})


page = f"""<!doctype html>
<html lang="es-AR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Rugido de León | Malbec de San Rafael, Mendoza</title>
<meta name="description" content="Malbec 2025 de San Rafael, Mendoza. Seco, de frutas rojas y taninos suaves. Pedilo por WhatsApp.">
<meta property="og:title" content="Rugido de León | La libertad no se negocia, se conquista">
<meta property="og:description" content="Malbec 2025 de San Rafael, Mendoza. Pedilo por WhatsApp.">
<meta property="og:image" content="{BASE}assets/og.jpg">
<meta property="og:url" content="{BASE}">
<meta property="og:site_name" content="Rugido de León">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_AR">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.png" type="image/png" sizes="48x48">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="canonical" href="{BASE}">
{LD_HOME}
<meta name="theme-color" content="#0F1633">
<link rel="preload" href="assets/hero-noche.webp" as="image" media="(min-width: 861px)" fetchpriority="high">
<link rel="preload" href="assets/hero-celular-color.webp" as="image" media="(max-width: 860px)" fetchpriority="high">
<link rel="preload" href="assets/botella.webp" as="image">
<link rel="preload" href="fonts/LibreBaskerville-Variable.ttf" as="font" type="font/ttf" crossorigin>
<link rel="stylesheet" href="styles.css?v=209">
<noscript><style>.pie{{background-image:url("assets/pie-andes.webp")}}.reveal>*{{opacity:1!important;transform:none!important}}.ln>span{{transform:none!important}}.hero__cta>*{{opacity:1!important;transform:none!important}}</style></noscript>
</head>
<body>
<a class="skip" href="#marca">Saltar al contenido</a>

<div class="tramo">
<!-- La botella acompaña el scroll y queda clavada al final de la sección de mayoristas -->
<div class="riel" aria-hidden="true">
  <div class="botella" id="botella">
    <img src="assets/botella.webp" alt="" width="332" height="1200" fetchpriority="high" decoding="async">
  </div>
</div>

<header class="hero" id="inicio">
  <div class="hero__fondo" aria-hidden="true"><i class="capa"></i></div>
  <nav class="nav" aria-label="Principal">
    <a href="#marca">El vino</a>
    <a href="#origen">Origen</a>
    <a href="#vino-en-accion">Para negocios</a>
    <a href="#envios">Comprar</a>
  </nav>
  <div class="hero__grid">
    <h1 class="hero__titulo"><span class="ln" style="--l:0"><span>La libertad</span></span> <span class="ln" style="--l:1"><span>no se negocia,</span></span> <span class="ln ln--lila" style="--l:2"><span>se conquista.</span></span></h1>
    <div class="hero__cta">
      <p class="hero__texto">Malbec de San Rafael, Mendoza: frutas rojas, toques de madera y taninos suaves.</p>
      {btn()}
      <a class="hero__ver" href="#marca">Ver el vino</a>
    </div>
  </div>
  <p class="vh">Botella de Rugido de León Malbec 2025, con cápsula violeta y etiqueta azul y crema con un león rugiendo, sobre una laja de pizarra con uvas Malbec, cerezas y trozos de roble; detrás, un viñedo y los Andes nevados al atardecer.</p>
  <p class="hero__legal">{LEGAL}</p>
</header>

<main class="pila">

<section class="card acc-violeta" id="marca" aria-labelledby="t-marca">
  <h2 class="vh" id="t-marca">Rugido de León</h2>
  <div class="titulo-marca reveal" aria-hidden="true">
    <span class="h-foto h-foto--izq">RUGIDO</span>
    <span class="h-foto h-foto--der">DE LEÓN</span>
  </div>
  <div class="card__grid">
    <div class="col col--izq reveal">
      <p class="lead">Este vino captura esa fuerza salvaje en una botella: un vino noble, franco y con la personalidad de quien no teme alzar la voz.</p>
      <ul class="notas">
        <li><span class="detalle">Notas</span>Notas de frutas rojas bien marcadas</li>
        <li><span class="detalle">Toques</span>Sutiles toques de madera</li>
        <li><span class="detalle">Taninos</span>Taninos suaves y gran persistencia</li>
      </ul>
    </div>
    <div class="col__centro"></div>
    <div class="col col--der reveal">
      <dl class="ficha ficha--dos">
        <div class="ancho"><dt class="detalle">Cepa</dt><dd>Malbec</dd></div>
        <div><dt class="detalle">Alcohol</dt><dd><span class="num" data-valor="13.1" data-dec="1" data-suf="%">13,1%</span></dd></div>
        <div><dt class="detalle">Estilo</dt><dd>Seco</dd></div>
        <div><dt class="detalle">Cosecha</dt><dd><span class="num" data-valor="2025" data-dec="0" data-sep="0">2025</span></dd></div>
        <div><dt class="detalle">Medida</dt><dd><span class="num" data-valor="750" data-dec="0" data-suf=" ml">750 ml</span></dd></div>
      </dl>
    </div>
  </div>
  <img class="mbotella" src="assets/botella.webp" alt="" aria-hidden="true" width="332" height="1200" loading="lazy" decoding="async">
</section>

<section class="card acc-azul" id="origen" aria-labelledby="t-origen">
  {mapa_svg()}
  <div class="card__grid">
    <div class="col col--izq col--mapa" aria-hidden="true"></div>
    <div class="col__centro"></div>
    <div class="col col--der reveal">
      <h2 class="h1 h1--chico" id="t-origen">Hecho en San Rafael,<br>Mendoza.</h2>
      <p class="cuerpo">Se elabora y fracciona en la bodega Almabras, en Las Paredes, al sur de Mendoza, con Malbec de la zona.</p>
      <ul class="notas-chicas">
        <li><span class="detalle">Elabora y fracciona</span>Almabras S.A.</li>
        <li><span class="detalle">Bodega</span>Los Sauces 2227, Las Paredes, San Rafael</li>
        <li><span class="detalle">Registro INV</span>K72643. Vino de libre circulación, con certificado de análisis del INV.</li>
      </ul>
    </div>
  </div>
  <img class="mbotella" src="assets/botella.webp" alt="" aria-hidden="true" width="332" height="1200" loading="lazy" decoding="async">
</section>

<section class="card acc-violeta" id="vino-en-accion" aria-labelledby="t-accion">
  <div class="card__grid">
    <div class="col col--izq reveal">
      <h2 class="h1" id="t-accion">El vino<br>en acción</h2>
      <p class="lead">Para restaurantes, vinotecas y distribuidoras.</p>
      <ul class="lista-may">
        <li>Precios por cantidad y por palet. Escribinos y te pasamos la lista.</li>
        <li>Caja de seis botellas.</li>
        <li>Palet: 150 cajas, 900 botellas, con envío sin cargo a Buenos Aires y a otras provincias, a consultar.</li>
      </ul>
      {btn("Pedir la lista por WhatsApp")}
    </div>
    <div class="col__centro"></div>
    <div class="col col--der reveal">
      <figure class="foto-accion">
        <img src="assets/vino-en-accion.webp" width="671" height="802" loading="lazy" decoding="async" alt="Botella de Rugido de León en la mano, junto a un fuego de leña encendido">
      </figure>
    </div>
  </div>
  <img class="mbotella" src="assets/botella.webp" alt="" aria-hidden="true" width="332" height="1200" loading="lazy" decoding="async">
</section>

<section class="card acc-azul" id="envios" aria-labelledby="t-envios">
  <div class="card__grid">
    <div class="col col--izq reveal">
      <h2 class="h2" id="t-envios">Envíos</h2>
      <ul class="envios">
        <li><strong>A las sucursales</strong><span>Sin cargo. Retirá tu pedido en San Francisco, Buenos Aires, Córdoba, Rafaela o Rosario (direcciones al pie).</span></li>
        <li><strong>A domicilio</strong><span>Sin cargo desde 3 cajas en Rafaela, Córdoba, CABA, AMBA, Rosario y San Francisco. Con menos de 3 cajas, la entrega cuesta $29.000. En San Francisco siempre es sin cargo.</span></li>
        <li><strong>Palet de 900 botellas</strong><span>Envío sin cargo a Buenos Aires y a otras provincias. Las consultás y te confirmamos.</span></li>
      </ul>
    </div>
    <div class="col__centro"></div>
    <div class="col col--der reveal">
      <h2 class="h2" id="t-comprar">Cómo comprar</h2>
      <ol class="pasos">
        <li><span class="paso__n">1</span><div><strong>Escribinos por WhatsApp</strong><span>Contanos qué necesitás y consultá por la oferta de fin de año.</span></div></li>
        <li><span class="paso__n">2</span><div><strong>Elegí botellas o caja</strong><span>Caja de seis botellas.</span></div></li>
        <li><span class="paso__n">3</span><div><strong>Coordiná el pago y el envío</strong><span>Sucursal o domicilio, por WhatsApp.</span></div></li>
      </ol>
      <!-- A CONFIRMAR con el cliente: vigencia de la oferta de fin de año. Envío: regla confirmada el 19/11/2026 (gratis desde 3 cajas) -->
      <p class="oferta"><strong>Oferta de fin de año:</strong> caja de seis botellas y envío a domicilio sin cargo desde 3 cajas.</p>
      {btn("Consultá por la oferta de fin de año")}
    </div>
  </div>
  <img class="mbotella" src="assets/botella.webp" alt="" aria-hidden="true" width="332" height="1200" loading="lazy" decoding="async">
</section>

</main>
</div><!-- /tramo -->

<footer class="pie" id="pie">
  <div class="pie__top">
    <div class="pie__marca reveal">
      <p class="pie__lema">La libertad no se negocia, se conquista.</p>
      {btn("Consultá por la oferta de fin de año")}
      <p class="pie__legal">{LEGAL}</p>
      <p class="pie__datos">Quilam S.A.S. · CUIT 30-71623577-3 · IVA Responsable Inscripto · Belgrano 4016, San Francisco, Córdoba · Consultas y reclamos: 3564 675441 · <a href="mailto:rugidodeleonoficialsf@gmail.com">rugidodeleonoficialsf@gmail.com</a> · Todos los días, las 24 horas</p>
    </div>
    <div class="pie__col reveal">
      <h2 class="detalle">Contacto</h2>
      <ul class="pie__lista">
        <li><a href="{WA}" target="_blank" rel="noopener">WhatsApp 3564 507507<span class="vh"> (se abre en una pestaña nueva)</span></a></li>
        <li><a href="https://www.instagram.com/rugidodeleon.oficial/" target="_blank" rel="noopener">@rugidodeleon.oficial<span class="vh"> (se abre en una pestaña nueva)</span></a></li>
      </ul>
      <h2 class="detalle">Información</h2>
      <!-- Páginas legales en BORRADOR: revisar con un abogado y completar los datos entre corchetes antes de publicar -->
      <ul class="pie__lista">
        <li><a href="preguntas.html">Quiénes somos y preguntas</a></li>
        <li><a href="terminos.html">Términos de venta</a></li>
        <li><a href="privacidad.html">Política de privacidad</a></li>
        <li><a href="arrepentimiento.html">Botón de arrepentimiento</a></li>
      </ul>
    </div>
    <div class="pie__col pie__col--suc reveal">
      <h2 class="detalle">Sucursales</h2>
      <ul class="pie__lista pie__lista--suc">
        <li><strong>San Francisco</strong>Santiago Pampiglione 4611, Parque Industrial</li>
        <li><strong>Buenos Aires</strong>Int. Rabanal 1456 (ex Roca), Nueva Pompeya, CABA</li>
        <li><strong>Córdoba</strong>Parque Industrial Polo 52, Nave 84</li>
        <li><strong>Rafaela</strong>Gálvez 281</li>
        <li><strong>Rosario</strong>Av. Alberdi 25 / 25 bis</li>
      </ul>
    </div>
  </div>
  <div class="pie__andes" aria-hidden="true">
    <p class="pie__nombre"><span>RUGIDO</span><span>DE LEÓN</span></p>
  </div>
</footer>

<!-- Aviso de mayoría de edad -->
<div class="edad" id="edad" role="dialog" aria-modal="true" aria-labelledby="t-edad" hidden>
  <div class="edad__caja">
    <div class="edad__lado" aria-hidden="true"><img src="assets/botella.webp" alt="" width="332" height="1200" decoding="async"></div>
    <div class="edad__cuerpo">
      <span class="edad__sello" aria-hidden="true">+18</span>
      <h2 id="t-edad">¿Sos mayor de 18 años?</h2>
      <p class="edad__txt">Este sitio promociona bebidas alcohólicas. La venta está prohibida a menores de 18 años.</p>
      <div class="edad__botones">
        <button class="btn" id="edad-si" type="button">Sí, soy mayor de 18</button>
        <button class="btn btn--sec" id="edad-no" type="button">No</button>
      </div>
      <p class="edad__nota" id="edad-nota" role="status"></p>
      <p class="edad__legal">{LEGAL}</p>
    </div>
  </div>
</div>

<script src="https://cdn.jsdelivr.net/npm/lenis@1.3.28/dist/lenis.min.js" integrity="sha384-dfVjORqODkxAh3ECkcX+hquq/NhHWpbxW8/WemeXIqtUT5p2BSI9GAWWSUbTpJ3m" crossorigin="anonymous"></script>
<script src="main.js?v=146"></script>
</body>
</html>
"""
open("index.html", "w").write(page)
print("index.html", len(page))


# ---------- paginas legales (BORRADOR: revisar con un abogado antes de publicar) ----------
def legal(archivo, titulo, cuerpo):
    h = f"""<!doctype html>
<html lang="es-AR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="favicon.png" type="image/png" sizes="48x48">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="robots" content="noindex">
<title>{titulo} | Rugido de León</title>
<link rel="stylesheet" href="styles.css">
</head>
<body class="legal-body">
<main class="legal">
  <a class="legal__volver" href="index.html">&larr; Volver al sitio</a>
  <h1>{titulo}</h1>
  <p>Última actualización: 30 de noviembre de 2026</p>
{cuerpo}
</main>
</body>
</html>
"""
    open(archivo, "w").write(h)

VENDEDOR = "Quilam S.A.S., CUIT 30-71623577-3, IVA Responsable Inscripto, domicilio en Belgrano 4016, (2400) San Francisco, Córdoba"
ATENCION = "por teléfono o WhatsApp al 3564 675441, todos los días, las 24 horas"

legal("terminos.html", "Términos de venta", f"""
  <h2>Quién vende</h2>
  <p>El vino Rugido de León es comercializado por {VENDEDOR}. Está elaborado por Almabras S.A., San Rafael, Mendoza (INV K72643).</p>
  <h2>Quién puede comprar</h2>
  <p>La venta de bebidas alcohólicas está prohibida a menores de 18 años. Al hacer un pedido declarás ser mayor de edad.</p>
  <h2>Cómo se hace un pedido</h2>
  <p>Los pedidos se hacen por WhatsApp al 3564 507507. El pedido se confirma cuando te respondemos con el detalle, el precio y la forma de pago.</p>
  <h2>Precios</h2>
  <p>Los precios publicados son por botella de 750 ml y por caja de seis botellas, en pesos argentinos, sin IVA incluido: el IVA se suma al precio publicado. Las ofertas siguen vigentes, sin fecha de finalización, mientras haya stock.</p>
  <h2>Envíos</h2>
  <p>El envío a las sucursales (San Francisco, Buenos Aires, Córdoba, Rafaela y Rosario) es sin cargo. La entrega a domicilio en Rafaela, Córdoba, CABA, AMBA, Rosario y San Francisco es sin cargo desde 3 cajas; con menos de 3 cajas cuesta $29.000, salvo en San Francisco, donde siempre es sin cargo. Para los palets, las provincias y las condiciones se consultan y se confirman por WhatsApp.</p>
  <h2>Formas de pago</h2>
  <p>Efectivo o transferencia.</p>
  <h2>Cambios y devoluciones</h2>
  <p>Podés arrepentirte de la compra dentro de los 10 días corridos de recibido el producto. Mirá la página de Botón de arrepentimiento. Si el producto llega dañado, escribinos por WhatsApp y lo resolvemos.</p>
  <h2>Consultas y reclamos</h2>
  <p>Te atendemos {ATENCION}.</p>
  <h2>Consumo responsable</h2>
  <p>Beber con moderación. Prohibida su venta a menores de 18 años.</p>
""")

legal("privacidad.html", "Política de privacidad", f"""
  <h2>Responsable de los datos</h2>
  <p>{VENDEDOR}.</p>
  <p>El vino está elaborado por Almabras S.A., San Rafael, Mendoza (INV K72643).</p>
  <p>Consultas y reclamos: por teléfono o WhatsApp al 3564 675441 o por mail a rugidodeleonoficialsf@gmail.com, todos los días, las 24 horas.</p>
  <h2>Qué datos tratamos</h2>
  <p>Cuando nos escribís por WhatsApp recibimos tu número de teléfono y el contenido de tu mensaje. Si hacés un pedido, además, los datos de entrega y de contacto que nos pasás. Este sitio no usa cookies de seguimiento ni formularios. Solo recuerda en tu navegador, mientras dura la visita, que confirmaste ser mayor de edad.</p>
  <h2>Cuánto tiempo los guardamos</h2>
  <p>No conservamos tus datos una vez resuelta la consulta o entregado el pedido, salvo los que la ley obliga a guardar, como los de facturación.</p>
  <h2>Para qué los usamos</h2>
  <p>Para responder tu consulta, gestionar el pedido, coordinar el envío y cumplir obligaciones legales y fiscales.</p>
  <h2>Con quién los compartimos</h2>
  <p>Con quien haga el envío y con los proveedores de pago, solo en lo necesario para entregarte el pedido. No vendemos tus datos.</p>
  <h2>Tus derechos</h2>
  <p>Podés pedir acceso, rectificación o supresión de tus datos {ATENCION}, o por mail a rugidodeleonoficialsf@gmail.com. La Agencia de Acceso a la Información Pública (AAIP) es el órgano de control de la Ley 25.326 y puede atender denuncias.</p>
  <h2>Cambios</h2>
  <p>Podemos actualizar esta política. La versión vigente es la publicada en esta página.</p>
""")

legal("arrepentimiento.html", "Botón de arrepentimiento", f"""
  <h2>Tu derecho</h2>
  <p>Si compraste a distancia, podés revocar la compra dentro de los 10 días corridos contados desde que recibiste el producto, sin costo para vos (art. 34 de la Ley 24.240 de Defensa del Consumidor).</p>
  <h2>Cómo pedirlo</h2>
  <p>Escribinos por WhatsApp al 3564 507507 indicando tu nombre, el número o la fecha del pedido y que querés revocar la compra. También te atendemos {ATENCION}.</p>
  <p><a class="btn" href="{WA}" target="_blank" rel="noopener">Revocar mi compra por WhatsApp</a></p>
  <h2>Qué pasa después</h2>
  <p>Dentro de las 24 horas te confirmamos la recepción con un código de identificación, y te devolvemos el dinero de la compra del producto por el mismo medio de pago. Si el producto todavía no se envió, la devolución es directa. Si ya lo recibiste y estás dentro de los 10 días corridos, coordinamos antes la devolución del producto: el envío de vuelta lo paga el vendedor, sin costo para vos. La devolución procede siempre y cuando el producto no se haya abierto: si ya se abrió o se consumió, no hay devolución.</p>
  <p>Datos del vendedor: {VENDEDOR}.</p>
""")
print("paginas legales generadas")


# ---------- quienes somos y preguntas frecuentes (revisar con el cliente antes de publicar) ----------
SOMOS = [
    "Rugido de León es un Malbec de San Rafael, Mendoza. Se elabora y fracciona en la bodega Almabras, en Las Paredes (Los Sauces 2227), con Malbec de la zona. Registro INV K72643.",
    "Lo comercializa Quilam S.A.S., CUIT 30-71623577-3, con domicilio en Belgrano 4016, San Francisco, Córdoba.",
]
PREGUNTAS = [
    ("¿Qué vino es Rugido de León?", "Un Malbec 2025 seco de San Rafael, Mendoza, de 13,1% de alcohol, en botella de 750 ml. Tiene notas de frutas rojas, sutiles toques de madera y taninos suaves."),
    ("¿Dónde se elabora?", "Se elabora y fracciona en la bodega Almabras S.A., en Las Paredes, San Rafael, Mendoza."),
    ("¿Cómo se compra?", "Por WhatsApp al 3564 507507. Viene en caja de seis botellas. El pago es en efectivo o transferencia."),
    ("¿Hacen envíos?", "El envío a las sucursales de San Francisco, Buenos Aires, Córdoba, Rafaela y Rosario es sin cargo. A domicilio es sin cargo desde 3 cajas en Rafaela, Córdoba, CABA, AMBA, Rosario y San Francisco; con menos de 3 cajas cuesta $29.000, salvo en San Francisco, donde siempre es sin cargo."),
    ("¿Venden a restaurantes, vinotecas y distribuidoras?", "Sí. Hay precios por cantidad y por palet (150 cajas, 900 botellas). La lista se pide por WhatsApp."),
    ("¿Quién puede comprar?", "Solo mayores de 18 años. Beber con moderación."),
]
LD_PREG = ld(ORG, {"@type": "FAQPage", "url": BASE + "preguntas.html", "dateModified": FECHA, "mainEntity": [
    {"@type": "Question", "name": p, "acceptedAnswer": {"@type": "Answer", "text": r}} for p, r in PREGUNTAS]})
cuerpo = "  <h2>Quiénes somos</h2>\n" + "".join(f"  <p>{t}</p>\n" for t in SOMOS)
cuerpo += "".join(f"  <h2>{p}</h2>\n  <p>{r}</p>\n" for p, r in PREGUNTAS)
cuerpo += f'  <h2>Contacto</h2>\n  <p>WhatsApp 3564 507507. Consultas y reclamos: 3564 675441 o <a href="mailto:rugidodeleonoficialsf@gmail.com">rugidodeleonoficialsf@gmail.com</a>. Instagram: <a href="{IG}" target="_blank" rel="noopener">@rugidodeleon.oficial</a>.</p>'
legal("preguntas.html", "Rugido de León: quiénes somos y preguntas", cuerpo)
h = open("preguntas.html").read().replace('<meta name="robots" content="noindex">',
    f'<meta name="description" content="Quiénes elaboran y venden el Malbec Rugido de León, cómo comprarlo y cómo son los envíos.">\n<link rel="canonical" href="{BASE}preguntas.html">\n{LD_PREG}')
open("preguntas.html", "w").write(h)

open("robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
urls = "".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{FECHA}</lastmod></url>\n" for u in ["", "preguntas.html"])
open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
