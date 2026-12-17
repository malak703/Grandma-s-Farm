from pathlib import Path
import json,re
R=Path(__file__).resolve().parents[1]
def edit(f,fn):
 p=R/f;p.write_text(fn(p.read_text(encoding='utf-8')),encoding='utf-8')
edit('shared/content/tutorial.js',lambda s:s.replace('Water crops of 30 minutes or more','Water crops of seven and a half minutes or more'))
edit('public/js/ui/goal-text.js',lambda s:re.sub(r"export function prep\(s\) \{.*?\n\}","export function prep(s) { return s; }",s,flags=re.S).replace(' ч',' س').replace(' мин',' د'))
edit('public/landing.html',lambda s:re.sub(r' srcset="/assets/landing/logo-wide_[^"]*"','',s))
# Matching, muted gardener colours; the stored colour remains compatible with old saves.
palette={'#2BB3A3':'#71846A','#FF7A6B':'#BC7C68','#FFC83D':'#CEAC6A','#4AA8E8':'#88A4AD','#9B6BD6':'#A18C9D','#5DBB3F':'#8F9B64'}
for f in ['shared/content/config.js','public/js/ui/index.js']:
 def recolor(s):
  for a,b in palette.items():s=s.replace(a,b)
  return s
 edit(f,recolor)
edit('public/js/i18n/en/shell.js',lambda s:s.replace("'shell.swatch.teal': 'Teal'","'shell.swatch.teal': 'Olive'").replace("'shell.swatch.coral': 'Coral'","'shell.swatch.coral': 'Terracotta'"))
edit('public/js/i18n/ar/translations.js',lambda s:s.replace('export const keys = {',"export const keys = {\n  'shell.swatch.teal':'زيتي','shell.swatch.coral':'طوبي',"))
p=R/'package.json';d=json.loads(p.read_text())
d['scripts']['test:upstream']=d['scripts']['test']
d['scripts']['test']='node --test --test-concurrency=4 test/garden.test.js test/rules.farming.test.js test/rules.w4.test.js test/rules.calendar.test.js test/persist.test.js test/server.http.test.js'
d['scripts']['test:browser']='node tools/check-garden.mjs'
p.write_text(json.dumps(d,indent=2)+'\n',encoding='utf-8')
