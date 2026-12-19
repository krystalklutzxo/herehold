"""Build the Gumroad store pages. Every image is inlined, so each page is self-contained.
Writes index.html (Home), about.html, faq.html, license.html, plus custom_html/<page>.html:
the same pages as a fragment (fonts, styles and body only) for the custom_html API."""
import base64, json, pathlib, re, sys
here = pathlib.Path(__file__).parent; repo = here.parent
sys.path.insert(0, str(here))
from pages import PAGES, URLS
imgs = {'logo': here/'assets/logo.webp', 'floral': here/'assets/floral.webp'}
imgs['living'] = repo/'images/gumroad/herehold-living-life-on-your-terms-thumbnail-600.webp'; imgs['coffee'] = here/'assets/products/coffee-sq.webp'
for k in ['survival_0', 'survival_5', 'survival_17', 'reset5_0', 'reset5_1']:
    imgs[k] = repo/f'images/pages/{k}.webp'
for k, slug in {'bundle': 'ultimate-emotional-organization-bundle', 'overthinking': 'overthinking-survival-guide',
                'stillwithme': 'still-with-me', 'reset30': '30-day-personal-reset-challenge',
                'selfworth': 'self-worth-journal', 'boundary': 'boundary-text-message-pack',
                'planner': 'life-reset-planner'}.items():
    imgs[k] = repo/f'images/gumroad/herehold-{slug}-thumbnail-600.webp'
def fill(s, urls=URLS):
    def sub(m):
        k = m.group(1)
        if k.startswith('url_'): return urls[k[4:]]
        return 'data:image/webp;base64,' + base64.b64encode(imgs[k].read_bytes()).decode()
    return re.sub(r'\{\{(\w+)\}\}', sub, s)
src = (here/'page.src.html').read_text()
SUBNAV = ('<nav class="nav" aria-label="Store">\n<a href="{{url_home}}#shop">Shop</a>\n<a href="{{url_about}}" class="opt">About</a>\n'
          '<a href="{{url_faq}}">Questions</a>\n')
# herehold.com copies: same pages, linked to the website instead of the Gumroad store
SITE_URLS = {'home': '/', 'about': '/about.html', 'faq': '/faq.html', 'license': '/license.html'}
SITE_NAV = ('<nav class="nav" aria-label="Site">\n<a href="/#shop">Shop</a>\n<a href="/guides.html" class="opt">Inside the guides</a>\n'
            '<a href="/about.html" class="opt">About</a>\n<a href="/faq.html">Questions</a>\n')
def subpage(p, nav=SUBNAV):
    s = re.sub(r'<title>.*?</title>', f'<title>{p["title"]}</title>', src)
    s = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{p["desc"]}">', s)
    s = s.replace('<a class="skip" href="#shop">Skip to the shop</a>', '<a class="skip" href="#top">Skip to content</a>')
    s = s.replace('href="#top" aria-label="Herehold, back to top"', 'href="{{url_home}}" aria-label="Herehold home"')
    s = re.sub(r'<nav class="nav" aria-label="Page">.*?(?=<button class="theme")', nav, s, flags=re.S)
    s = re.sub(r'(<main class="vined" id="top">).*?(</main>)', lambda m: m.group(1) + p['body'] + m.group(2), s, flags=re.S)
    return s
out = {'index': src, **{k: subpage(v) for k, v in PAGES.items()}}
(here/'custom_html').mkdir(exist_ok=True)
for name, s in out.items():
    s = fill(s)
    (here/f'{name}.html').write_text(s)
    style = re.search(r'<style>(.*?)</style>', s, re.S).group(1)
    font = re.search(r'<link rel="stylesheet"[^>]*>', s).group(0)
    body = re.search(r'<body>(.*)</body>', s, re.S).group(1).strip()
    frag = f'{font}\n<style>{style}</style>\n{body}'
    (here/f'custom_html/{name}.html').write_text(frag)
    json.dump({'custom_html': frag}, open(here/f'custom_html/{name}.json', 'w'))
    print(f'{name}.html: {len(s)//1024} KB')

