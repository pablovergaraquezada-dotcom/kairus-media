# s50 · historias en video del bingo (sin audio: Pablo las sube con música de Instagram)
import base64, pathlib, subprocess, glob
from playwright.sync_api import sync_playwright

O = pathlib.Path('/home/claude/orig'); V = pathlib.Path('/home/claude/s50/vid'); V.mkdir(exist_ok=True)
OUT = pathlib.Path('/home/claude/s50/out')
LOGO = 'data:image/png;base64,' + base64.b64encode(pathlib.Path('/home/claude/kairus-media/eventos/plantilla-cartelera/logo.png').read_bytes()).decode()
PINK = '#FF3EA5'
def clip(n): return glob.glob(str(O / f'*IMG_{n}.mov'))[0]

CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1920px;background:transparent;font-family:'Inter Display';position:relative;-webkit-font-smoothing:antialiased}}
.abs{{position:absolute}}.k{{font-weight:700;letter-spacing:.16em;text-transform:uppercase;font-size:30px;color:{PINK}}}
.t{{font-weight:700;letter-spacing:-.04em;line-height:.92;color:#F6F1EA;text-shadow:0 4px 40px rgba(0,0,0,.45)}}
.s{{font-weight:500;color:#F6F1EA;font-size:40px;line-height:1.3}}
.pill{{display:inline-block;background:{PINK};color:#0B0A0D;font-weight:700;letter-spacing:.1em;text-transform:uppercase;font-size:30px;padding:20px 28px}}
.foot{{font-weight:600;letter-spacing:.22em;font-size:26px;color:#F6F1EA;opacity:.75}}"""

def png(name, body, bg='transparent'):
    html = f"<!doctype html><html><head><meta charset=utf-8><style>{CSS} body{{background:{bg}}}</style></head><body>{body}</body></html>"
    pg.set_content(html); pg.wait_for_timeout(150)
    pg.screenshot(path=str(V / f'{name}.png'), omit_background=(bg == 'transparent'))
    return V / f'{name}.png'

logo = f'<img src="{LOGO}" class=abs style="left:64px;top:110px;width:180px">'
def big(txt, k='', y=1180, size=210):
    return logo + f'<div class=abs style="left:64px;right:64px;top:{y}px">' + (f'<div class=k style="margin-bottom:18px">{k}</div>' if k else '') + f'<div class=t style="font-size:{size}px">{txt}</div></div>'

DAY = "eq=brightness=-0.10:contrast=1.22:saturation=0.88,colorbalance=rs=.06:bs=.04:gm=-.03"
PUR = "eq=brightness=-0.03:contrast=1.12:saturation=0.82,colorbalance=rs=.04:bs=-.03"
WARM = "eq=brightness=-0.06:contrast=1.15:saturation=0.9,colorbalance=rs=.05:bs=.05:gm=-.03"
BASE = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"

def seg(out, src, ss, dur, grade, ov, zoom=1.0):
    z = f",scale=iw*{zoom}:-1,crop=1080:1920" if zoom != 1 else ''
    f = f"[0:v]{BASE}{z},{grade},fps=30,format=yuv420p[v];[v][1:v]overlay=0:0:enable='gte(t,0.12)',noise=alls=7:allf=t,fade=t=in:st=0:d=0.07:color=white[o]"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(dur), '-i', src, '-loop', '1', '-t', str(dur), '-i', str(ov),
                    '-filter_complex', f, '-map', '[o]', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-r', '30', str(out)], check=True)

def card(out, ov, dur=2.0):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', str(dur), '-i', str(ov), '-vf', 'fps=30,format=yuv420p,noise=alls=5:allf=t,fade=t=in:st=0:d=0.2',
                    '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', str(out)], check=True)

def join(parts, out):
    lst = V / 'lst.txt'; lst.write_text(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21',
                    '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', str(out)], check=True)

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    # ---- 19:00 · "esta noche, bingo."
    a1 = png('a1', big('esta<br>noche,', y=1100))
    a2 = png('a2', big('bingo.', 'jueves · 21:00', y=1250, size=260))
    a3 = png('a3', big('+ karaoke.', y=1300, size=170))
    a4 = png('a4', logo + '<div class=abs style="left:64px;top:1500px"><span class=pill>cartón $1.000 por juego</span></div>')
    e1 = png('e1', logo.replace('left:64px;top:110px;width:180px', 'left:390px;top:640px;width:300px') +
             '<div class=abs style="left:0;right:0;top:860px;text-align:center"><div class=t style="font-size:150px">hoy, bingo.</div>'
             '<div class=s style="margin-top:30px">21:00 · después karaoke</div><div style="margin-top:46px"><span class=pill>cartón $1.000 por juego</span></div>'
             '<div class=foot style="margin-top:60px">los robles 3668 · coronel</div></div>', bg='#0B0A0D')
    parts = []
    for i, (n, ss, d, g, ov, z) in enumerate([(7862, .15, 1.5, DAY, a1, 1.0), (7858, .3, 1.3, DAY, a2, 1.0), (7860, .2, 1.3, DAY, a3, 1.0),
                                               (7859, 2.1, 1.2, DAY, a4, 1.0)]):
        o = V / f'd{i}.mp4'; seg(o, clip(n), ss, d, g, ov, z); parts.append(o)
    o = V / 'dE.mp4'; card(o, e1); parts.append(o)
    join(parts, OUT / 'b50_1900_video_esta_noche.mp4')

    # ---- 20:45 · "partimos en 15."
    g1 = png('g1', big('partimos<br>en 15.', 'bingo 21:00', y=1120))
    g2 = png('g2', big('pide algo,', y=1300, size=170))
    g3 = png('g3', big('agarra tu<br>cartón.', y=1200, size=170))
    g4 = png('g4', logo + '<div class=abs style="left:64px;top:1500px"><span class=pill>$1.000 por juego</span></div>')
    e2 = png('e2', logo.replace('left:64px;top:110px;width:180px', 'left:390px;top:680px;width:300px') +
             '<div class=abs style="left:0;right:0;top:900px;text-align:center"><div class=t style="font-size:140px">te esperamos.</div>'
             '<div class=s style="margin-top:30px">bingo 21:00 · después karaoke</div><div class=foot style="margin-top:60px">los robles 3668 · coronel</div></div>', bg='#0B0A0D')
    parts = []
    for i, (n, ss, d, g, ov) in enumerate([(8029, 3.5, 1.8, PUR, g1), (8032, 8.2, 1.3, WARM, g2), (8028, .1, 1.2, WARM, g2),
                                            (7861, .3, 1.4, DAY, g3), (7858, 1.6, 1.1, DAY, g4)]):
        o = V / f'g{i}.mp4'; seg(o, clip(n), ss, d, g, ov); parts.append(o)
    o = V / 'gE.mp4'; card(o, e2); parts.append(o)
    join(parts, OUT / 'b50_2045_video_partimos.mp4')
    b.close()
print('ok')
