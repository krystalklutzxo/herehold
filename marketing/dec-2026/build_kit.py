"""Build kit/index.html: the phone-friendly posting kit for Dec 16-30."""
import json, pathlib, shutil, sys, datetime as dt
here = pathlib.Path(__file__).parent; sys.path.insert(0, str(here))
from content import DAYS, URL
kit = here/'kit'; shutil.rmtree(kit, ignore_errors=True); shutil.copytree(here/'slides', kit/'slides')
DRIVE = "https://drive.google.com/drive/folders/1QuFcgW1UYiDWtRwBBpw00HLadWnG-FuO"
days = []
for d in DAYS:
    date = dt.date.fromisoformat(d['date']); tags = ' '.join(d['tags'])
    link = URL.get(d['product'] or 'shop', URL['shop'])
    fb = d['fb'] + ('\n' + link if d['product'] else '')
    if d.get('fb_ps'): fb += '\n\n' + d['fb_ps']
    days.append(dict(id=d['date'], dow=date.strftime('%A'), md=date.strftime('%b %-d'), kind=d['kind'], title=d['title'],
        slides=[f"slides/{d['date']}/{i:02d}.jpg" for i in range(1, len(d['slides'])+1)],
        cap={'Instagram': d['ig'] + '\n\n' + tags, 'Facebook': fb + '\n\n' + ' '.join(d['tags'][:2]), 'TikTok': d['tt'] + ' ' + tags}))
tpl = (here/'kit_template.html').read_text()
(kit/'index.html').write_text(tpl.replace('__DATA__', json.dumps(days, ensure_ascii=False).replace('</', '<\\/')).replace('__DRIVE__', DRIVE))
print('ok', len(days))