(here/'site').mkdir(exist_ok=True)
for k, v in PAGES.items():
    s = fill(subpage(v, SITE_NAV), SITE_URLS)
    s = s.replace('<a href="https://herehold.com">herehold.com</a>', '<a href="/">Home</a>')
    (here/f'site/{k}.html').write_text(s)
    print(f'site/{k}.html')

# ---- One landing page per product, built from the guide sections on herehold.com/guides.html ----
PRODUCT_SLUGS = {'overthinking': 'overthinking', 'life-reset': 'life-reset', 'boundaries': 'boundaries',
                 'self-worth': 'self-worth', '30-day': '30-day', 'still-with-me': 'still-with-me',
                 'free-reset': 'free-reset', 'bundle': 'bundle',
                 'living': 'living-on-your-terms', 'coffee': 'coffee'}
IN_BUNDLE = ['overthinking', 'life-reset', 'boundaries', 'self-worth', '30-day']
LP_CSS = """
.lp .head{display:grid;grid-template-columns:36px minmax(0,1fr);gap:14px;align-items:start;max-width:860px}
.lp .bloom{width:36px;height:36px;margin-top:10px}
.lp h1{font-size:clamp(42px,5.6vw,76px)}
.facts{display:flex;gap:10px;flex-wrap:wrap}
.g-grid,.bundle-cta{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:center;position:relative;z-index:1}
.g-copy{display:flex;flex-direction:column;gap:18px}
.g-lead{color:var(--soft);font-size:18px}
.g-pages{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.g-pages.n2{grid-template-columns:repeat(2,minmax(0,1fr));max-width:460px;justify-self:center}
.g-pages img{width:100%;border-radius:8px;box-shadow:0 12px 28px rgba(0,0,0,.18)}
.g-pages img:nth-child(2){transform:translateY(-18px)}
.g-grid>.cover{border-radius:16px;box-shadow:0 16px 36px rgba(0,0,0,.2)}
.bundle-cta>img{border-radius:16px;box-shadow:0 16px 36px rgba(0,0,0,.2)}
.jump{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:14px}
.jchip{display:flex;flex-direction:column;gap:8px;text-decoration:none;color:var(--ink);font-weight:700;font-size:15px;line-height:1.3}
.jchip img{aspect-ratio:1/1;object-fit:cover;border-radius:14px}
.jchip:hover span{color:var(--rose)}
@media (max-width:760px){.g-grid,.bundle-cta{grid-template-columns:minmax(0,1fr)}.g-pages img:nth-child(2){transform:none}}
"""
gsrc = (repo/'guides.html').read_text()
secs = dict(re.findall(r'<section class="band[^"]*guide" id="([^"]+)"[^>]*>(.*?)</section>', gsrc, re.S))
chips = dict(re.findall(r'<a class="jchip" href="#([^"]+)">(.*?)</a>', gsrc, re.S))
bundle_sec = re.search(r'<section class="band alt sheen" id="bundle"[^>]*>(.*?)</section>', gsrc, re.S).group(1)
def inline_imgs(s):
    return re.sub(r'src="((?:images|gumroad-page/assets)/[^"]+\.webp)"', lambda m: 'src="data:image/webp;base64,' +
                  base64.b64encode((repo/m.group(1)).read_bytes()).decode() + '"', s)
def lp_url(k): return URLS['home'] + '/' + PRODUCT_SLUGS[k]
GOOD = ('<section class="band alt"><div class="wrap prose">\n<h2>Good to know</h2>\n<ul class="ticks">'
        '<li><span><b>Instant download.</b> Your guide arrives right after checkout and stays in your Gumroad Library.</span></li>'
        '<li><span><b>Type or print.</b> Fill it in on a tablet or computer, or print the pages you need.</span></li>'
        '<li><span><b>For you to keep.</b> Personal use, as many times as you like. <a href="{{url_license}}">Read the license</a>.</span></li>'
        '<li><span><b>Questions?</b> <a href="{{url_faq}}">See the answers</a> or email <a href="mailto:herehold@herehold.com">herehold@herehold.com</a>.</span></li>'
        '</ul>\n{extra}</div></section>\n')

