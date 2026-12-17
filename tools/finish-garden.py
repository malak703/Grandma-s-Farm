from pathlib import Path
import json, re
R=Path(__file__).resolve().parents[1]
def edit(f,fn):
 p=R/f;p.write_text(fn(p.read_text(encoding='utf-8')),encoding='utf-8')
for p in (R/'public/js/i18n/en').glob('*.js'):
 (R/'public/js/i18n/ar'/p.name).write_text(f"import en from '../en/{p.name}';\nimport {{ catalog }} from './translations.js';\nexport default catalog(en);\n",encoding='utf-8')
edit('public/js/main.js',lambda s:s.replace("    ui.init(store, view, controller);", "    ui.init(store, view, controller);\n    const { installGardenStory } = await import('./garden-story.js');\n    installGardenStory(store);"))
edit('public/index.html',lambda s:s.replace('<script type="module" src="/js/garden-story.js"></script>',''))
# The previous raster wordmark contains the upstream name. Replace visible logos with live accessible type.
edit('public/index.html',lambda s:re.sub(r'(<h1 class="boot-title">).*?(</h1>)',r'\1<span class="garden-wordmark"><small>A story to grow into</small>Grandma’s<br>Last Garden</span>\2',s,flags=re.S))
for f in ['public/js/ui/index.js','public/landing.html']:
 edit(f,lambda s:s.replace('/assets/art/logo.webp','/assets/art/garden-logo.svg').replace('/assets/art/logo.png','/assets/art/garden-logo.svg'))
# Runtime localization and identity are separate from the original game's browser storage.
edit('public/js/i18n/core.js',lambda s:s.replace("const NUM_LOCALE = { en: 'en-US', ar: 'ar-EG' };", "const NUM_LOCALE = { en: 'en-US', ar: 'ar-EG' };"))
# The opening quest should agree with the new pacing and inherited-garden story.
edit('shared/content/story.js',lambda s:s.replace('Wheat grows in a minute','Wheat grows in fifteen seconds').replace('The farm is yours now. Both of you. I always hoped it would be, and the old place has been waiting a ', 'The key beneath the flowerpot is yours now. I left my letters among the seeds, and this garden has waited a ').replace('long time for some laughter.', 'long time for your footsteps.'))
edit('shared/content/tutorial.js',lambda s:s.replace('one minute','fifteen seconds').replace('a minute','fifteen seconds'))
# Explicit per-track format allows the original, locally composed WAV score to play on every browser.
edit('public/js/audio.js',lambda s:s.replace('${encodeURIComponent(t.file)}.${fmt}', '${encodeURIComponent(t.file)}.${t.format || fmt}'))

names='''wheat|قمح
carrot|جزر
corn|ذرة
strawberry|فراولة
potato|بطاطس
sugarcane|قصب السكر
tomato|طماطم
cotton|قطن
sunflower|عباد الشمس
rice|أرز
pepper|فلفل
pumpkin|قرع
blueberry|توت أزرق
raspberry|توت العليق
cabbage|كرنب
oats|شوفان
coffee|حبوب البن
paprika|بابريكا
savory|زعتر بري
lavender|خزامى
chili|فلفل حار
cumin|كمون
onion|بصل
watermelon|بطيخ
rose|ورد
apple_tree|شجرة تفاح
cherry_tree|شجرة كرز
peach_tree|شجرة خوخ
plum_tree|شجرة برقوق
olive_tree|شجرة زيتون
maple_tree|شجرة قيقب
cocoa_tree|شجرة كاكاو
fig_tree|شجرة تين
almond_tree|شجرة لوز
walnut_tree|شجرة جوز
pear_tree|شجرة كمثرى
lemon_tree|شجرة ليمون
orange_tree|شجرة برتقال
pine_tree|شجرة صنوبر
chicken|دجاجة
cow|بقرة
sheep|خروف
goat|ماعز
pig|خنزير
duck|بطة
horse|حصان
alpaca|ألبكة
rabbit|أرنب
quail|سمان
bison|بيسون
bee|نحلة
dog|كلب
cat|قطة
coop|حظيرة الدجاج
feed_mill|مطحنة العلف
windmill|طاحونة الهواء
barn|المخزن
farmhouse|بيت الجدة
well|البئر
mailbox|صندوق الرسائل
market_stand|بسطة السوق
order_board|لوحة الطلبات
sunset_bench|مقعد الغروب
plot|قطعة زراعية
egg|بيضة
milk|حليب
wool|صوف
flour|دقيق
bread|خبز
chicken_feed|علف الدجاج
cow_feed|علف الأبقار
wood|خشب
stone|حجر
plank|لوح خشبي
planks|ألواح خشبية
compost|سماد عضوي
fertilizer|سماد
bakery|المخبز
dairy|معمل الألبان
jam_kitchen|مطبخ المربى
compost_bin|صندوق السماد
watering_can|إبريق الري
sickle|المنجل
seed_bag|كيس البذور
hand|اليد
hammer|المطرقة
axe|الفأس
basket|السلة
feed_scoop|مغرفة العلف
hazel|الجدة هازل
mabel|مابل
fern|فيرن
juniper|جونيبَر
picket_fence|سياج خشبي
dirt_path|ممر ترابي
weeds|أعشاب برية
rock|صخرة
stump|جذع شجرة
log|قطعة خشب
home|حديقة الجدة
'''
d={}
for row in names.strip().splitlines():
 k,v=row.split('|');d[k]={'name':v,'pl':v,'count':v,'def':v,'defObj':v,'plDef':v}
(R/'public/js/i18n/ar/names.js').write_text('export default '+json.dumps(d,ensure_ascii=False,indent=2)+';\n',encoding='utf-8')
(R/'public/assets/art/garden-logo.svg').write_text('''<svg xmlns="http://www.w3.org/2000/svg" width="700" height="260" viewBox="0 0 700 260"><path d="M350 45q-45-32-50-8t50 8q45-32 50-8t-50 8" fill="#b4c496"/><text x="350" y="115" text-anchor="middle" fill="#fff5db" stroke="#38472d" stroke-width="1" paint-order="stroke" font-family="Georgia,serif" font-size="66">Grandma’s</text><text x="350" y="190" text-anchor="middle" fill="#fff5db" stroke="#38472d" stroke-width="1" paint-order="stroke" font-family="Georgia,serif" font-size="70">Last Garden</text><path d="M230 218h240" stroke="#d2a15c" stroke-width="2"/></svg>''',encoding='utf-8')
