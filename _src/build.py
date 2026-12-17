# Arma index.html = interior de boda-zuleyma-y-horlando con los datos de Beatriz & Mario.
# Fuente: _src/zh-invitacion.html (copia intacta de zuleyma/invitacion.html). Idempotente.
import re, sys, json, os, math
from PIL import Image, ImageOps
from urllib.parse import quote_plus
B = 'C:/Users/aleja/boda-beatriz-y-mario/'
O = B + '_src/orig/'

# ---------------- fotos ----------------
def crop(n, out, W, H, fx=.5, fy=.5, q=82):
    im = ImageOps.exif_transpose(Image.open(O + f'{n:02d}.jpg')).convert('RGB')
    w, h = im.size; r = W / H
    if w / h > r:
        cw = int(h * r); x = int(min(max(fx * w - cw / 2, 0), w - cw)); im = im.crop((x, 0, x + cw, h))
    else:
        ch = int(w / r); y = int(min(max(fy * h - ch / 2, 0), h - ch)); im = im.crop((0, y, w, y + ch))
    im.resize((W, H), Image.LANCZOS).save(B + out, quality=q, optimize=True, progressive=True)
if '--fotos' in sys.argv:
    crop(10, 'fotos/hero.jpg', 730, 1024, .5, .5)
    crop(7, 'fotos/f-lazo.jpg', 900, 1200, .5, .45)
    crop(9, 'fotos/f-itin.jpg', 900, 1200, .5, .45)
    crop(16, 'fotos/rut-1.jpg', 900, 1200, .5, .6)
    crop(17, 'fotos/rut-2.jpg', 900, 1200, .47, .5)
    crop(12, 'fotos/f-suave.jpg', 900, 1200, .5, .5)
    crop(27, 'fotos/f-1cor.jpg', 900, 1200, .5, .5)
    crop(3, 'fotos/final.jpg', 933, 1400, .5, .5)
    crop(25, 'fotos/ceremonia.jpg', 1000, 667, .55, .5)
    crop(26, 'fotos/recepcion.jpg', 1000, 667, .45, .5)
    for i in range(1, 27):
        crop(i, f'galeria/m{i:02d}.jpg', 744, 1024, .5, .45, 78)
    import qrcode
    qr = qrcode.QRCode(border=1, box_size=10, error_correction=qrcode.constants.ERROR_CORRECT_M)
    qr.add_data('https://boda-beatriz-y-mario.vercel.app/album'); qr.make(fit=True)
    qr.make_image(fill_color='#3b2a10', back_color='white').convert('RGB').resize((376, 376), Image.NEAREST).save(B + 'qr-album.png')

s = open(B + '_src/zh-invitacion.html', encoding='utf-8').read()
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit(f'[{n}] {old[:80]}')
    s = s.replace(old, new)
def rx(pat, new, flags=re.S, cnt=1):
    global s
    s2, n = re.subn(pat, lambda m: new, s, count=cnt, flags=flags)
    if n != cnt: sys.exit('RX ' + pat[:80])
    s = s2
def cut(a, b):  # quita desde la línea con a hasta la línea anterior a b
    global s
    L = s.split('\n'); i = next(k for k, l in enumerate(L) if a in l); j = next(k for k in range(i + 1, len(L)) if b in L[k])
    del L[i:j]; s = '\n'.join(L)

