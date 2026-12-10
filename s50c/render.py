# s50c · piezas con fotos de Francisca (30-nov y 03-dic). 3 estilos distintos: A degradado Inter, B poster serif, C marco editorial.
import base64, io, pathlib, glob
from PIL import Image, ImageEnhance
from playwright.sync_api import sync_playwright
KM=pathlib.Path('/home/claude/kairus-media'); S=KM/'s50c/src'; OUT=KM/'s50c'; PINK='#FF3EA5'
FONTS=KM/'eventos/plantilla-cartelera/fonts'
def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()
LOGO='data:image/png;base64,'+b64(KM/'eventos/plantilla-cartelera/logo.png')
def src(n): return glob.glob(str(S/f'*{n}.jpg'))[0]
def uri(im):
    b=io.BytesIO(); im.convert('RGB').save(b,'JPEG',quality=92); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def fit(n,w,h,cx=.5,cy=.5,z=1.0):
    im=Image.open(src(n)).convert('RGB'); s=max(w/im.width,h/im.height)*z
    im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    x=min(max(round(im.width*cx-w/2),0),im.width-w); y=min(max(round(im.height*cy-h/2),0),im.height-h)
    return im.crop((x,y,x+w,y+h))
def grade(im,warm=True,dark=1.0):
    im=ImageEnhance.Contrast(im).enhance(1.1); im=ImageEnhance.Color(im).enhance(1.08); im=ImageEnhance.Brightness(im).enhance(dark)
    if warm:
        r,g,b=im.split(); r=r.point(lambda v:min(255,v*1.04)); b=b.point(lambda v:v*.95); im=Image.merge('RGB',(r,g,b))
    return im
