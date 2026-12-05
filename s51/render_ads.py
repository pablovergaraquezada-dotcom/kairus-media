# Kairus · anuncios corregidos (05-12-2026)
# Mesa Kairus y Pack bingo. Estilo s48–s50: Inter Display, minúscula, acento #FF3EA5, logo de plantilla-cartelera.
# Sin número de teléfono en la imagen: el botón del anuncio abre el WhatsApp de Kairus.
import base64, io, pathlib
from PIL import Image, ImageEnhance
from playwright.sync_api import sync_playwright

KM = pathlib.Path('/home/claude/media/repo')
HB = pathlib.Path('/home/claude/mesaly-gestion/marketing/kairus/fotos')
FR = pathlib.Path('/home/claude/frames')
OUT = pathlib.Path('/home/claude/ads/out'); OUT.mkdir(exist_ok=True)
PINK = '#FF3EA5'; INK = '#0B0A0D'; CREAM = '#F6F1EA'

def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()
def uri(im, q=93):
    b = io.BytesIO(); im.convert('RGB').save(b, 'JPEG', quality=q)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
LOGO = 'data:image/png;base64,' + b64(KM / 'eventos/plantilla-cartelera/logo.png')

def fit(im, w, h, cx=.5, cy=.5, zoom=1.0):
    s = max(w / im.width, h / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = min(max(round(im.width * cx - w / 2), 0), im.width - w)
    y = min(max(round(im.height * cy - h / 2), 0), im.height - h)
    return im.crop((x, y, x + w, y + h))

def grade(im, sat=1.06, con=1.08, bri=1.0):
    im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Contrast(im).enhance(con)
    return ImageEnhance.Brightness(im).enhance(bri)

CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
body{{overflow:hidden;background:{INK};font-family:'Inter Display';position:relative;-webkit-font-smoothing:antialiased;color:{CREAM}}}
.abs{{position:absolute}}
.k{{font-weight:700;letter-spacing:.16em;text-transform:uppercase;font-size:26px;color:{PINK}}}
.t{{font-weight:700;letter-spacing:-.04em;line-height:.93}}
.s{{font-weight:500;font-size:36px;line-height:1.3;opacity:.92}}
.offer{{display:flex;align-items:flex-end;justify-content:space-between;gap:28px;border-top:2px solid rgba(246,241,234,.28);padding-top:26px}}
.oi{{font-weight:600;font-size:32px;line-height:1.28}}
.op{{font-weight:700;font-size:96px;letter-spacing:-.04em;line-height:.85;color:{PINK};white-space:nowrap}}
.btn{{display:inline-block;background:{PINK};color:{INK};font-weight:700;letter-spacing:.12em;text-transform:uppercase;font-size:25px;padding:22px 30px}}
.tag{{display:inline-block;border:2px solid rgba(246,241,234,.6);font-weight:700;letter-spacing:.12em;text-transform:uppercase;font-size:22px;padding:16px 20px}}
.foot{{font-weight:600;letter-spacing:.2em;text-transform:uppercase;font-size:20px;opacity:.72}}
"""
def page(w, h, body):
    return f"<!doctype html><html><head><meta charset=utf-8><style>{CSS} body{{width:{w}px;height:{h}px}}</style></head><body>{body}</body></html>"

P = {}

# ---------- Mesa Kairus (vie y sáb) ----------
mesa_src = Image.open(HB / 'happy/foto-08477.jpg').convert('RGB')
def mesa(w, h):
    story = h > 1500
    im = grade(fit(mesa_src, w, h, .5, .40 if story else .36, 1.0))
    top = 96 if story else 60
    return page(w, h, f"""
<img class=abs src="{uri(im)}" style="inset:0">
<div class=abs style="inset:0;background:linear-gradient(180deg,rgba(11,10,13,.72) 0,rgba(11,10,13,0) {18 if story else 20}%,rgba(11,10,13,0) {44 if story else 38}%,rgba(11,10,13,.9) {64 if story else 62}%,{INK} {78 if story else 80}%)"></div>
<img class=abs src="{LOGO}" style="left:64px;top:{top}px;width:190px">
<div class="k abs" style="right:64px;top:{top+18}px">viernes y sábado</div>
<div class=abs style="left:64px;right:64px;bottom:{150 if story else 80}px">
 <div class=t style="font-size:{150 if story else 134}px">te reservamos<br>la mesa.</div>
 <div class=s style="margin:26px 0 40px">llegas con tu grupo y está todo listo.</div>
 <div class=offer><div class=oi>tabla kairus para compartir<br>+ 6 schop heineken</div><div class=op>$44.990</div></div>
 <div style="margin-top:40px;display:flex;align-items:center;justify-content:space-between"><span class=btn>reserva por whatsapp</span><span class=foot>los robles 3668 · coronel</span></div>
</div>""")
P['ad_mesa_feed'] = (1080, 1350, mesa(1080, 1350))
P['ad_mesa_historia'] = (1080, 1920, mesa(1080, 1920))

# ---------- Pack bingo (jueves) ----------
# Cuadro real del bingo en Kairus (video s50, dos cartones en la mesa). Se recorta arriba del botón del video.
bf = Image.open(FR / 'c_1.6.png').convert('RGB')  # cartón real sobre la mesa de Kairus, cuadro limpio (sin texto) del video s50
def bingo(w, h):
    story = h > 1500
    im = grade(fit(bf, w, h, .5, .42 if story else .36), sat=1.05, con=1.08, bri=.95)
    top = 96 if story else 60
    return page(w, h, f"""
<img class=abs src="{uri(im)}" style="inset:0">
<div class=abs style="inset:0;background:linear-gradient(180deg,rgba(11,10,13,.85) 0,rgba(11,10,13,.25) {16 if story else 18}%,rgba(11,10,13,0) 30%,rgba(11,10,13,0) {44 if story else 36}%,rgba(11,10,13,.9) {62 if story else 58}%,{INK} {76 if story else 78}%)"></div>
<img class=abs src="{LOGO}" style="left:64px;top:{top}px;width:190px">
<div class="k abs" style="right:64px;top:{top+18}px">jueves · 21:00</div>
<div class=abs style="left:64px;right:64px;bottom:{150 if story else 80}px">
 <div class=t style="font-size:{160 if story else 142}px">los jueves<br>hay bingo.</div>
 <div class=s style="margin:24px 0 36px">y cuando termina, karaoke hasta el cierre.</div>
 <div class=offer><div class=oi>pack bingo<br>4 schop heineken + papas cheddar</div><div class=op>$19.990</div></div>
 <div style="margin-top:36px;display:flex;align-items:center;justify-content:space-between;gap:20px"><span class=btn>reserva tu mesa</span><span class=tag>cartón $1.000 por juego</span></div>
</div>""")
P['ad_bingo_feed'] = (1080, 1350, bingo(1080, 1350))
P['ad_bingo_historia'] = (1080, 1920, bingo(1080, 1920))

# ---------- Juntas v2 (sala llena, foto de Francisca) ----------
def juntas(w, h):
    src = Image.open('/home/claude/ads/sala_llena.jpg').convert('RGB')
    story = h > 1500
    im = grade(fit(src, w, h, .5, .55, 1.0), sat=1.04, con=1.06)
    top = 96 if story else 60
    return page(w, h, f"""
<img class=abs src="{uri(im)}" style="inset:0">
<div class=abs style="inset:0;background:linear-gradient(180deg,rgba(11,10,13,.82) 0,rgba(11,10,13,.45) {22 if story else 24}%,rgba(11,10,13,0) {38 if story else 36}%,rgba(11,10,13,0) {48 if story else 44}%,rgba(11,10,13,.9) {64 if story else 62}%,{INK} {78 if story else 80}%)"></div>
<img class=abs src="{LOGO}" style="left:64px;top:{top}px;width:190px">
<div class="k abs" style="right:64px;top:{top+18}px">diciembre · 2° piso</div>
<div class=abs style="left:64px;right:64px;bottom:{150 if story else 80}px">
 <div class=t style="font-size:{140 if story else 124}px">la junta de<br>fin de año, acá.</div>
 <div class=s style="margin:26px 0 38px">el 2° piso para tu grupo, desde 25 personas.</div>
 <div class=offer><div class=oi>parrillada para compartir, schop<br>o trago, bebida y karaoke</div><div class=op>$20.000</div></div>
 <div style="margin-top:36px;display:flex;align-items:center;justify-content:space-between"><span class=btn>cotiza por whatsapp</span><span class=foot>por persona</span></div>
</div>""")
P['ad_juntas_feed'] = (1080, 1350, juntas(1080, 1350))
P['ad_juntas_historia'] = (1080, 1920, juntas(1080, 1920))

if __name__ == '__main__':
    import sys
    only = sys.argv[1].split(',') if len(sys.argv) > 1 else []
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for n, (w, h, html) in P.items():
            if only and n not in only: continue
            pg = br.new_page(viewport={'width': w, 'height': h}); pg.set_content(html); pg.wait_for_timeout(300)
            pg.screenshot(path=str(OUT / f'{n}.jpg'), type='jpeg', quality=92); pg.close(); print('ok', n)
        br.close()

