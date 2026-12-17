from pathlib import Path
import re
R=Path(__file__).resolve().parents[1]
def edit(f,fn):
 p=R/f;p.write_text(fn(p.read_text(encoding='utf-8')),encoding='utf-8')
edit('public/js/i18n/core.js',lambda s: s.replace('млн.','مليون').replace('`${n}${NB}сек`','`${n}${NB}ث`').replace('`${n}${NB}мин`','`${n}${NB}د`').replace('`${n}${NB}ч`','`${n}${NB}س`').replace("`${n}${NB}${n === 1 ? 'ден' : 'дни'}`",'`${n}${NB}يوم`'))
edit('public/js/i18n/core.js',lambda s:re.sub(r"(export function ordinal\(.*?if \(cur === 'ar'\) \{).*?\n  \}",r"\1\n    return fmtNum(v);\n  }",s,flags=re.S))
edit('server/multi.js',lambda s:s.replace('/i18n/bg/','/i18n/ar/').replace('manifest.bg.','manifest.ar.').replace("'bg'","'ar'").replace('/bg/i','/ar/i'))
# Ensure boot direction responds immediately to either language button.
edit('public/index.html',lambda s:s.replace('document.documentElement.lang = l;',"document.documentElement.lang = l; document.documentElement.dir = l === 'ar' ? 'rtl' : 'ltr';"))
