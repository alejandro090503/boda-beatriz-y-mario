import re, sys
from PIL import Image, ImageOps
B = 'C:/Users/aleja/boda-beatriz-y-mario/'
O = B + '_src/orig/'

# ---------- fotos ----------
def save(n, out, side):
    im = ImageOps.exif_transpose(Image.open(O + f'{n:02d}.jpg')).convert('RGB')
    im.thumbnail((side, side), Image.LANCZOS)
    im.save(B + out, quality=80, optimize=True, progressive=True)
save(10, 'portada.jpg', 1600); save(1, 'foto-band1.jpg', 1400); save(12, 'foto-band2.jpg', 1400)
save(25, 'ceremonia.jpg', 1100); save(26, 'recepcion.jpg', 1100)
save(16, 'rut-1.jpg', 1200); save(17, 'rut-2.jpg', 1200); save(3, 'mateo.jpg', 1200)
for i, n in enumerate([2, 4, 7, 9, 11, 13, 20, 22], 1):
    save(n, f'g{i:02d}.jpg', 800)
# og desde el sobre (provisional hasta tener el sobre definitivo)
im = Image.open(B + 'sobre.jpg').convert('RGB'); w, h = im.size
t = 630 / 1200; ch = int(w * t)
if ch <= h: im = im.crop((0, (h - ch) // 2, w, (h - ch) // 2 + ch))
im.resize((1200, 630), Image.LANCZOS).save(B + 'og-image.jpg', quality=82)

s = open(B + 'index.html', encoding='utf-8').read()

def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit(f'[{n}] {old[:70]}')
    s = s.replace(old, new)

def rx(pat, new, flags=re.S):
    global s
    s2, n = re.subn(pat, new, s, count=1, flags=flags)
    if n != 1: sys.exit('RX ' + pat[:70])
    s = s2

def lines_between(start_pat, end_pat, new, keep_end=True):
    """reemplaza desde la línea que contiene start_pat hasta antes (o incluyendo) la línea con end_pat"""
    global s
    L = s.split('\n')
    a = next(i for i, l in enumerate(L) if start_pat in l)
    b = next(i for i in range(a + 1, len(L)) if end_pat in L[i])
    L[a:b if keep_end else b + 1] = new.split('\n')
    s = '\n'.join(L)

# ---------- head / globales ----------
rep('Nelly &amp; Anyelo · 31·X·MMXXVI', 'Beatriz &amp; Mario · 16·I·MMXXVII')
rep('Nelly &amp; Anyelo · XXXI · X · MMXXVI', 'Beatriz &amp; Mario · XVI · I · MMXXVII')
s = s.replace('boda-nelly-y-anyelo', 'boda-beatriz-y-mario')
s = s.replace('Nelly y Anyelo', 'Beatriz y Mario').replace('Nelly &amp; Anyelo', 'Beatriz &amp; Mario').replace('Nelly & Anyelo', 'Beatriz & Mario')
s = s.replace('Monterrey 2026', 'Martínez de la Torre 2027')
s = s.replace('#9e7d50', '#a2711f').replace('rgba(158,125,80', 'rgba(162,113,31').replace('#bba180', '#c9a66b')

# tokens
rx(r':root\{.*?\n\}', ''':root{
  --bg:#fbf8f2;
  --surface:#f5ecdc;
  --card:#fffdf8;
  --accent:#c9a66b;
  --dark:#1c150b;
  --text:#2a2115;
  --gold:#996515;
  --gold-light:#F7E7CE;
  --blush:#fbf8f2;
  --border:rgba(153,101,21,.35);
  --border-light:rgba(153,101,21,.18);
  --soft:linear-gradient(180deg,var(--bg) 0%,var(--surface) 15%,var(--surface) 85%,var(--bg) 100%);
  --gold-grad:linear-gradient(135deg,#7a5010 0%,#B8862B 26%,#F3DFA8 50%,#B8862B 74%,#7a5010 100%);
}''')

# ---------- sobre ----------
rep('background:#f1f0ea;overflow:hidden;cursor:pointer', 'background:#f6f1e7;overflow:hidden;cursor:pointer')
rep('<img id="envImage" src="sobre.png" alt="Sobre de invitación Beatriz y Mario">', '<img id="envImage" src="sobre.jpg" alt="Sobre de invitación Beatriz y Mario con perlas y sello de lacre">')
rep('poster="sobre.png"', 'poster="sobre.jpg"')
rep('envVideo.currentTime>=5){finish();}', 'envVideo.currentTime>=(envVideo.duration||8)-1.4){finish();}')
rep('setTimeout(finish,6500);', 'setTimeout(finish,9800);')

# ---------- hero ----------
rep('<span class="hero-tag rv">Monterrey, Nuevo León</span>', '<span class="hero-tag rv">Martínez de la Torre, Veracruz</span>')
rep('<span class="hero-bride rv">Nelly</span>', '<span class="hero-bride rv">Beatriz</span>')
rep('<span class="hero-groom rv">Anyelo</span>', '<span class="hero-groom rv">Mario</span>')
rep('Sábado<br>31 de Octubre · 2026', 'Sábado<br>16 de Enero · 2027')
rep("url('portada.jpg') center 42%/cover", "url('portada.jpg') 46% 50%/cover")

# ---------- intro (portada 12: versículo al inicio) ----------
rep('<span class="eyebrow stagger-child">Con la bendición de Dios</span>',
    '''<div class="invite-verse stagger-child" style="margin-top:6px">
      <p class="invite-verse-rut">Mejor son dos que uno porque si uno cae el otro lo levanta y cordón de tres dobleces no se rompe pronto</p>
      <p class="invite-verse-end" style="margin-top:12px;font-style:italic;font-size:14px;letter-spacing:.06em;color:var(--gold)">— Eclesiastés 4:9-12</p>
    </div>
    <p class="pacto stagger-child">Dios, tú y yo, en un solo pacto de amor</p>''')
rep('<h1 class="heading intro-names stagger-child" style="margin-top:30px">Nelly F. Olvera Elizondo</h1>',
    '<h1 class="heading intro-names stagger-child" style="margin-top:30px">Beatriz Nicolás Méndez</h1>')
rep('<p class="heading intro-names stagger-child">Anyelo E. González Velázquez</p>',
    '<p class="heading intro-names stagger-child">José Mario Paulino Hernández</p>')
rep('Sábado<br>31 de Octubre de 2026', 'Sábado<br>16 de Enero de 2027')
rx(r'\s*<div class="invite-verse stagger-child" style="margin-top:30px">.*?Eclesiastés 3, 1</p>\s*</div>', '')

# ---------- countdown ----------
rep("new Date('2026-10-31T19:00:00-06:00')", "new Date('2027-01-16T16:00:00-06:00')")
s = s.replace('31 oct 2026 19:00 CST', '16 ene 2027 16:00 CST')

# ---------- familias ----------
qepd = re.search(r'<svg viewBox="0 0 10 14".*?</svg>', s, re.S).group(0)
rep('<span class="eyebrow">Con la bendición de</span>\n    <h2 class="heading-sm">Nuestras Familias</h2>',
    '<span class="eyebrow">Con la bendición de Dios</span>\n    <h2 class="heading-sm">y nuestros padres</h2>')
lines_between('<div class="fam-2col rv"', '<!-- UBICACIÓN -->', f'''    <div class="fam-2col rv" style="margin-top:28px">
      <div class="fam-col">
        <span class="fam-role-lbl">Padres de la Novia</span>
        <span class="fam-name">Jorge<br>Nicolás Alonso</span>
        <div class="fam-and"><div class="fam-and-line"></div><span class="fam-and-txt">y</span><div class="fam-and-line"></div></div>
        <span class="fam-name">Alma Yuriria<br>Méndez Jerónimo</span>
      </div>
      <div class="fam-divider"></div>
      <div class="fam-col">
        <span class="fam-role-lbl">Padres del Novio</span>
        <span class="fam-name">Alvaro<br>Paulino Perez</span>
        <div class="fam-and"><div class="fam-and-line"></div><span class="fam-and-txt">y</span><div class="fam-and-line"></div></div>
        <span class="fam-name">Rosa<br>Hernández Malpica {qepd}</span>
      </div>
    </div>
    <p class="fam-msg rv">Su amor, sus enseñanzas y sus oraciones forman parte de nuestra historia</p>
  </section>

  <!-- CEREMONIA: PASTORES -->
  <section class="sec rv pacto-sec" style="text-align:center;overflow:hidden">
    <span class="eyebrow">Ceremonia Religiosa</span>
    <div class="orn" style="margin-top:14px"><div class="orn-line"></div><div class="orn-diamond-sm"></div><div class="orn-diamond"></div><div class="orn-diamond-sm"></div><div class="orn-line"></div></div>
    <p class="pastor-intro rv">El sagrado lazo matrimonial bajo la bendición de Dios tendremos el inmenso honor de ser enlazados en matrimonio por nuestros pastores:</p>
    <p class="pastor-name rv">Máximo Ticante Bernabé</p>
    <span class="pastor-amp rv">&amp;</span>
    <p class="pastor-name rv">Beatriz Franco Maza</p>
    <p class="pastor-close rv">Unidos en amor y fe bajo el propósito eterno de Dios</p>
  </section>
''')

# ---------- ubicación ----------
rep('<p class="sub" style="margin-top:6px;color:var(--gold);font-weight:600">Monterrey, Nuevo León</p>',
    '<p class="sub" style="margin-top:6px;color:var(--gold);font-weight:600">Martínez de la Torre, Veracruz</p>')
rep('<img class="loc-photo" src="iglesia.jpg" alt="Parroquia del Sagrado Corazón de Jesús" loading="lazy" style="object-position:center 35%">',
    '<img class="loc-photo" src="ceremonia.jpg" alt="Beatriz y Mario con la Biblia en la playa" loading="lazy" style="object-position:center 60%">')
rep('<div class="loc-txt"><strong>7:00 p.m.</strong></div>', '<div class="loc-txt"><strong>4:00 p.m.</strong></div>')
rep('Parroquia del Sagrado<br>Corazón de Jesús</h3>', 'Iglesia Evangélica<br>La Casa del Alfarero</h3>')
rep('5 de Mayo, Centro<br>Monterrey, Nuevo León', 'Predio Vista Hermosa<br>Martínez de la Torre, Veracruz')
rep('https://maps.app.goo.gl/S3BAoWLaT9ABvxe97', 'https://maps.app.goo.gl/X9CjbW88Ks2SeA3F8')
rep('<img class="loc-photo" src="salon.jpg" alt="RIVA Salón &amp; Jardín" loading="lazy">',
    '<img class="loc-photo" src="recepcion.jpg" alt="Manos de Beatriz y Mario con una cruz" loading="lazy" style="object-position:center 50%">')
rep('<span class="loc-venue-lbl">Ceremonia Civil &amp; Recepción</span>', '<span class="loc-venue-lbl">Recepción</span>')
rep('<h3 class="loc-venue" style="margin:8px 0 8px">RIVA Salón &amp; Jardín</h3>', '<h3 class="loc-venue" style="margin:8px 0 8px">Jardín Campestre</h3>')
rep('Carretera Nacional, Los Cristales<br>Santiago, Nuevo León', 'Carretera Martínez de la Torre – Canoas<br>Rafael Hernández Ochoa, Villanueva, Ver.')
lines_between('<div class="loc-row" style="margin-top:14px;border-top', 'https://maps.app.goo.gl/3rPFwYBU3mX7kQYp7',
    '''      <div class="loc-row" style="margin-top:14px;border-top:1px solid var(--border-light);padding-top:14px;border-bottom:none">
        <svg class="loc-icon" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
        <div class="loc-txt"><strong>5:30 p.m.</strong></div>
      </div>''')
rep('https://maps.app.goo.gl/3rPFwYBU3mX7kQYp7', 'https://maps.app.goo.gl/qaKJ5x8T2mGkXj4e6')
rx(r'href="https://calendar\.google\.com[^"]*"',
   'href="https://calendar.google.com/calendar/render?action=TEMPLATE&amp;text=Boda+Beatriz+%26+Mario&amp;dates=20270116T220000Z/20270117T060000Z&amp;details=Ceremonia+religiosa+4%3A00+p.m.+Iglesia+Evang%C3%A9lica+La+Casa+del+Alfarero.+Recepci%C3%B3n+5%3A30+p.m.+Jard%C3%ADn+Campestre&amp;location=Mart%C3%ADnez+de+la+Torre%2C+Veracruz"')

# ---------- itinerario ----------
it = [('4:00 p.m.', 'Ceremonia Religiosa'), ('5:30 p.m.', 'Recepción en salón'), ('6:00 p.m.', 'Entrada de novios'),
      ('7:00 p.m.', 'Cena'), ('8:00 p.m.', 'Corte de pastel'), ('9:00 p.m.', 'Brindis'), ('9:00 p.m.', 'Actividades'), ('10:00 p.m.', 'Vals')]
items = '\n'.join(f'      <div class="itin-item rv"><div class="itin-dot{" alt" if i % 2 else ""}"></div><div class="itin-time">{t}</div><div class="itin-ev">{e}</div></div>' for i, (t, e) in enumerate(it))
rx(r'(<div class="itin-list">\n).*?(\n    </div>\n  </section>)', r'\g<1>' + items.replace('\\', '\\\\') + r'\g<2>')

# ---------- Rut 1:16 con fotos 16 y 17 (antes de vestimenta) ----------
rep('  <!-- DRESS CODE -->', '''  <!-- RUT 1:16 -->
  <section class="sec rv verse-photos" style="text-align:center;overflow:hidden">
    <figure class="vp-photo rv"><img src="rut-1.jpg" alt="Beatriz y Mario en el bosque" loading="lazy"></figure>
    <div class="invite-verse rv">
      <p class="invite-verse-rut">Donde quiera que fueres, iré yo, y donde tú vivas, viviré yo, tu pueblo será mi pueblo y tu Dios será mi Dios.</p>
      <p class="invite-verse-end" style="margin-top:12px;font-style:italic;font-size:14px;letter-spacing:.06em;color:var(--gold)">— Rut 1:16</p>
    </div>
    <figure class="vp-photo rv" style="margin-top:34px"><img src="rut-2.jpg" alt="Beatriz y Mario tomados de la mano con la cruz en medio" loading="lazy"></figure>
  </section>

  <!-- DRESS CODE -->''')

# ---------- vestimenta ----------
rep('<h2 class="heading-sm">Etiqueta</h2>', '<h2 class="heading-sm">Formal</h2>')
rep('alt="Caballero de etiqueta — traje formal negro"', 'alt="Caballero con traje formal"')
rep('<span class="dc-fig-sub">Esmoquin o traje</span>', '<span class="dc-fig-sub">Traje formal</span>')
rep('<span class="dc-fig-sub">Vestido largo de gala</span>', '<span class="dc-fig-sub">Vestido formal</span>')
sw = lambda c, n: f'<div class="dc-avoid-sw"><div class="dc-avoid-circle" style="background:{c}"></div><span class="dc-avoid-name">{n}</span></div>'
lines_between('<div class="dc-suggest-wrap', '<div class="dc-avoid-wrap rv">', f'''    <div class="dc-suggest-wrap rv" style="max-width:340px;margin:28px auto 0;text-align:center">
      <span class="dc-avoid-lbl" style="margin-bottom:14px">Tonos <strong style="color:var(--gold)">sugeridos</strong></span>
      <div class="dc-avoid-row" style="gap:14px;margin-bottom:0">
        {sw('#000e09','Negro')}
        {sw('#3e0100','Vino')}
        {sw('#000250','Azul marino')}
        {sw('#002500','Verde bosque')}
      </div>
    </div>
''')
swx = lambda c, n, ex='': f'<div class="dc-avoid-sw"><div class="dc-avoid-circle x" style="background:{c}{ex}"></div><span class="dc-avoid-name">{n}</span></div>'
rx(r'(<div class="dc-avoid-row">\n).*?(\n      </div>\n      <p class="dc-avoid-msg">)',
   r'\g<1>        ' + '\n        '.join([swx('#ffffff', 'Blanco', ';border:1px solid #ddd'), swx('#fffad5', 'Marfil'), swx('#ffdfdf', 'Rosa palo'), swx('#e50031', 'Rojo')]) + r'\g<2>')

# ---------- hospedaje ----------
def hotel(n, link, q):
    from urllib.parse import quote_plus
    return f'''    <div class="card rv hotel-card">
      <span class="loc-venue-lbl">Hospedaje sugerido</span>
      <h3 class="loc-venue" style="margin:8px 0 14px">{n}</h3>
      <div class="hotel-btns">
        <a href="{link}" target="_blank" rel="noopener" class="btn-map">Ver hotel</a>
        <a href="https://www.google.com/maps/search/?api=1&amp;query={quote_plus(q)}" target="_blank" rel="noopener" class="btn-map">Ubicación</a>
      </div>
    </div>'''
rep('  <!-- GALERÍA -->', f'''  <!-- HOSPEDAJE -->
  <section class="sec rv" style="text-align:center">
    <span class="eyebrow">Para tu descanso</span>
    <h2 class="heading-sm">Hospedaje</h2>
    <div class="orn" style="margin-top:14px"><div class="orn-line"></div><div class="orn-diamond-sm"></div><div class="orn-diamond"></div><div class="orn-diamond-sm"></div><div class="orn-line"></div></div>
    <p class="gift-msg rv" style="margin:18px auto 0;max-width:320px">Si nos acompañas desde fuera, estos hoteles quedan cerca de la celebración.</p>
{hotel('Hotel Aqua', 'https://share.google/UmWX3ohq4p2OZmOti', 'Hotel Aqua Spa & Resort, Martínez de la Torre, Veracruz')}
{hotel('Hotel D’lux', 'https://share.google/P675ZrjvKd1wz0xW6', "Hotel D'Lux Martínez de la Torre, Veracruz")}
{hotel('Hotel Vicans', 'https://share.google/qRn0zuhtkq0uEry72', 'Hotel Vicans, Martínez de la Torre, Veracruz')}
  </section>

  <!-- GALERÍA -->''')

# ---------- regalos ----------
rep('N &amp; A</text>', 'M &amp; B</text>')
rep('<p class="gift-envelope-txt">Muchas gracias por tu generosidad y amor.</p>',
    '<p class="gift-envelope-txt"><strong style="display:block;font-family:\'Italiana\',serif;font-weight:400;letter-spacing:.22em;text-transform:uppercase;font-size:13px;color:var(--gold);margin-bottom:8px">Lluvia de sobres</strong>Tu presencia es nuestro mejor regalo. Si deseas obsequiarnos algo más, el día de la boda tendremos una caja para la tradicional lluvia de sobres.</p>')

# ---------- RSVP ----------
rx(r"WA_NUM\s*=\s*'[^']*'", "WA_NUM='522228666815'")
rep('Por favor, confírmanos tu asistencia.</p>', 'Por favor, confírmanos tu asistencia<br>antes del <strong>11 de enero de 2027</strong>.</p>')

# ---------- Mateo 19:6 + foto 3 al final ----------
rep('  <!-- FOOTER -->', '''  <!-- MATEO 19:6 -->
  <section class="sec rv verse-photos" style="text-align:center;overflow:hidden">
    <div class="invite-verse rv" style="margin-top:10px">
      <p class="invite-verse-rut">Así que no son ya más dos, sino una sola carne; por tanto, lo que Dios ha unido, no lo separe el hombre.</p>
      <p class="invite-verse-end" style="margin-top:12px;font-style:italic;font-size:14px;letter-spacing:.06em;color:var(--gold)">— Mateo 19:6</p>
    </div>
    <figure class="vp-photo rv" style="margin-top:34px"><img src="mateo.jpg" alt="Beatriz abrazando a Mario con la Biblia en la espalda" loading="lazy" style="object-position:center 40%"></figure>
  </section>

  <!-- FOOTER -->''')

# ---------- footer / vinilo ----------
rx(r'<span class="fi-letter">N</span>', '<span class="fi-letter">M</span>')
rx(r'<span class="fi-letter">A</span>', '<span class="fi-letter">B</span>')
rep('31 · Octubre · 2026', '16 · Enero · 2027')
rep('N&amp;A<small>2026</small>', 'M&amp;B<small>2027</small>')

# ---------- destellos discretos (lluvia de brillitos) ----------
rx(r"var golds=\[[^\]]*\];", "var golds=['rgba(247,231,206,','rgba(212,175,55,','rgba(184,134,43,'];")
rep("setInterval(function(){spawnGoldSpeck(c,false);},450);",
    "setInterval(function(){spawnGoldSpeck(c,false);},380);\n  for(var j=0;j<5;j++)setTimeout(function(){spawnGlint(c);},j*300);\n  setInterval(function(){spawnGlint(c);},620);")
rep('function launchGoldDust(){', '''function spawnGlint(c){
  var g=document.createElement('div');g.className='glint';
  var sz=7+Math.random()*9;
  g.style.cssText='left:'+(Math.random()*96)+'%;top:'+(Math.random()*96)+'%;width:'+sz+'px;height:'+sz+'px;animation-duration:'+(1.8+Math.random()*1.6).toFixed(2)+'s';
  c.appendChild(g);setTimeout(function(){g.remove();},3600);
}
function launchGoldDust(){''')

# ---------- galería: giro lento cuando nadie la toca ----------
rep("cards.forEach(function(card,i){card.style.transform='rotateY('+(360/n*i)+'deg) translateZ('+radius+'px)';});",
    "cards.forEach(function(card,i){card.style.transform='rotateY('+(360/n*i)+'deg) translateZ('+radius+'px)';});\n    (function drift(){if(!isDrag&&Math.abs(vel)<0.05)setRot(rot-0.14);requestAnimationFrame(drift);})();")

# ---------- CSS nuevo ----------
css = '''
/* === Beatriz & Mario === */
.hero-bride,.hero-groom{font-family:'Cormorant Garamond',serif;font-weight:500;font-style:normal;font-size:clamp(52px,15.5vw,74px);letter-spacing:.03em;line-height:1.02}
.intro-names{font-family:'Cormorant Garamond',serif!important;font-weight:500;font-size:clamp(27px,7.6vw,34px)!important;letter-spacing:.04em;line-height:1.25!important}
.pacto{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:clamp(17px,4.6vw,20px);color:var(--gold);letter-spacing:.04em;margin:22px auto 0;max-width:300px;line-height:1.5}
.fam-msg{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:clamp(16px,4.3vw,18px);line-height:1.7;color:var(--text);max-width:310px;margin:30px auto 0;opacity:.9}
.pastor-intro{font-family:'Cormorant Garamond',serif;font-size:clamp(16px,4.3vw,18px);line-height:1.8;color:var(--text);max-width:330px;margin:24px auto 0}
.pastor-name{font-family:'Cormorant Garamond',serif;font-weight:600;font-size:clamp(23px,6.4vw,28px);letter-spacing:.03em;color:var(--dark);margin-top:18px;line-height:1.25}
.pastor-amp{display:block;font-family:'Italiana',serif;font-size:24px;color:var(--gold);margin-top:6px}
.pastor-amp+.pastor-name{margin-top:4px}
.pastor-close{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:clamp(16px,4.4vw,19px);color:var(--gold);max-width:300px;margin:26px auto 0;line-height:1.6}
.vp-photo{max-width:340px;margin:0 auto;border-radius:4px;overflow:hidden;border:1px solid var(--border-light);box-shadow:0 14px 40px rgba(60,40,10,.16)}
.vp-photo img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block}
.verse-photos .invite-verse{margin-top:34px}
.hotel-card{max-width:380px;margin:16px auto 0}
.hotel-btns{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}
.env-tap{font-family:'Cormorant Garamond',serif;font-size:12px;font-weight:500;letter-spacing:5px;color:#8a6420;padding:0;bottom:52px;white-space:nowrap}
.env-tap::before{display:none}
.env-tap::after{content:'';display:block;width:32px;height:1px;background:linear-gradient(90deg,transparent,rgba(153,101,21,.75),transparent);margin:10px auto 0;animation:hintPulse 2.2s ease-in-out infinite}
@keyframes hintPulse{0%,100%{opacity:.4;width:32px}50%{opacity:1;width:54px}}
.glint{position:absolute;pointer-events:none;opacity:0;background:radial-gradient(circle,#fffaf0 0 14%,transparent 18%),linear-gradient(0deg,transparent 46%,rgba(243,223,168,.95) 50%,transparent 54%),linear-gradient(90deg,transparent 46%,rgba(243,223,168,.95) 50%,transparent 54%);filter:drop-shadow(0 0 3px rgba(212,175,55,.75));animation:glint 2.4s ease-in-out forwards}
@keyframes glint{0%{opacity:0;transform:scale(.2) rotate(0)}45%{opacity:.85;transform:scale(1) rotate(45deg)}100%{opacity:0;transform:scale(.3) rotate(90deg)}}
@media (prefers-reduced-motion:reduce){.glint{display:none}}
</style>'''
idx = s.rfind('</style>', 0, s.find('</head>'))
s = s[:idx] + css + s[idx + 8:]

open(B + 'index.html', 'w', encoding='utf-8').write(s)
print('OK')