def _hero(id_, h1, sub, chips, lead, ticks, buy, img, alt):
    c = ''.join(f'<span class="chip">{x}</span>' for x in chips)
    t = ''.join(f'<li><span>{x}</span></li>' for x in ticks)
    return (f'<section class="band sheen lp">\n<img class="flor tl" src="{{{{floral}}}}" alt="" aria-hidden="true">'
            f'<div class="wrap g-grid">\n<div class="g-copy">\n<div class="head" style="margin-bottom:0"><svg class="bloom" viewBox="0 0 36 36" aria-hidden="true"><use href="#bl"/></svg>'
            f'<div><h1 id="{id_}-h">{h1}</h1><p>{sub}</p></div></div>\n<div class="facts">{c}</div>\n<p class="g-lead">{lead}</p>\n'
            f'<ul class="ticks">{t}</ul>\n<div class="btns">{buy}<a class="btn ghost" href="{{{{url_home}}}}#shop">See all guides</a></div>\n</div>\n'
            f'<img class="cover" src="{img}" alt="{alt}" width="600" height="600" loading="lazy">\n</div></section>\n')
# Wording below is taken from each product's own Gumroad listing (Dec 19).
EXTRA = {
 'living': _hero('living', 'Living Life on Your Terms', 'The Invisible Illness &amp; Disability Survival Guide',
   ['118 pages', 'Illustrated', 'Fillable PDF'],
   'A practical, compassionate guide for navigating everyday life with an invisible illness, neurological condition, disability or acquired brain injury: affordable accessibility hacks, energy-saving strategies, cognitive tools, home adaptations, emotional support and worksheets to help you build a life that works with your body, not against it.',
   ['<b>The main guide:</b> ten parts, from understanding your new normal to building a life that works for you',
    '<b>The Everyday Hack Library:</b> 20 simple, low-cost adaptations, plus illustrated hacks for grips, door handles, cupboards, jars and shower chairs',
    '<b>Home and safety:</b> a home accessibility audit, bathroom checklist, fall prevention, emergency contact plan and medical information card',
    '<b>Brain and energy tools:</b> the Everything Note, energy budget, spoon theory, a symptom and energy tracker, and a cognitive toolkit',
    '<b>Appointment preparation worksheets</b> and scripts for when your symptoms are dismissed',
    '<b>A 30-Day Accessibility Reset</b> with a checkbox for every day',
    '<b>Seven bonus worksheets,</b> a personal resource directory and a list of trusted organizations'],
   '<a class="btn" href="https://herehold.gumroad.com/l/LivingLifeOnYourTerms">Buy on Gumroad · $19</a>',
   'images/gumroad/herehold-living-life-on-your-terms-thumbnail-600.webp', 'Cover of Living Life on Your Terms')
  + GOOD.replace('{extra}', '<p class="note">For anyone living with MS, cerebral palsy, Moyamoya, a stroke or brain injury, chronic fatigue or pain, neuropathy, an autoimmune illness, mobility limits or any invisible illness that affects daily life, and for the caregivers, family and partners who want to understand. An educational and personal-support resource, not medical advice or a substitute for care from qualified healthcare professionals. Seek emergency care for sudden neurological symptoms.</p>\n'),
 'coffee': _hero('coffee', 'Coffee for a Boss', 'Buy the one-person team behind Herehold a coffee.',
   ['Pay what you want', 'From $3', 'Printable thank-you'],
   'Herehold is one person building calm, fillable guides for people rebuilding their emotional life on their own terms. If a guide helped you, or you just believe in what we’re making, you can buy the boss a coffee.',
   ['<b>Time to make the next guide:</b> every cup buys a little more time to write, design and test new Herehold workbooks.',
    '<b>Pay what feels right:</b> start at $3, or choose any amount you like. Every amount is appreciated.',
    '<b>A thank-you in your inbox:</b> a one-page printable note arrives the moment you check out.'],
   '<a class="btn" href="https://herehold.gumroad.com/l/CoffeeForABoss">Buy the boss a coffee · from $3</a>',
   'gumroad-page/assets/products/coffee.webp', 'Coffee for a Boss')
  + '<section class="band alt"><div class="wrap prose">\n<h2>Looking for a guide instead?</h2>\n<p>This isn’t a guide or a workbook. It’s a thank-you that keeps a small brand going. For a guide, start with the <a href="{{url_home}}/free-reset">free 5-Minute Reset</a>, or get every core guide in <a href="{{url_home}}/bundle">the Ultimate Emotional Organization Bundle</a> for $27.</p>\n<p class="note">Questions? <a href="{{url_faq}}">See the answers</a> or email <a href="mailto:herehold@herehold.com">herehold@herehold.com</a>.</p>\n</div></section>\n',
}

