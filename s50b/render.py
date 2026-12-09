# s50b · sorteo fin de semana + se buscan comunicadores (09-12-2026). Estilo s48/s50: Inter Display, acento #FF3EA5
import base64, io, pathlib
from PIL import Image, ImageEnhance
from playwright.sync_api import sync_playwright
KM = pathlib.Path('/home/claude/kairus-media'); OUT = KM / 's50b'; PINK = '#FF3EA5'
def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()
def uri(im):
    b = io.BytesIO(); im.convert('RGB').save(b, 'JPEG', quality=92); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
LOGO = 'data:image/png;base64,' + b64(KM / 'eventos/plantilla-cartelera/logo.png')
def fit(path, w, h, cx=.5, cy=.5, zoom=1.0):
    im = Image.open(path).convert('RGB'); s = max(w / im.width, h / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = min(max(round(im.width * cx - w / 2), 0), im.width - w); y = min(max(round(im.height * cy - h / 2), 0), im.height - h)
    return im.crop((x, y, x + w, y + h))
def night(im): return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.05)).enhance(1.08)
def page(w, h, body):
    return f"""<!doctype html><html><head><meta charset=utf-8><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{w}px;height:{h}px;overflow:hidden;background:#0B0A0D;font-family:'Inter Display';position:relative;-webkit-font-smoothing:antialiased}}
.abs{{position:absolute}} .logo{{position:absolute;width:190px}}
.k{{font-weight:700;letter-spacing:.16em;text-transform:uppercase;font-size:26px;color:{PINK}}}
.t{{font-weight:700;letter-spacing:-.035em;line-height:.95;color:#F6F1EA}}
.s{{font-weight:500;color:#F6F1EA;font-size:34px;line-height:1.32;opacity:.94}}
.pill{{display:inline-block;background:{PINK};color:#0B0A0D;font-weight:700;letter-spacing:.1em;text-transform:uppercase;font-size:25px;padding:18px 26px}}
.foot{{font-weight:600;letter-spacing:.22em;text-transform:lowercase;font-size:23px;color:#F6F1EA;opacity:.7}}
.st{{display:flex;gap:22px;align-items:baseline;font-weight:600;color:#F6F1EA;font-size:34px;margin-top:14px}}
.st b{{color:{PINK};font-size:30px;font-weight:700;min-width:40px}}
.grain{{position:absolute;inset:0;opacity:.07;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence baseFrequency='.9' numOctaves='2'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}}
</style></head><body>{body}<div class=grain></div></body></html>"""
GRAD = "linear-gradient(180deg,rgba(11,10,13,.55) 0,rgba(11,10,13,0) 18%,rgba(11,10,13,0) 38%,rgba(11,10,13,.82) 60%,rgba(11,10,13,.97) 100%)"
P = {}
STEPS = "<div class=st><b>01</b>sigue a @kairus_cl</div><div class=st><b>02</b>dale like a este post</div><div class=st><b>03</b>etiqueta a 3 amigos en los comentarios</div>"
im = night(fit(KM/'google/ambiente-mural.jpg', 1080, 1350, .5, .3))
P['sorteo_feed'] = (1080, 1350, f"""<img class=abs src="{uri(im)}" style="inset:0"><div class=abs style="inset:0;background:{GRAD}"></div>
<img class=logo src="{LOGO}" style="left:70px;top:64px">
<div class=abs style="left:70px;right:70px;bottom:78px">
<div class=k>sorteo kairus</div>
<div class=t style="font-size:118px;margin:18px 0 22px">gánate una tabla<br>+ 4 schop.</div>
<div class=s style="margin-bottom:26px">para ti y tres amigos.</div>{STEPS}
<div style="margin-top:38px;display:flex;justify-content:space-between;align-items:center"><span class=pill>resultado 13 dic · 21:00</span><span class=foot>los robles 3668</span></div></div>""")
im = night(fit(KM/'google/ambiente-mural.jpg', 1080, 1920, .5, .35))
P['sorteo_historia'] = (1080, 1920, f"""<img class=abs src="{uri(im)}" style="inset:0"><div class=abs style="inset:0;background:{GRAD}"></div>
<img class=logo src="{LOGO}" style="left:70px;top:150px">
<div class=abs style="left:70px;right:70px;bottom:250px">
<div class=k>sorteo kairus</div>
<div class=t style="font-size:132px;margin:20px 0 24px">gánate una tabla<br>+ 4 schop.</div>
<div class=s style="margin-bottom:30px">participa en el post: síguenos, dale like y etiqueta a 3 amigos.</div>
<span class=pill>resultado 13 dic · 21:00</span></div>""")
im = night(fit(KM/'google/tragos-neon.jpg', 1080, 1920, .5, .4))
P['sorteo_ultimas'] = (1080, 1920, f"""<img class=abs src="{uri(im)}" style="inset:0"><div class=abs style="inset:0;background:{GRAD}"></div>
<img class=logo src="{LOGO}" style="left:70px;top:150px">
<div class=abs style="left:70px;right:70px;bottom:250px">
<div class=k>sorteo kairus</div>
<div class=t style="font-size:150px;margin:20px 0 24px">últimas<br>horas.</div>
<div class=s style="margin-bottom:30px">tabla + 4 schop. etiqueta a tus amigos en el post antes de las 21:00.</div>
<span class=pill>hoy sorteamos</span></div>""")
REQ = ["celular con buena cámara","grabas y editas tu propio contenido","te sientes cómodo frente a la cámara","mayor de 18 · Coronel o alrededores"]
reqs = "".join(f"<div class=st style='font-size:30px;margin-top:8px'><b>—</b>{r}</div>" for r in REQ)
im = night(fit(KM/'google/ambiente-neon.jpg', 1080, 1350, .5, .3))
P['comunicadores_feed'] = (1080, 1350, f"""<img class=abs src="{uri(im)}" style="inset:0"><div class=abs style="inset:0;background:linear-gradient(180deg,rgba(11,10,13,.55) 0,rgba(11,10,13,0) 15%,rgba(11,10,13,.55) 32%,rgba(11,10,13,.92) 52%,rgba(11,10,13,.97) 100%)"></div>
<img class=logo src="{LOGO}" style="left:70px;top:64px">
<div class=abs style="left:70px;right:70px;bottom:70px">
<div class=k>se buscan comunicadores</div>
<div class=t style="font-size:94px;margin:16px 0 18px">¿te gusta<br>grabar contenido?</div>
<div class=s style="margin-bottom:22px">buscamos gente que muestre kairus: comida, tragos, eventos y cumpleaños.</div>{reqs}
<div style="margin-top:38px;display:flex;justify-content:space-between;align-items:center"><span class=pill>postula por dm</span><span class=foot>@kairus_cl</span></div></div>""")
im = night(fit(KM/'google/ambiente-neon.jpg', 1080, 1920, .5, .35))
P['comunicadores_historia'] = (1080, 1920, f"""<img class=abs src="{uri(im)}" style="inset:0"><div class=abs style="inset:0;background:{GRAD}"></div>
<img class=logo src="{LOGO}" style="left:70px;top:150px">
<div class=abs style="left:70px;right:70px;bottom:250px">
<div class=k>se buscan comunicadores</div>
<div class=t style="font-size:124px;margin:20px 0 24px">¿te gusta<br>grabar contenido?</div>
<div class=s style="margin-bottom:30px">celular con buena cámara, buena onda frente a la cámara y ganas de mostrar kairus.</div>
<span class=pill>mándanos un dm</span></div>""")
with sync_playwright() as p:
    b = p.chromium.launch()
    for k, (w, h, body) in P.items():
        pg = b.new_page(viewport={'width': w, 'height': h}); pg.set_content(page(w, h, body)); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / f'{k}.png')); pg.close()
        Image.open(OUT / f'{k}.png').convert('RGB').save(OUT / f'{k}.jpg', quality=90); (OUT / f'{k}.png').unlink()
    b.close()
print('ok')