FF=f"""@font-face{{font-family:LG;src:url(data:font/ttf;base64,{b64(FONTS/'LeagueGothic%5Bwdth%5D.ttf')})}}
@font-face{{font-family:DMS;src:url(data:font/ttf;base64,{b64(FONTS/'DMSerifDisplay-Italic.ttf')})}}"""
def page(w,h,body):
    return f"""<!doctype html><meta charset=utf-8><style>{FF}
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:{w}px;height:{h}px;overflow:hidden;background:#0B0A0D;font-family:'Inter Display';position:relative;-webkit-font-smoothing:antialiased;color:#F6F1EA}}
.a{{position:absolute}} .logo{{position:absolute;width:180px}}
.k{{font-weight:700;letter-spacing:.16em;text-transform:uppercase;font-size:25px;color:{PINK}}}
.t{{font-weight:700;letter-spacing:-.035em;line-height:.95}}
.s{{font-weight:500;font-size:33px;line-height:1.32;opacity:.94}}
.pill{{display:inline-block;background:{PINK};color:#0B0A0D;font-weight:700;letter-spacing:.1em;text-transform:uppercase;font-size:24px;padding:17px 24px}}
.lg{{font-family:LG;text-transform:uppercase;line-height:.86;letter-spacing:.005em}}
.dm{{font-family:DMS;font-style:italic}}
.grain{{position:absolute;inset:0;opacity:.06;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence baseFrequency='.9' numOctaves='2'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}}
</style><body>{body}<div class=grain></div></body>"""
G="linear-gradient(180deg,rgba(11,10,13,.5) 0,rgba(11,10,13,0) 16%,rgba(11,10,13,0) 46%,rgba(11,10,13,.85) 70%,rgba(11,10,13,.97) 100%)"
def A(n,w,h,kick,title,sub='',pill='',size=None,cy=.4,top=None):
    """degradado + Inter (estilo s48)"""
    im=grade(fit(n,w,h,.5,cy)); size=size or (120 if h>1500 else 104); bot=250 if h>1500 else 80
    return page(w,h,f"""<img class=a src="{uri(im)}" style="inset:0"><div class=a style="inset:0;background:{G}"></div>
<img class=logo src="{LOGO}" style="left:68px;top:{150 if h>1500 else 62}px"><div class=a style="left:68px;right:68px;bottom:{bot}px">
<div class=k>{kick}</div><div class=t style="font-size:{size}px;margin:18px 0 22px">{title}</div>{f'<div class=s style="margin-bottom:28px">{sub}</div>' if sub else ''}{f'<span class=pill>{pill}</span>' if pill else ''}</div>""")
def B(n,w,h,big,serif,sub='',cy=.45):
    """póster: palabra gigante League Gothic arriba + serif itálica"""
    im=grade(fit(n,w,h,.5,cy),dark=.92); top=170 if h>1500 else 70
    return page(w,h,f"""<img class=a src="{uri(im)}" style="inset:0">
<div class=a style="inset:0;background:linear-gradient(180deg,rgba(11,10,13,.88) 0,rgba(11,10,13,.45) 30%,rgba(11,10,13,0) 55%,rgba(11,10,13,.75) 100%)"></div>
<div class=a style="left:60px;right:60px;top:{top}px"><div class=lg style="font-size:{230 if h>1500 else 200}px">{big}</div>
<div class=dm style="font-size:{66 if h>1500 else 58}px;margin-top:12px;color:#F6F1EA;text-shadow:0 2px 18px rgba(0,0,0,.6)">{serif}</div></div>
<div class=a style="left:60px;right:60px;bottom:{230 if h>1500 else 64}px;display:flex;justify-content:space-between;align-items:flex-end">
<div class=s style="max-width:640px;font-size:30px">{sub}</div><img src="{LOGO}" style="width:170px"></div>""")
def C(n,w,h,title,sub,kick='',cy=.45):
    """editorial: foto enmarcada en crema, texto abajo en negro"""
    pad=48; ph=int(h*(.68 if h>1500 else .66)); im=grade(fit(n,w-2*pad,ph,.5,cy),warm=False)
    return page(w,h,f"""<div class=a style="inset:0;background:#EFE7DA"></div>
<img class=a src="{uri(im)}" style="left:{pad}px;top:{pad+(110 if h>1500 else 0)}px;width:{w-2*pad}px;height:{ph}px">
<div class=a style="left:{pad+8}px;right:{pad+8}px;top:{pad+ph+(140 if h>1500 else 34)}px;color:#141216">
{f'<div class=k style="color:#C21F74">{kick}</div>' if kick else ''}<div class=dm style="font-size:{86 if h>1500 else 74}px;line-height:1;margin:8px 0 14px">{title}</div>
<div class=s style="color:#141216;font-size:29px;opacity:.85">{sub}</div></div>
<img class=a src="{LOGO}" style="right:{pad+8}px;top:{pad+ph+(150 if h>1500 else 40)}px;width:150px;filter:invert(1)">""")
def RAW(n,w,h,cy=.45): return grade(fit(n,w,h,.5,cy))
F=(1080,1350); H=(1080,1920)
P={
 'aperol_feed': (F, B('6918',*F,'aperol','spritz de la casa','aperol con espumante, bien helado. pídelo en la barra.',cy=.35)),
 'sorteo_feed': (F, A('6716',*F,'sorteo kairus','gánate una tabla<br>+ 4 schop.','para ti y tres amigos. síguenos, dale like y etiqueta a 3 amigos.','resultado 13 dic · 21:00',cy=.35)),
 'sorteo_historia': (H, A('6716',*H,'sorteo kairus','gánate una tabla<br>+ 4 schop.','participa en el post: síguenos, dale like y etiqueta a 3 amigos.','resultado 13 dic · 21:00',cy=.4)),
 'hh_historia': (H, B('6912',*H,'happy<br>hour','hasta las 21 hrs','schop, aperol y cócteles de la casa.',cy=.4)),
 'conquien_1': (F, C('6829',*F,'¿con quién vienes?','con los de siempre, con los de la pega o con el cumpleañero.','trae a tus amigos',cy=.4)),
 'esperamos_historia': (H, A('6799',*H,'kairus · coronel','te esperamos.','buena mesa, buenos tragos y la mejor atención. los robles 3668.','abrimos 17:00',cy=.45)),
 'amigos_historia': (H, C('6863',*H,'trae a tus amigos.','acá se arma el plan. reserva por whatsapp +56 9 7194 6082.','',cy=.35)),
 'standup_historia': (H, B('6830',*H,'stand<br>up','noches para reírse','mira lo que viene en kairusbar.cl',cy=.4)),
 'noche_historia': (H, A('6920',*H,'kairus de noche','la noche<br>recién parte.','abierto hasta tarde. te esperamos.','',cy=.35)),
 'probaste_historia': (H, C('7915',*H,'¿ya las probaste?','papas para compartir, burgers y tragos. pide la tuya.','de la cocina',cy=.4)),
 'show_1': (F, B('6736',*F,'así se vive','un show en kairus','noches de stand up · mira lo que viene en kairusbar.cl',cy=.3)),
 'risa_historia': (H, A('6772',*H,'kairus','acá se viene<br>a pasarlo bien.','te esperamos desde las 17:00.','',cy=.4)),
 'pega_historia': (H, B('6715',*H,'cierra<br>el año','con los de la pega','2° piso para 25 a 100 personas. cotiza por whatsapp.',cy=.5)),
 'cumple_feed': (F, C('6796',*F,'tu cumple, acá.','tú traes a la gente, nosotros la mesa, la barra y la música.','cumpleaños en kairus',cy=.35)),
}
RAWS={'conquien_2':('6799',F,.45),'conquien_3':('6715',F,.5),'conquien_4':('7915',F,.4),
      'show_2':('6844',F,.5),'show_3':('6839',F,.35),'show_4':('6786',F,.4),'show_5':('6812',F,.35),'show_6':('8065',F,.5)}
for k,(n,(w,h),cy) in RAWS.items(): RAW(n,w,h,cy).save(OUT/f'{k}.jpg',quality=90)
with sync_playwright() as p:
    b=p.chromium.launch()
    for k,((w,h),html) in P.items():
        pg=b.new_page(viewport={'width':w,'height':h}); pg.set_content(html); pg.wait_for_timeout(350)
        pg.screenshot(path=str(OUT/f'{k}.png')); pg.close()
        Image.open(OUT/f'{k}.png').convert('RGB').save(OUT/f'{k}.jpg',quality=90); (OUT/f'{k}.png').unlink()
    b.close()
print('ok')