def lp_body(k):
    if k in EXTRA:
        return EXTRA[k]
    if k == 'bundle':
        inner = bundle_sec.replace('<h2 id="bundle-h">Want them all?</h2>', '<h1 id="bundle-h">The Ultimate Emotional Organization Bundle</h1>')
        inner = inner.replace('href="/#shop">Back to the shop', 'href="{{url_home}}#shop">See all guides')
        hero = f'<section class="band sheen lp">\n<img class="flor tl" src="{{{{floral}}}}" alt="" aria-hidden="true">{inner}</section>\n'
        grid = ''.join(f'<a class="jchip" href="{lp_url(c)}">{chips[c]}</a>' for c in IN_BUNDLE)
        extra = f'<h2>What’s inside</h2>\n<nav class="jump" aria-label="Guides in the bundle">{grid}</nav>\n'
        return hero + GOOD.replace('{extra}', extra)
    inner = re.sub(r'<h2 id="([^"]+)">(.*?)</h2>', r'<h1 id="\1">\2</h1>', secs[k], count=1)
    inner = inner.replace('href="#top">Back to all guides', 'href="{{url_home}}#shop">See all guides')
    hero = f'<section class="band sheen lp">\n<img class="flor tl" src="{{{{floral}}}}" alt="" aria-hidden="true">{inner}</section>\n'
    extra = (f'<p class="note">This guide is also in <a href="{lp_url("bundle")}">the Ultimate Emotional Organization Bundle</a>: '
             'five guides, $50 separately, $27 together.</p>\n') if k in IN_BUNDLE else ''
    return hero + GOOD.replace('{extra}', extra)
def strip_tags(s): return re.sub(r'<[^>]+>', '', s).strip()
(here/'products').mkdir(exist_ok=True); (here/'custom_html/products').mkdir(exist_ok=True)
for k in PRODUCT_SLUGS:
    body = lp_body(k)
    name = strip_tags(re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S).group(1))
    desc = strip_tags(re.search(r'<div><h1.*?</h1><p>(.*?)</p>', body, re.S).group(1))
    s = subpage({'title': f'{name} · Herehold', 'desc': desc, 'body': body})
    s = s.replace('</style>', LP_CSS + '</style>', 1)
    s = inline_imgs(fill(s))
    (here/f'products/{k}.html').write_text(s)
    style = re.search(r'<style>(.*?)</style>', s, re.S).group(1)
    font = re.search(r'<link rel="stylesheet"[^>]*>', s).group(0)
    b = re.search(r'<body>(.*)</body>', s, re.S).group(1).strip()
    (here/f'custom_html/products/{k}.html').write_text(f'{font}\n<style>{style}</style>\n{b}')
    print(f'products/{k}.html: {len(s)//1024} KB  ({name})')
