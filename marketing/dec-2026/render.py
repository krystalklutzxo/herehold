"""Render each day's slides to 1080x1350 JPEGs in slides/<date>/NN.jpg."""
import base64, html, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from content import DAYS, THUMB, SHOP
here = pathlib.Path(__file__).parent; repo = here.parents[1]
def uri(p): return 'data:image/webp;base64,' + base64.b64encode(pathlib.Path(p).read_bytes()).decode()
FLOR = uri(repo/'gumroad-page/assets/floral.webp'); LOGO = uri(repo/'gumroad-page/assets/logo.webp')
def img(name):
    if name in THUMB: return uri(repo/f'images/gumroad/herehold-{THUMB[name]}-thumbnail-600.webp')
    return uri(repo/f'images/pages/{name}.webp')
e = html.escape
CSS = """
*{box-sizing:border-box;margin:0}
body{width:1080px;height:1350px;overflow:hidden}
.s{position:relative;width:1080px;height:1350px;background:#F4ECE2;color:#3A3532;font-family:'DM Sans',sans-serif;padding:120px 96px 150px;display:flex;flex-direction:column;justify-content:center;gap:34px;overflow:hidden;
 background-image:linear-gradient(118deg,transparent 18%,rgba(255,255,255,.6) 34%,rgba(214,220,214,.35) 40%,transparent 52%)}
.s.dark{background:#7E4F57;color:#FBF3EC;background-image:linear-gradient(118deg,transparent 18%,rgba(255,255,255,.10) 34%,transparent 52%)}
.fl{position:absolute;width:330px;opacity:.95;pointer-events:none}.fl.tl{left:0;top:0}.fl.br{right:0;bottom:0;transform:rotate(180deg)}
.dark .fl{opacity:.35}
.vine{position:absolute;left:52px;top:200px;bottom:200px;width:3px;background:rgba(95,116,104,.35)}
.dark .vine{background:rgba(255,240,230,.25)}
h1,h2{font-family:'Anton',sans-serif;font-weight:400;text-transform:uppercase;line-height:1.02;color:#A06A72}
.dark h1,.dark h2{color:#FBF3EC}
h1{font-size:112px}h2{font-size:84px}
.hand{font-family:'Caveat',cursive;font-size:62px;color:#5F7468;line-height:1.05}
.dark .hand{color:#E9C9CE}
.sub{font-size:42px;line-height:1.3;color:#5A524D}.dark .sub{color:#F0DCD8}
.label{align-self:flex-start;font-weight:700;font-size:30px;letter-spacing:.06em;text-transform:uppercase;background:#5F7468;color:#FFF9F3;padding:10px 24px;border-radius:999px}
.body{font-size:46px;line-height:1.38;color:#4A433F}
.chips{display:flex;flex-wrap:wrap;gap:16px}.chip{font-size:32px;font-weight:500;padding:12px 26px;border-radius:999px;border:2px solid #BE9F75;background:#FBF3E6;color:#6E5634}
.foot{position:absolute;left:96px;right:96px;bottom:56px;display:flex;align-items:center;justify-content:space-between;font-size:28px;color:#5F7468;font-weight:500}
.dark .foot{color:#F0DCD8}
.wm{display:flex;align-items:center;gap:12px;font-family:'Fraunces',serif;font-weight:600;font-size:40px}
.wm img{width:46px;height:46px}.wm .h{color:#A06A72}.wm .o{color:#5F7468}
.dark .wm .h{color:#F3D3D8}.dark .wm .o{color:#CFE0D5}
.card{background:rgba(255,255,255,.7);border:3px solid rgba(95,116,104,.28);border-radius:36px;padding:44px 48px;box-shadow:0 18px 40px rgba(90,70,70,.12)}
.pagewrap{display:flex;justify-content:center}.pagewrap img{width:640px;border-radius:16px;box-shadow:0 26px 60px rgba(90,70,70,.28);transform:rotate(-2deg);border:2px solid rgba(255,255,255,.8)}
.center{text-align:center;align-items:center}
ul{list-style:none;padding:0;display:grid;gap:22px}
li{display:grid;grid-template-columns:44px 1fr;gap:18px;font-size:42px;line-height:1.3}
li::before{content:"";width:26px;height:26px;border-radius:50%;margin-top:14px;background:#A06A72;box-shadow:0 0 0 8px rgba(160,106,114,.2)}
li.sm{font-size:36px}
.q{display:grid;gap:12px}.q b{font-size:28px;letter-spacing:.06em;text-transform:uppercase;color:#5F7468}
.bubble{font-size:40px;line-height:1.35;background:#FFFFFF;border:2px solid rgba(160,106,114,.35);border-radius:34px 34px 34px 8px;padding:28px 36px;box-shadow:0 10px 24px rgba(90,70,70,.1)}
.split{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.split .col{border-radius:32px;padding:48px 40px;display:flex;flex-direction:column;gap:24px;min-height:560px}
.split .k{background:rgba(95,116,104,.14)}.split .a{background:rgba(160,106,114,.14)}
.split b{font-size:30px;letter-spacing:.06em;text-transform:uppercase}
.split .k b{color:#5F7468}.split .a b{color:#A06A72}
.split p{font-size:56px;line-height:1.25}
.cta{display:grid;grid-template-columns:470px 1fr;gap:52px;align-items:center}
.cta img{width:470px;border-radius:28px;box-shadow:0 24px 54px rgba(90,70,70,.25)}
.price{font-family:'Anton',sans-serif;font-size:120px;color:#A06A72;line-height:1}
.btn{display:inline-block;background:#A06A72;color:#FFF9F3;font-weight:700;font-size:38px;padding:24px 44px;border-radius:999px}
"""
HEAD = f"""<!DOCTYPE html><html><head><meta charset=utf-8><link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Anton&family=DM+Sans:wght@400;500;700&family=Fraunces:opsz,wght@9..144,600&family=Caveat:wght@600&display=block"><style>{CSS}</style></head><body>"""
def foot(): return f'<div class="foot"><span class="wm"><img src="{LOGO}"><span><span class="h">here</span><span class="o">hold</span></span></span><span>{SHOP}</span></div>'
def slide(s):
    t = s['t']; cls = 's'; inner = ''
    if t == 'hook':
        cls += ''
        inner = f'<p class="hand">{e(s["hand"])}</p><h1>{e(s["title"])}</h1>' + (f'<p class="sub">{e(s["sub"])}</p>' if s.get('sub') else '')
    elif t == 'still':
        cls += ' dark center'
        inner = f'<p class="hand">{e(s["hand"])}</p><h1 style="font-size:100px">{e(s["title"])}</h1>'
    elif t == 'point':
        lab = f'<span class="label">{e(s["label"])}</span>' if s.get('label') else ''
        body = f'<p class="body">{e(s["body"])}</p>' if s.get('body') else ''
        chips = '<div class="chips">' + ''.join(f'<span class="chip">{e(c)}</span>' for c in s.get('chips', [])) + '</div>' if s.get('chips') else ''
        size = '' if s.get('body') else ' style="font-size:104px"'
        inner = f'<div class="card" style="display:flex;flex-direction:column;gap:30px">{lab}<h2{size}>{e(s["title"])}</h2>{body}{chips}</div>'
    elif t == 'page':
        inner = f'<div class="pagewrap"><img src="{img(s["img"])}"></div><div><h2 style="font-size:76px">{e(s["title"])}</h2><p class="sub" style="margin-top:10px">{e(s["sub"])}</p></div>'
        cls += ' center'
    elif t == 'list':
        sm = ' class="sm"' if len(s['items']) > 6 else ''
        inner = f'<h2>{e(s["title"])}</h2><div class="card"><ul>' + ''.join(f'<li{sm}>{e(i)}</li>' for i in s['items']) + '</ul></div>'
    elif t == 'quotes':
        inner = ''.join(f'<div class="q"><b>{e(a)}</b><p class="bubble">“{e(b)}”</p></div>' for a, b in s['items'])
    elif t == 'split':
        inner = (f'<span class="label">{e(s["label"])}</span><h2>{e(s["title"])}</h2>' if s.get('title') else '') + f'<div class="split"><div class="col k"><b>{e(s["left"])}</b><p>{e(s["ltext"])}</p></div><div class="col a"><b>{e(s["right"])}</b><p>{e(s["rtext"])}</p></div></div>'
    elif t == 'cta':
        inner = (f'<div class="cta"><img src="{img(s["img"])}"><div style="display:flex;flex-direction:column;gap:26px"><span class="price">{e(s["price"])}</span>'
                 f'<h2 style="font-size:64px">{e(s["title"])}</h2><p class="sub" style="font-size:36px">{e(s["line"])}</p></div></div>'
                 f'<div style="text-align:center"><span class="btn">{SHOP}</span></div>')
    return f'<div class="{cls}"><img class="fl tl" src="{FLOR}"><img class="fl br" src="{FLOR}">{inner}{foot()}</div>'
pages = {}
for d in DAYS:
    for i, s in enumerate(d['slides'], 1):
        pages[f"{d['date']}/{i:02d}"] = HEAD + slide(s) + '</body></html>'
out = here/'slides'; tmp = here/'.tmp'; tmp.mkdir(exist_ok=True)
for k, v in pages.items():
    (tmp/(k.replace('/', '_') + '.html')).write_text(v)
json.dump(list(pages), open(tmp/'list.json', 'w'))
