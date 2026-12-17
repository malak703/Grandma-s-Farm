from pathlib import Path
import json, re

ROOT = Path(__file__).resolve().parents[1]
def edit(path, fn):
    p = ROOT / path
    p.write_text(fn(p.read_text(encoding='utf-8')), encoding='utf-8')

# Keep the upstream copyright and asset credits. This fork owns its saves and browser settings.
for folder in ['public', 'shared', 'server']:
    for p in (ROOT / folder).rglob('*'):
        if p.suffix not in ['.js', '.html', '.webmanifest', '.css']: continue
        if '/i18n/bg/' in p.as_posix(): continue
        s = p.read_text(encoding='utf-8')
        s = s.replace('Harness Hollow', 'Grandma’s Last Garden').replace('Harvest Hollow', 'Grandma’s Last Garden')
        s = s.replace("hh.", "glg.")
        if folder == 'public':
            s = s.replace("'bg'", "'ar'").replace('"bg"', '"ar"').replace('./bg/', './ar/')
            s = s.replace('manifest.bg.', 'manifest.ar.').replace('bg-BG', 'ar-EG').replace('/^bg', '/^ar')
            s = s.replace('Български', 'العربية').replace('?lang=bg', '?lang=ar')
        p.write_text(s, encoding='utf-8')

edit('public/js/i18n/core.js', lambda s: re.sub(r'\bbg\b', 'ar', s).replace('BG', 'AR').replace('Bulgarian', 'Arabic').replace("document.documentElement.lang = l;", "document.documentElement.lang = l;\n    document.documentElement.dir = l === 'ar' ? 'rtl' : 'ltr';"))
edit('public/js/i18n/names.js', lambda s: s.replace('modNames.bg', 'modNames.ar'))
edit('shared/content/config.js', lambda s: s.replace('coins: 300,', 'coins: 1500,').replace('acorns: 5,', 'acorns: 15,'))
# Apply tuning before registry validation/hash, leaving generated economy source tables intact.
edit('shared/content/index.js', lambda s: s.replace("import { CROPS } from './crops.js';", "import { CROPS as BASE_CROPS } from './crops.js';\nimport { GARDEN_PACING } from './garden.js';\nconst CROPS = BASE_CROPS.map(c => ({ ...c, growMs: Math.max(15000, Math.round(c.growMs * GARDEN_PACING.cropTimeScale)) }));"))
edit('server/config.js', lambda s: s.replace('? port : 3300', '? port : 3310'))
for name in ['index.html', 'landing.html']:
    edit('public/' + name, lambda s: s.replace('</head>', '<link rel="stylesheet" href="/css/garden.css">\n</head>').replace("document.documentElement.lang = L;", "document.documentElement.lang = L; document.documentElement.dir = L === 'ar' ? 'rtl' : 'ltr';"))
edit('public/index.html', lambda s: re.sub(r"var T = \{ en:.*?\};", "var T = { en: 'Opening Grandma’s garden…', ar: 'نفتح بوابة حديقة جدتي…' };", s).replace('<body>', '<body>\n<script type="module" src="/js/garden-story.js"></script>'))
pkg = json.loads((ROOT/'package.json').read_text())
pkg['name'] = 'grandmas-last-garden'
pkg['description'] = 'Restore an inherited garden, discover Grandma’s letters, and bring a village together. English and Arabic.'
pkg['scripts']['start'] = 'node server/garden-start.js'
pkg['scripts']['dev'] = 'node --watch server/garden-start.js'
(ROOT/'package.json').write_text(json.dumps(pkg, indent=2)+'\n')
lock = json.loads((ROOT/'package-lock.json').read_text())
lock['name'] = pkg['name']; lock['packages']['']['name'] = pkg['name']
(ROOT/'package-lock.json').write_text(json.dumps(lock, indent=2)+'\n')
for filename in ['manifest.webmanifest', 'manifest.bg.webmanifest']:
    p = ROOT/'public'/filename
    d = json.loads(p.read_text(encoding='utf-8'))
    d.update(name='Grandma’s Last Garden', short_name='Grandma’s Garden', theme_color='#53634b', background_color='#f5efdf')
    if '.bg.' in filename:
        d.update(name='حديقة جدتي الأخيرة', short_name='حديقة جدتي', lang='ar', dir='rtl')
        p = ROOT/'public/manifest.ar.webmanifest'
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding='utf-8')
