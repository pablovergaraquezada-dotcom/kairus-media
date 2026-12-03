# s50 · Kairus Bar · jueves 03-12-2026 · grilla del bingo (21:00 + karaoke)
# Estilo s48/s49: Inter Display, minúscula, acento #FF3EA5. Única condición: cartón $1.000 por juego.
import base64, io, pathlib, sys
from PIL import Image, ImageEnhance, ImageFilter
from playwright.sync_api import sync_playwright

KM = pathlib.Path('/home/claude/kairus-media')
HB = pathlib.Path('/home/claude/mesaly-gestion/marketing/kairus/fotos')
ST = pathlib.Path('/home/claude/s50/st')
OUT = pathlib.Path('/home/claude/s50/out'); OUT.mkdir(exist_ok=True)
PINK = '#FF3EA5'

def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()
def uri(im, q=92):
    b = io.BytesIO(); im.convert('RGB').save(b, 'JPEG', quality=q); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
LOGO = 'data:image/png;base64,' + b64(KM / 'eventos/plantilla-cartelera/logo.png')

def fit(path, w, h, cx=.5, cy=.5, zoom=1.0):
    im = Image.open(path); im.draft('RGB', (w * 2, h * 2)); im = im.convert('RGB')
    s = max(w / im.width, h / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = min(max(round(im.width * cx - w / 2), 0), im.width - w)
    y = min(max(round(im.height * cy - h / 2), 0), im.height - h)
    return im.crop((x, y, x + w, y + h))

def night(im, sat=1.05, con=1.08, bri=1.0):
    im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Contrast(im).enhance(con)
    return ImageEnhance.Brightness(im).enhance(bri)

def dusk(im):
    """clips de día del cartón → tono noche parejo con las fotos del local"""
    im = ImageEnhance.Brightness(im).enhance(.62); im = ImageEnhance.Contrast(im).enhance(1.22)
    im = ImageEnhance.Color(im).enhance(.9)
    r, g, b = im.split(); r = r.point(lambda v: min(255, v * 1.05)); g = g.point(lambda v: v * .93)
    return Image.merge('RGB', (r, g, b))

def page(w, h, body):
    return f"""<!doctype html><html><head><meta charset=utf-8><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{w}px;height:{h}px;overflow:hidden;background:#0B0A0D;font-family:'Inter Display';position:relative;-webkit-font-smoothing:antialiased}}
.abs{{position:absolute}} .logo{{position:absolute;width:190px}}
.k{{font-weight:700;letter-spacing:.16em;text-transform:uppercase;font-size:26px;color:{PINK}}}
.t{{font-weight:700;letter-spacing:-.035em;line-height:.95;color:#F6F1EA}}
.s{{font-weight:500;color:#F6F1EA;font-size:36px;line-height:1.3;opacity:.92}}
.pill{{display:inline-block;background:{PINK};color:#0B0A0D;font-weight:700;letter-spacing:.1em;text-transform:uppercase;font-size:26px;padding:20px 28px}}
.foot{{font-weight:600;letter-spacing:.22em;text-transform:lowercase;font-size:24px;color:#F6F1EA;opacity:.7}}
.grain{{position:absolute;inset:0;opacity:.07;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence baseFrequency='.9' numOctaves='2'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}}
</style></head><body>{body}<div class=grain></div></body></html>"""

P = {}

# 1 · FEED 4:5 13:00 · "hoy se juega." · selfie de amigas en el mural
im = night(fit(HB / 'local/foto-08766.jpg', 1080, 1350, .5, .42, 1.05))
P['b50_1300_feed_bingo'] = (1080, 1350, page(1080, 1350, f"""
<img class=abs src="{uri(im)}" style="inset:0">
<div class=abs style="inset:0;background:linear-gradient(180deg,rgba(11,10,13,.6) 0,rgba(11,10,13,0) 20%,rgba(11,10,13,0) 48%,rgba(11,10,13,.9) 74%,#0B0A0D 92%)"></div>
<img class=logo src="{LOGO}" style="left:64px;top:60px">
<div class=k style="position:absolute;right:64px;top:80px">jueves · 21:00</div>
<div class=abs style="left:64px;right:64px;bottom:90px">
 <div class=t style="font-size:178px">hoy hay<br>bingo.</div>
 <div class=s style="margin-top:26px">y cuando termina, karaoke hasta el cierre.</div>
 <div style="margin-top:34px;display:flex;align-items:center;gap:34px"><span class=pill>cartón $1.000 por juego</span><span class=foot>los robles 3668</span></div>
</div>"""))

# 3 · HISTORIA 17:00 · "abrimos." díptico cartones en la mesa + ronda de mojitos
top = dusk(fit(ST / 'c7859_3.1.jpg', 1080, 900, .5, .62, 1.1))
bot = night(fit(HB.parent.parent.parent.parent / 'kairus-media/google/tragos-neon.jpg', 1080, 580, .5, .5))
P['b50_1700_historia_abrimos'] = (1080, 1920, page(1080, 1920, f"""
<img class=abs src="{uri(top)}" style="left:0;top:0">
<img class=abs src="{uri(bot)}" style="left:0;top:1340px">
<div class=abs style="left:0;top:560px;width:1080px;height:340px;background:linear-gradient(rgba(11,10,13,0),#0B0A0D)"></div>
<div class=abs style="left:0;top:1340px;width:1080px;height:180px;background:linear-gradient(#0B0A0D,rgba(11,10,13,0))"></div>
<div class=abs style="left:0;top:1700px;width:1080px;height:220px;background:linear-gradient(rgba(11,10,13,0),#0B0A0D)"></div>
<img class=logo src="{LOGO}" style="left:64px;top:90px">
<div class=abs style="left:64px;right:64px;top:820px">
 <div class=k>abrimos 17:00</div>
 <div class=t style="font-size:150px;margin-top:16px">esta noche,<br>bingo.</div>
 <div class=s style="margin-top:20px">los cartones ya están listos.</div>
</div>
<div class=abs style="left:0;right:0;bottom:120px;text-align:center"><div class=foot>bingo 21:00 · después karaoke</div></div>"""))

# 5 · HISTORIA 20:00 · "falta una hora." número gigante sobre el cartón
im = dusk(fit(ST / 'c7858_1.0.jpg', 1080, 1920, .45, .5, 1.0)).filter(ImageFilter.GaussianBlur(1.2))
P['b50_2000_historia_una_hora'] = (1080, 1920, page(1080, 1920, f"""
<img class=abs src="{uri(im)}" style="inset:0">
<div class=abs style="inset:0;background:linear-gradient(180deg,rgba(11,10,13,.85) 0,rgba(11,10,13,.35) 30%,rgba(11,10,13,.35) 58%,rgba(11,10,13,.92) 86%)"></div>
<img class=logo src="{LOGO}" style="left:64px;top:90px">
<div class=abs style="left:64px;top:300px"><div class=k>falta una hora</div></div>
<div class=abs style="left:44px;top:360px;font-weight:700;font-size:380px;letter-spacing:-.06em;line-height:1;color:#F6F1EA">21:00</div>
<div class=abs style="left:64px;right:64px;bottom:150px">
 <div class=t style="font-size:110px">parte el bingo.</div>
 <div class=s style="margin-top:22px">llega antes y agarra buena mesa.</div>
 <div style="margin-top:34px"><span class=pill>cartón $1.000 por juego</span></div>
</div>"""))

# 7 · HISTORIA 21:15 · "ya partió." grupo en la mesa
im = night(fit(HB / 'happy/foto-08477.jpg', 1080, 1920, .5, .45))
P['b50_2115_historia_ya_partio'] = (1080, 1920, page(1080, 1920, f"""
<img class=abs src="{uri(im)}" style="inset:0">
<div class=abs style="inset:0;background:linear-gradient(180deg,rgba(11,10,13,.7) 0,rgba(11,10,13,0) 18%,rgba(11,10,13,0) 50%,rgba(11,10,13,.93) 78%)"></div>
<img class=logo src="{LOGO}" style="left:64px;top:90px">
<div class=abs style="left:64px;top:100px;right:64px;text-align:right"><span class=k style="background:{PINK};color:#0B0A0D;padding:10px 16px">● en vivo</span></div>
<div class=abs style="left:64px;right:64px;bottom:170px">
 <div class=t style="font-size:150px">ya partió<br>el bingo.</div>
 <div class=s style="margin-top:24px">todavía alcanzas a sumarte al próximo juego.</div>
 <div class=foot style="margin-top:30px">cartón $1.000 por juego · los robles 3668</div>
</div>"""))

# 8 · HISTORIA 22:30 · "ahora, karaoke."
im = night(fit(HB / 'happy/foto-08694.jpg', 1080, 1920, .5, .42), sat=1.08)
P['b50_2230_historia_karaoke'] = (1080, 1920, page(1080, 1920, f"""
<img class=abs src="{uri(im)}" style="inset:0">
<div class=abs style="inset:0;background:linear-gradient(180deg,#0B0A0D 0,rgba(11,10,13,.55) 24%,rgba(11,10,13,0) 42%,rgba(11,10,13,0) 70%,rgba(11,10,13,.85) 100%)"></div>
<img class=logo src="{LOGO}" style="left:64px;top:90px">
<div class=abs style="left:64px;right:64px;top:250px">
 <div class=k>terminó el bingo</div>
 <div class=t style="font-size:150px;margin-top:16px">ahora,<br>karaoke.</div>
 <div class=s style="margin-top:22px">pide la tuya. abierto hasta la 1.</div>
</div>
<div class=abs style="left:0;right:0;bottom:110px;text-align:center"><div class=foot>los robles 3668 · coronel</div></div>"""))

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    for k, (w, h, html) in P.items():
        if len(sys.argv) > 1 and k not in sys.argv[1:]: continue
        pg.set_viewport_size({'width': w, 'height': h}); pg.set_content(html); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / f'{k}.png'))
        Image.open(OUT / f'{k}.png').convert('RGB').save(OUT / f'{k}.jpg', quality=92); (OUT / f'{k}.png').unlink()
        print('ok', k)
    b.close()
