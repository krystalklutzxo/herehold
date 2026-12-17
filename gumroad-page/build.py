"""Build the Gumroad store pages. Every image is inlined, so each page is self-contained.
Writes index.html (Home), about.html, faq.html, license.html, plus custom_html/<page>.html:
the same pages as a fragment (fonts, styles and body only) for the custom_html API."""
import base64, json, pathlib, re, sys
here = pathlib.Path(__file__).parent; repo = here.parent
sys.path.insert(0, str(here))
from pages import PAGES, URLS
imgs = {'logo': here/'assets/logo.webp', 'floral': here/'assets/floral.webp'}
for k in ['survival_0', 'survival_5', 'survival_17', 'reset5_0', 'reset5_1']:
    imgs[k] = repo/f'images/pages/{k}.webp'
for k, slug in {'bundle': 'ultimate-emotional-organization-bundle', 'overthinking': 'overthinking-survival-guide',
                'stillwithme': 'still-with-me', 'reset30': '30-day-personal-reset-challenge',
                'selfworth': 'self-worth-journal', 'boundary': 'boundary-text-message-pack',
                'planner': 'life-reset-planner'}.items():
    imgs[k] = repo/f'images/gumroad/herehold-{slug}-thumbnail-600.webp'
def fill(s):
    def sub(m):
        k = m.group(1)
        if k.startswith('url_'): return URLS[k[4:]]
        return 'data:image/webp;base64,' + base64.b64encode(imgs[k].read_bytes()).decode()
    return re.sub(r'\{\{(\w+)\}\}', sub, s)
src = (here/'page.src.html').read_text()
SUBNAV = ('<nav class="nav" aria-label="Store">\n<a href="{{url_home}}#shop">Shop</a>\n<a href="{{url_about}}" class="opt">About</a>\n'
          '<a href="{{url_faq}}">Questions</a>\n')
def subpage(p):
    s = re.sub(r'<title>.*?</title>', f'<title>{p["title"]}</title>', src)
    s = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{p["desc"]}">', s)
    s = s.replace('<a class="skip" href="#shop">Skip to the shop</a>', '<a class="skip" href="#top">Skip to content</a>')
    s = s.replace('href="#top" aria-label="Herehold, back to top"', 'href="{{url_home}}" aria-label="Herehold home"')
    s = re.sub(r'<nav class="nav" aria-label="Page">.*?(?=<button class="theme")', SUBNAV, s, flags=re.S)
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
