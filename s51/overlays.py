# Capas transparentes (1080x1920) para el video de la Tabla Kairus.
# Zona segura: todo el texto entre y=300 y y=1600 (historias y recorte 4:5 del feed).
import base64, pathlib
from playwright.sync_api import sync_playwright

LOGO = 'data:image/png;base64,' + base64.b64encode(pathlib.Path('/home/claude/media/repo/eventos/plantilla-cartelera/logo.png').read_bytes()).decode()
PINK = '#FF3EA5'; INK = '#0B0A0D'; CREAM = '#F6F1EA'
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;background:transparent;overflow:hidden;font-family:'Inter Display';color:{CREAM};-webkit-font-smoothing:antialiased}}
.abs{{position:absolute}}
.k{{font-weight:700;letter-spacing:.16em;text-transform:uppercase;font-size:26px;color:{PINK}}}
.t{{font-weight:700;letter-spacing:-.04em;line-height:.93}}
.s{{font-weight:500;font-size:38px;line-height:1.3}}
.oi{{font-weight:600;font-size:34px;line-height:1.28}}
.op{{font-weight:700;font-size:104px;letter-spacing:-.04em;line-height:.85;color:{PINK}}}
.btn{{display:inline-block;background:{PINK};color:{INK};font-weight:700;letter-spacing:.12em;text-transform:uppercase;font-size:28px;padding:24px 34px}}
.foot{{font-weight:600;letter-spacing:.2em;text-transform:uppercase;font-size:22px;opacity:.75}}
"""
def page(body): return f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>"

L = {
 # Siempre: degradados arriba y abajo + logo
 'base': page(f"""
<div class=abs style="left:0;right:0;top:0;height:820px;background:linear-gradient(180deg,rgba(11,10,13,.88) 0,rgba(11,10,13,.7) 38%,rgba(11,10,13,0) 100%)"></div>
<div class=abs style="left:0;right:0;bottom:0;height:720px;background:linear-gradient(0deg,rgba(11,10,13,.92) 0,rgba(11,10,13,.75) 45%,rgba(11,10,13,0) 100%)"></div>
<img class=abs src="{LOGO}" style="left:64px;top:300px;width:190px">
<div class="k abs" style="right:64px;top:318px">viernes y sábado</div>"""),
 # Título arriba
 'titulo': page("""<div class="t abs" style="left:64px;top:400px;font-size:132px">te reservamos<br>la mesa.</div>"""),
 # Oferta abajo
 'oferta': page(f"""
<div class=abs style="left:64px;right:64px;top:1390px;display:flex;align-items:flex-end;justify-content:space-between;border-top:2px solid rgba(246,241,234,.3);padding-top:30px">
 <div class=oi>tabla kairus para compartir<br>+ 6 schop heineken</div><div class=op>$44.990</div></div>"""),
 # Cierre
 'cierre': page(f"""
<div class=abs style="inset:0;background:rgba(11,10,13,.72)"></div>
<img class=abs src="{LOGO}" style="left:64px;top:300px;width:190px">
<div class=abs style="left:64px;right:64px;top:700px">
 <div class=t style="font-size:120px">te tenemos<br>todo listo.</div>
 <div class=s style="margin:34px 0 52px">escríbenos, dinos cuántos son<br>y a qué hora llegan.</div>
 <div style="display:flex;align-items:flex-end;justify-content:space-between;border-top:2px solid rgba(246,241,234,.3);padding-top:30px;margin-bottom:52px">
  <div class=oi>tabla + 6 schop</div><div class=op style="font-size:88px">$44.990</div></div>
 <span class=btn>reserva por whatsapp</span>
 <div class=foot style="margin-top:40px">los robles 3668 · coronel</div>
</div>"""),
}
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for n, html in L.items():
        pg = br.new_page(viewport={'width': 1080, 'height': 1920}); pg.set_content(html); pg.wait_for_timeout(300)
        pg.screenshot(path=f'/home/claude/vid/ov_{n}.png', omit_background=True); pg.close(); print('ok', n)
    br.close()
