"""Build index.html for the Gumroad custom page: inline every image so the page is self-contained."""
import base64, pathlib, re
here = pathlib.Path(__file__).parent
repo = here.parent
imgs = {
    'logo': here / 'assets/logo.webp',
    'floral': here / 'assets/floral.webp',
    'survival_0': repo / 'images/pages/survival_0.webp',
    'survival_5': repo / 'images/pages/survival_5.webp',
    'survival_17': repo / 'images/pages/survival_17.webp',
    'reset5_0': repo / 'images/pages/reset5_0.webp',
    'reset5_1': repo / 'images/pages/reset5_1.webp',
}
g = repo / 'images/gumroad'
for k, slug in {'bundle': 'ultimate-emotional-organization-bundle', 'overthinking': 'overthinking-survival-guide',
                'stillwithme': 'still-with-me', 'reset30': '30-day-personal-reset-challenge',
                'selfworth': 'self-worth-journal', 'boundary': 'boundary-text-message-pack',
                'planner': 'life-reset-planner'}.items():
    imgs[k] = g / f'herehold-{slug}-thumbnail-600.webp'
src = (here / 'page.src.html').read_text()
def sub(m):
    p = imgs[m.group(1)]
    return 'data:image/webp;base64,' + base64.b64encode(p.read_bytes()).decode()
out = re.sub(r'\{\{(\w+)\}\}', sub, src)
(here / 'index.html').write_text(out)
print(f'index.html: {len(out)/1024:.0f} KB')