# ---------- head ----------
rep('<title>Zuleyma &amp; Horlando · 3·IV·MMXXVII</title>', '<title>José Mario &amp; Beatriz · 16·I·MMXXVII</title>')
rep('Con la bendición de Dios y de nuestros padres. Houston y Montgomery, Texas — 3 de Abril de 2027', 'Con la bendición de Dios y de nuestros padres. Martínez de la Torre, Veracruz — 16 de Enero de 2027')
rep('Invitación de boda Zuleyma y Horlando — 3 de Abril de 2027', 'Invitación de boda José Mario y Beatriz — 16 de Enero de 2027')
s = s.replace('og-image.jpg?v=3', 'og-image.jpg?v=3')
rx(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="Sábado 16 de Enero de 2027 · Martínez de la Torre, Veracruz">')
rx(r'<meta property="og:url"[^>]*>\n', '')
s = s.replace('hora de Texas', 'hora del centro de México')

# ---------- idioma: solo español (sin selector) ----------
cut('<!-- SELECTOR DE IDIOMA -->', '<div id="zhEnv2"></div>')

# ---------- hero ----------
rep('src="fotos/zh-hero2.jpg" alt="Zuleyma y Horlando en la playa"', 'src="fotos/hero.jpg" alt="Beatriz y Mario a la orilla del mar"')
rep('<span class="zh-nm">Zuleyma</span>', '<span class="zh-nm">José Mario</span>')
rep('<span class="zh-nm">Horlando</span>', '<span class="zh-nm">Beatriz</span>')
rep('<p class="zh-date" data-en="Saturday, April 3, 2027">Sábado, 3 de Abril de 2027</p>', '<p class="zh-date">Sábado, 16 de Enero de 2027</p>')

# ---------- versículo al inicio (Ecl 4:9-12) ----------
m = re.search(r'\n  <!-- VERSÍCULO -->\n  <div class="zvs" id="versiculo">.*?\n  </div>\n', s, re.S)
vers = m.group(0); s = s.replace(vers, '\n')
fl = re.search(r'<svg class="zvs-fl".*?</svg>', vers, re.S).group(0)
def zvs(q, ref, sub='', idd='', big=False):
    st = '' if big else ' style="font-size:clamp(21px,6vw,25px);line-height:1.32;max-width:330px"'
    return (f'\n  <div class="zvs"{idd}>\n    {fl}\n    <p class="zvs-q"{st}>&ldquo;{q}&rdquo;</p>\n'
            f'    <p class="zvs-ref"><span class="l"></span><span>{ref}</span><span class="l"></span></p>\n'
            + (f'    <p class="zvs-sub">{sub}</p>\n' if sub else '') + f'    {fl}\n  </div>\n')
rep('\n  <!-- PASE · se llena con los datos del panel -->',
    '\n  <!-- VERSÍCULO -->' + zvs('Mejor son dos que uno porque si uno cae el otro lo levanta y cordón de tres dobleces no se rompe pronto',
                                  'Eclesiastés 4:9-12', 'Dios, tú y yo, en un solo pacto de amor', ' id="versiculo"') +
    '\n  <!-- PASE · se llena con los datos del panel -->')

# ---------- padres ----------
rep('<span class="zh-script zh-par-pre" data-en="With the blessing of">Con la bendición de</span>', '<span class="zh-script zh-par-pre">Con la bendición de Dios y</span>')
CRUZ = '<svg class="zh-cruz" viewBox="0 0 12 18" role="img" aria-label="q.e.p.d." xmlns="http://www.w3.org/2000/svg"><path d="M5 0h2v5h4v2H7v11H5V7H1V5h4z" fill="#1c1c1c"/></svg>'
OLD = '''<span class="zh-par-lbl" data-en="Parents of the Bride">Padres de la Novia</span>
      <p class="zh-par-nm">Tomás &amp; Guadalupe Morales</p>
      <div class="zh-hr" aria-hidden="true"><span class="l"></span><span class="d"></span><span class="l"></span></div>
      <span class="zh-par-lbl" data-en="Parents of the Groom">Padres del Novio</span>
      <p class="zh-par-nm">Joaquín &amp; Guillermina Martínez</p>'''
HR = '<div class="zh-hr" aria-hidden="true"><span class="l"></span><span class="d"></span><span class="l"></span></div>'
NEW = ('<span class="zh-par-lbl">Padres del Novio</span>\n      <p class="zh-par-nm">Alvaro Paulino Perez<br>&amp; Rosa Hernández Malpica ' + CRUZ + '</p>\n      ' + HR + '\n      <span class="zh-par-lbl">Padres de la Novia</span>\n      <p class="zh-par-nm">Jorge Nicolás Alonso<br>&amp; Alma Yuriria Méndez Jerónimo</p>')
rep(OLD, NEW)

# ---------- lazo / pastores ----------
rep('<p class="zh-lead" data-en="We will have the immense honor of being joined by the lasso in holy matrimony by our beloved pastors:">Tendremos el inmenso honor de ser enlazados en santo matrimonio por nuestros amados pastores:</p>',
    '<p class="zh-lead">Tendremos el inmenso honor de ser enlazados en matrimonio por nuestros pastores:</p>')
rep('<p class="zh-lazo-nm">David &amp; Analilia García</p>\n    <div class="zh-hr" aria-hidden="true"><span class="l"></span><span class="d"></span><span class="l"></span></div>\n    <p class="zh-lazo-nm">José &amp; Martha Santos</p>',
    '<p class="zh-lazo-nm">Máximo Ticante Bernabé</p>\n    <p class="zh-lazo-nm zh-lazo-y">&amp;</p>\n    <p class="zh-lazo-nm">Beatriz Franco Maza</p>')
rep('<p class="zh-lead zh-lazo-fin" data-en="United in love and faith, under God\'s eternal purpose.">Unidos en amor y fe, bajo el propósito eterno de Dios.</p>',
    '<p class="zh-lead zh-lazo-fin">Unidos en amor y fe bajo el propósito eterno de Dios</p>')
rep('<img src="fotos/zh-63.jpg" alt="" style="object-position:50% 30%">', '<img src="fotos/f-lazo.jpg" alt="" style="object-position:50% 40%">')

# ---------- cuenta regresiva ----------
rep("new Date('2027-04-03T14:30:00-05:00')", "new Date('2027-01-16T16:00:00-06:00')")

# ---------- foto + 1 Corintios 13:4-7 entre contador e itinerario ----------
VF = ('<section class="zh-vfoto" id="amor" aria-label="1 Corintios 13:4-7"><img src="fotos/f-1cor.jpg" alt="Beatriz y Mario en el bosque" loading="lazy">'
      '<div class="zh-vfoto-tx"><p class="zh-vfoto-q">&ldquo;El amor es sufrido, es benigno; el amor no tiene envidia, el amor no es jactancioso, no se envanece; no hace nada indebido, no busca lo suyo, no se irrita, no guarda rencor; no se goza de la injusticia, mas se goza de la verdad. Todo lo sufre, todo lo cree, todo lo espera, todo lo soporta.&rdquo;</p>'
      '<p class="zh-vfoto-ref"><span class="l"></span><span>1 Corintios 13:4-7</span><span class="l"></span></p></div></section>\n\n')
rep('  <!-- NUESTRA CELEBRACIÓN -->', VF + '  <!-- NUESTRA CELEBRACIÓN -->')

# ---------- itinerario ----------
ev = lambda ic, h, n, d: (f'      <div class="zh-ev">\n        <span class="zh-ico" style="--ic:url(ic/{ic}.svg)" aria-hidden="true"></span>\n'
                          f'        <div class="zh-ev-tx"><p class="zh-ev-h">{h}</p><p class="zh-ev-n">{n}</p>{d}</div>\n      </div>')
dd = lambda t: f'<p class="zh-ev-d">{t}</p>'
items = '\n'.join([
    ev('ic-iglesia', '4:00 p.&nbsp;m.', 'Ceremonia Religiosa', '<p class="zh-ev-v">Iglesia Evangélica La Casa del Alfarero</p>' + dd('En la presencia de Dios uniremos nuestras vidas en un pacto de amor.')),
    ev('ic-bocadillos', '5:30 p.&nbsp;m.', 'Recepción en salón', '<p class="zh-ev-v">Jardín Campestre</p>' + dd('Será un verdadero placer recibirte para celebrar juntos.')),
    ev('ic-pareja', '6:00 p.&nbsp;m.', 'Entrada de novios', dd('Con inmensa alegría haremos nuestra entrada como esposo y esposa.')),
    ev('ic-cena', '7:00 p.&nbsp;m.', 'Cena', dd('Compartiremos la mesa como muestra de gratitud por tu compañía.')),
    ev('ic-pastel', '8:00 p.&nbsp;m.', 'Corte de pastel', dd('Uno de los momentos más dulces de nuestra unión.')),
    ev('ic-brindis', '9:00 p.&nbsp;m.', 'Brindis', dd('Levantaremos nuestras copas para dar gracias por este nuevo comienzo.')),
    ev('ic-actividades', '9:00 p.&nbsp;m.', 'Actividades', dd('Momentos para convivir y celebrar en familia.')),
    ev('ic-vals', '10:00 p.&nbsp;m.', 'Vals', dd('Bailaremos nuestro primer vals como esposos.')),
])
m = re.search(r'(<div class="zh-tl">\n).*?(\n    </div>\n  </section>)', s, re.S)
s = s[:m.start()] + m.group(1) + items + m.group(2) + s[m.end():]
rep('<img src="fotos/zh-beso.jpg" alt="" style="object-position:50% 30%">', '<img src="fotos/f-itin.jpg" alt="" style="object-position:50% 35%">')

# ---------- ubicación ----------
rep('<p class="sub" style="margin-top:6px;color:var(--gold);font-weight:600">Houston · Montgomery, Texas</p>', '<p class="sub" style="margin-top:6px;color:var(--gold);font-weight:600">Martínez de la Torre, Veracruz</p>')
rep('<div class="card rv loc-card" style="max-width:380px;margin:24px auto 0">', '<div class="card rv loc-card" style="max-width:380px;margin:24px auto 0">\n      <img class="loc-photo" src="fotos/ceremonia.jpg" alt="Beatriz y Mario con la Biblia en la playa" loading="lazy">')
rep('<div class="card rv loc-card" style="max-width:380px;margin:14px auto 0">', '<div class="card rv loc-card" style="max-width:380px;margin:14px auto 0">\n      <img class="loc-photo" src="fotos/recepcion.jpg" alt="Manos de Beatriz y Mario con una cruz" loading="lazy">')
rep('<span class="loc-venue-lbl" data-en="Wedding Ceremony">Ceremonia Nupcial</span>', '<span class="loc-venue-lbl">Ceremonia Religiosa</span>')
rep('<strong data-en="Saturday, April 3, 2027<br>2:30 p.m.">Sábado, 3 de Abril de 2027<br>2:30 p.&nbsp;m.</strong>', '<strong>Sábado, 16 de Enero de 2027<br>4:00 p.&nbsp;m.</strong>')
rep('<h3 class="loc-venue" style="margin:6px 0 8px" data-en="MIDEA Houston<br>Church">Iglesia MIDEA<br>Houston</h3>', '<h3 class="loc-venue" style="margin:6px 0 8px">Iglesia Evangélica<br>La Casa del Alfarero</h3>')
rep('<p class="loc-addr">9118 W Bellfort Ave<br>Houston, TX 77031</p>', '<p class="loc-addr">Predio Vista Hermosa<br>Martínez de la Torre, Ver.</p>')
rx(r'https://www\.google\.com/maps/search/\?api=1&amp;query=Iglesia\+MIDEA[^"]*', 'https://maps.app.goo.gl/X9CjbW88Ks2SeA3F8')
rep('<strong data-en="Saturday, April 3, 2027<br>6:30 p.m.">Sábado, 3 de Abril de 2027<br>6:30 p.&nbsp;m.</strong>', '<strong>Sábado, 16 de Enero de 2027<br>5:30 p.&nbsp;m.</strong>')
rep('<h3 class="loc-venue" style="margin:6px 0 8px">The Luminaire<br>Venue</h3>', '<h3 class="loc-venue" style="margin:6px 0 8px">Jardín<br>Campestre</h3>')
rep('<p class="loc-addr">495 S Pine Lake Rd<br>Montgomery, TX 77356</p>', '<p class="loc-addr">Carretera Martínez de la Torre – Canoas<br>Rafael Hernández Ochoa, Villanueva, Ver.</p>')
rx(r'href="https://www\.google\.com/maps/search/\?api=1&amp;query=The\+Luminaire[^"]*"', 'href="https://maps.app.goo.gl/qaKJ5x8T2mGkXj4e6"')
rep('<span class="cal-month" data-en="April">Abril</span>', '<span class="cal-month">Enero</span>')
m = re.search(r'(<div class="cal-days">\n).*?(\n      </div>\n      <p class="cal-foot")', s, re.S)
days = ['        <span></span>'] * 5 + [('        <span class="cal-on"><i class="cal-seal"></i><b>16</b></span>' if d == 16 else f'        <span>{d}</span>') for d in range(1, 32)]
s = s[:m.start()] + m.group(1) + '\n'.join(days) + m.group(2) + s[m.end():]
rep('<p class="cal-foot" data-en="Saturday, April 3">Sábado 3 de Abril</p>', '<p class="cal-foot">Sábado 16 de Enero</p>')
rx(r'href="https://calendar\.google\.com[^"]*"', 'href="https://calendar.google.com/calendar/render?action=TEMPLATE&amp;text=Boda+Jos%C3%A9+Mario+%26+Beatriz&amp;dates=20270116T220000Z/20270117T060000Z&amp;details=Ceremonia+religiosa+4%3A00+p.+m.%3A+Iglesia+Evang%C3%A9lica+La+Casa+del+Alfarero.+Recepci%C3%B3n+5%3A30+p.+m.%3A+Jard%C3%ADn+Campestre&amp;location=Mart%C3%ADnez+de+la+Torre%2C+Veracruz"')

# ---------- Rut 1:16 entre fotos 16 y 17 (antes de vestimenta) ----------
rep('  <!-- CÓDIGO DE VESTIMENTA -->', '''  <!-- RUT 1:16 -->
  <figure class="zh-foto" aria-hidden="true"><img src="fotos/rut-1.jpg" alt="" style="object-position:50% 55%"></figure>''' +
    zvs('Donde quiera que fueres, iré yo, y donde tú vivas, viviré yo, tu pueblo será mi pueblo y tu Dios será mi Dios', 'Rut 1:16') +
    '''  <figure class="zh-foto" aria-hidden="true"><img src="fotos/rut-2.jpg" alt="" style="object-position:50% 50%"></figure>

  <!-- CÓDIGO DE VESTIMENTA -->''')

# ---------- vestimenta ----------
rep('<h2 class="zh-script zh-script-lg" data-en="Formal Attire">Etiqueta Formal</h2>', '<h2 class="zh-script zh-script-lg">Vestimenta Formal</h2>')
# la clienta pidió quitar el texto "Para acompañarnos…" y los dibujos de caballero/dama (16-dic)
rx(r'\n    <p class="zh-lead" data-en="To join us on this very special occasion.*?</p>\n    <div class="zh-dc">.*?\n    </div>\n    <div class="zh-hr" aria-hidden="true"><span class="l"></span><span class="d"></span><span class="l"></span></div>\n    <h3 class="zh-dc-res"', '\n    <h3 class="zh-dc-res"')
sw = lambda c, n, b='': f'      <div><span style="background:{c}{b}"></span><em>{n}</em></div>'
m = re.search(r'<h3 class="zh-dc-res".*?</section>', s, re.S)
s = s[:m.start()] + '\n'.join([
    '<h3 class="zh-dc-res">Tonos sugeridos</h3>', '    <div class="zh-sw">',
    sw('#000e09', 'Negro'), sw('#3e0100', 'Vino'), sw('#000250', 'Azul marino'), sw('#002500', 'Verde bosque'), '    </div>',
    '    <div class="zh-hr" aria-hidden="true"><span class="l"></span><span class="d"></span><span class="l"></span></div>',
    '    <h3 class="zh-dc-res">Tonos a evitar</h3>', '    <div class="zh-sw">',
    sw('#ffffff', 'Blanco'), sw('#fffad5', 'Marfil'), sw('#ffdfdf', 'Rosa palo'), sw('#e50031', 'Rojo'), '    </div>',
    '    <p class="zh-lead" style="margin-top:18px">Agradecemos evitar los tonos blanco, marfil, rosa palo y rojo; el blanco está reservado para la novia.</p>',
    '  </section>']) + s[m.end():]

# ---------- hospedaje ----------
rx(r'<p class="hosp-intro".*?</p>', '<p class="hosp-intro">Algunas opciones cerca de la celebración en Martínez de la Torre. Toca cada hotel para ver su ubicación o reservar.</p>')
hj = B + '_src/hoteles.json'
if os.path.exists(hj):
    H = json.load(open(hj, encoding='utf-8'))
    hs = []
    for h in H['hotels']:
        hs.append({'n': h['n'], 't': h.get('t') or 'Hotel', 'te': h.get('t') or 'Hotel', 'a': h.get('a') or 'Martínez de la Torre, Ver.',
                   'lat': h['lat'], 'lng': h['lng'], 'mi': h.get('km'), 'min': h.get('min'), 'b': h.get('b'), 'm': h.get('m'),
                   'f': [u for u in (h.get('f') or []) if u] or ['papel-ivory.jpg']})
    rx(r'var HOTELS=\[.*?\];', 'var HOTELS=' + json.dumps(hs, ensure_ascii=False) + ';')
    rx(r"var REC=\{.*?\};", "var REC={lat:%s,lng:%s,maps:'https://maps.app.goo.gl/qaKJ5x8T2mGkXj4e6'};" % (H['rec']['lat'], H['rec']['lng']))
else:
    print('AVISO: sin hoteles.json')
rep("function dist(h){return h.mi+' mi · '+h.min+' min '+T('a la recepción','to the reception');}",
    "function dist(h){return (h.mi!=null?h.mi+' km':'')+(h.min!=null?' · '+h.min+' min':'')+' a la recepción';}")
s = s.replace("+' mi'", "+' km'").replace("' mi '", "' km '")

# ---------- regalos ----------
rep('<img src="fotos/zh-45.jpg" alt="" style="object-position:50% 72%">', '<img src="fotos/f-suave.jpg" alt="" style="object-position:50% 50%">')

# ---------- fuera: video del compromiso y menú (no aplican) ----------
cut('<!-- VIDEO DEL COMPROMISO', '<!-- GALERÍA')
cut('<!-- MENÚ -->', '<!-- RSVP -->')

# ---------- galería: 26 fotos ----------
cards = ''.join(f'<div class="zc-c" data-i="{i}"><div class="zc-f"><img data-src="galeria/m{i+1:02d}.jpg" alt="Beatriz y Mario"></div><div class="zc-r" aria-hidden="true"><img data-src="galeria/m{i+1:02d}.jpg" alt=""></div></div>' for i in range(26))
rx(r'<div class="zc-tr" id="zcTr">.*?</div></div></div></div>\n', '<div class="zc-tr" id="zcTr">' + cards + '</div></div>\n')
rep('data-n="42"', 'data-n="26"')
rep('<span class="zg-n" id="zcN">1 / 42</span>', '<span class="zg-n" id="zcN">1 / 26</span>')

# ---------- álbum ----------
rep('data-fecha="2027-04-03"', 'data-fecha="2027-01-16"')

# ---------- RSVP ----------
s = s.replace('1 de marzo de 2027', '11 de enero de 2027')
rep("var RSVP_URL  = 'https://boda-zuleyma-y-horlando.vercel.app';", "var RSVP_URL  = 'https://boda-beatriz-y-mario.vercel.app';")
rep("new Date('2027-03-01T23:59:59-06:00')", "new Date('2027-01-11T23:59:59-06:00')")
rep('"base": "2027-03-01", "tz": "America/Chicago"', '"base": "2027-01-11", "tz": "America/Mexico_City"')
rep("var PLATILLOS = [{k:'pollo', es:'Pollo Mediterráneo', en:'Mediterranean Chicken'},{k:'steak', es:'Res', en:'Steak'}];", "var PLATILLOS = []; /* sin menú */")
rep("if (elec[i] === 'yes') {\n        var dl = document.createElement('p'); dl.className = 'zh-per-dl';", "if (elec[i] === 'yes' && PLATILLOS.length) {\n        var dl = document.createElement('p'); dl.className = 'zh-per-dl';")
rep("var falta = !elec[i] || (elec[i] === 'yes' && !platAsig[i]);", "var falta = !elec[i] || (elec[i] === 'yes' && PLATILLOS.length && !platAsig[i]);")
rep("enviar(si.length ? 'confirmado' : 'declino', si, si.length ? pl : undefined);", "enviar(si.length ? 'confirmado' : 'declino', si, si.length && PLATILLOS.length ? pl : undefined);")
rep("if (inputs[j].value.trim() && !savedDish[j]) {", "if (PLATILLOS.length && inputs[j].value.trim() && !savedDish[j]) {")
rep("estadoFinal === 'confirmado' ? platillosMap() : undefined", "estadoFinal === 'confirmado' && PLATILLOS.length ? platillosMap() : undefined")

# ---------- pantalla final ----------
rep('<img class="zh-final-v" src="fotos/zh-final2.jpg" alt="Zuleyma y Horlando">', '<img class="zh-final-v" src="fotos/final.jpg" alt="Beatriz abrazando a Mario con la Biblia en la espalda">')
rep('<p class="zh-final-date" data-en="Saturday, April 3, 2027">Sábado, 3 de Abril de 2027</p>', '<p class="zh-final-date">Sábado, 16 de Enero de 2027</p>')
rep('<p class="zh-final-q" data-en="&laquo;What God has joined together, let no one separate.&raquo;">&laquo;Lo que Dios ha unido, que no lo separe el hombre&raquo;.</p>',
    '<p class="zh-final-q">&laquo;Así que no son ya más dos, sino una sola carne; por tanto, lo que Dios ha unido, no lo separe el hombre&raquo;</p>')
rep('<p class="zh-final-ref" data-en="Matthew 19:6">Mateo 19:6</p>', '<p class="zh-final-ref">Mateo 19:6</p>')
rep('<p class="zh-full-foot" data-en="April 3, 2027 · Houston &amp; Montgomery, Texas">3 de Abril de 2027 · Houston y Montgomery, Texas</p>', '<p class="zh-full-foot">16 de Enero de 2027 · Martínez de la Torre, Veracruz</p>')

# ---------- sobre (placeholder en código hasta tener sobre2.jpg + vid/sobre2.mp4 de Gemini/Flow) ----------
rep("function sub(){return '<i>Zuleyma &amp; Horlando</i>';}", "function sub(){return '';}")

# ---------- música ----------
IRIS = 'https://bsjoelxktbvlavfoozhk.supabase.co/storage/v1/object/public/fotos-clientes/audio/boda-beatriz-y-mario/the-blessing.mp3'
rep('<source src="cancion-love-i-prayed.mp3" type="audio/mpeg">', f'<source src="{IRIS}" type="audio/mpeg">')
rep("var FALLBACK='https://boda-zuleyma-y-horlando.vercel.app/cancion-love-i-prayed.mp3';", f"var FALLBACK='{IRIS}';")

# ---------- destellos discretos todo el tiempo ----------
rep("  setInterval(function(){spawnGoldSpeck(c,false);},450);\n", "  setInterval(function(){spawnGoldSpeck(c,false);},450);\n  setInterval(function(){spawnGlint(c);},700);\n")
rep('function launchGoldDust(){', '''function spawnGlint(c){
  var g=document.createElement('div');g.className='glint';var sz=7+Math.random()*8;
  g.style.cssText='left:'+(Math.random()*96)+'%;top:'+(Math.random()*96)+'%;width:'+sz+'px;height:'+sz+'px;animation-duration:'+(1.8+Math.random()*1.6).toFixed(2)+'s';
  c.appendChild(g);setTimeout(function(){g.remove();},3600);
}
function launchGoldDust(){''')

# ---------- globales ----------
for a_, b_ in [('Zuleyma &amp; Horlando', 'José Mario &amp; Beatriz'), ('Zuleyma & Horlando', 'José Mario & Beatriz'), ('Zuleyma y Horlando', 'José Mario y Beatriz'), ('boda-zuleyma-y-horlando', 'boda-beatriz-y-mario'), ('zuleymahorlando', 'beatrizmario'), ('Z &amp; H', 'M &amp; B'), ('Z&amp;H', 'M&amp;B'),
               ('Zuleyma', 'Beatriz'), ('Horlando', 'Mario')]:
    s = s.replace(a_, b_)

css = '''
/* === Beatriz & Mario === */
.zh-cruz{display:inline-block;width:.5em;height:.75em;vertical-align:-.04em;margin-left:.22em;opacity:.85}
.zh-nm{font-size:clamp(46px,13.5vw,58px)!important}
.zh-lazo-y{margin:2px 0!important;opacity:.7}
.zh-vfoto{position:relative;height:min(158vw,700px);overflow:hidden;background:#13221a;-webkit-mask-image:linear-gradient(transparent,#000 8%,#000 96%,transparent);mask-image:linear-gradient(transparent,#000 8%,#000 96%,transparent)}
.zh-vfoto img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 82%}
.zh-vfoto::before{content:'';position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(8,16,22,.78) 0,rgba(8,16,22,.62) 34%,rgba(8,16,22,.08) 56%,transparent 70%)}
.zh-vfoto-tx{position:absolute;z-index:2;left:0;right:0;top:0;padding:13% 8% 0;text-align:center;color:#fbf3e2}
.zh-vfoto-q{font-family:'Cormorant Garamond',serif;font-style:italic;font-weight:600;font-size:clamp(17px,4.9vw,21px);line-height:1.32;margin:0 auto;max-width:330px;text-shadow:0 1px 8px rgba(0,0,0,.55)}
.zh-vfoto-ref{display:flex;align-items:center;justify-content:center;gap:12px;margin:14px 0 0;font-family:'Cormorant Garamond',serif;font-weight:700;font-size:13px;letter-spacing:.3em;text-transform:uppercase;color:#f1dfae;padding-left:.3em;text-shadow:0 1px 6px rgba(0,0,0,.6)}
.zh-vfoto-ref .l{flex:0 0 30px;height:1px;background:#e6cf8f;opacity:.8}
.loc-card .loc-photo{max-height:240px}
.glint{position:absolute;pointer-events:none;opacity:0;background:radial-gradient(circle,#fffaf0 0 14%,transparent 18%),linear-gradient(0deg,transparent 46%,rgba(243,223,168,.95) 50%,transparent 54%),linear-gradient(90deg,transparent 46%,rgba(243,223,168,.95) 50%,transparent 54%);filter:drop-shadow(0 0 3px rgba(212,175,55,.75));animation:glint 2.4s ease-in-out forwards}
@keyframes glint{0%{opacity:0;transform:scale(.2) rotate(0)}45%{opacity:.85;transform:scale(1) rotate(45deg)}100%{opacity:0;transform:scale(.3) rotate(90deg)}}
@media (prefers-reduced-motion:reduce){.glint{display:none}}
</style>'''
i = s.rfind('</style>', 0, s.find('</head>')); s = s[:i] + css + s[i + 8:]

# ── Panel ETERNA (X pases), 16-dic: el RSVP de Zuleyma venía del panel Celestial ──
s = re.sub(r"var PANEL_API\s*=\s*'https://panel-invitados-qr\.vercel\.app/api/confirmar';[^\n]*",
           "var PANEL_API = 'https://panel-invitados.vercel.app/api/confirmar'; // panel Eterna (X pases)", s)
s = s.replace('/* ── RSVP · panel Celestial ─', '/* ── RSVP · panel Eterna ─')
s = re.sub(r'→ panel-invitados-qr\.vercel\.app/subir/[a-z-]+ \(panel Celestial\)', '→ panel-invitados.vercel.app/subir/boda-beatriz-y-mario (panel Eterna)', s)
# Mensaje para los novios y QR de acceso son del panel Celestial: el Eterna no los guarda
s, n1 = re.subn(r'\s*<div class="cel-msg" id="celMsgWrap">.*?</div>', '', s, count=1, flags=re.S)
s = s.replace('<div class="mqr" id="mqrSec" style="display:none">', '<div class="mqr" style="display:none">')
# La fecha límite viva la manda el panel Celestial; en Eterna queda fija en el texto
s, n2 = re.subn(r'<script>window\.ELY_LIMITE=.*?</script>\s*<script>\s*/\* ELYSIUM FECHA L.MITE v1.*?</script>', '', s, count=1, flags=re.S)
assert n1 == 1 and n2 == 1 and 'panel-invitados-qr' not in s, (n1, n2)
open(B + 'index.html', 'w', encoding='utf-8').write(s)
print('OK')
