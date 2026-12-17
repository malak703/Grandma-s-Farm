from pathlib import Path
import re,json
R=Path(__file__).resolve().parents[1]
def edit(f,fn):
 p=R/f;p.write_text(fn(p.read_text(encoding='utf-8')),encoding='utf-8')
edit('shared/content/upgrades.js',lambda s:s.replace('A copper bucket: watering saves 10 % more time (crops 25 %, trees 30 %)','A copper bucket: watering saves 7.5 % more time (crops 22.5 %, trees 27.5 %)').replace("name: 'Striped Awning', unlock: 11, coins: 13_000, items: { planks: 3 }", "name: 'Linen Market Canopy', unlock: 3, coins: 650, items: {}").replace("name: 'Chalkboard & Scales', unlock: 15, coins: 28_000", "name: 'Village Produce Counter', unlock: 7, coins: 4200").replace("name: 'Flower Cart', unlock: 21, coins: 52_000", "name: 'Rose & Herb Cart', unlock: 12, coins: 14000"))
edit('public/js/i18n/en/shell.js',lambda s:s.replace('export default {',"export default {\n  'garden.title': 'Grandma’s Last Garden',\n  'garden.tagline': 'A story to grow into',"))
edit('public/js/i18n/ar/translations.js',lambda s:s.replace('export const keys = {',"""export const keys = {
  'garden.title':'حديقة جدتي الأخيرة','garden.tagline':'حكاية تنمو معك',
  'goals.j.tab.stats':'الصداقة','goals.j.stats.sub':'تقدّمك وذكرياتك مع صديق: المحاصيل والهدايا واللحظات المشتركة. يمكنك اللعب وحدك أيضًا.',
  'shell.slot.who':'من سيعود إلى حديقة الجدة؟','shell.slot.pickOne':'تركت لك جدتك مفتاحًا وعلبة مدخرات ورسائل بين البذور. اختر شخصيتك. يستطيع صديقك الانضمام لاحقًا.',
  'moments.coach.grandma':'جدتي هازل','moments.coach.choose':'ابدأ من حيث تحب: ازرع القمح أو نظّف الأعشاب في الساحة.',
  'moments.coach.go':'لنبدأ!','moments.coach.nameIt':'اختر اسمًا','moments.coach.menu':'خيارات الدليل','moments.coach.more':'خيارات أخرى للدليل','moments.coach.moreTip':'تخطَّ الدليل أو بدّل الخطوة أو أخفه','moments.coach.skip':'تخطّي هذه الخطوة','moments.coach.swapAnimals':'العناية بالحيوانات بدلًا من ذلك','moments.coach.swapFields':'العمل في الحقول بدلًا من ذلك','moments.coach.hide':'إخفاء الدليل الآن','moments.coach.end':'أعرف الزراعة: إنهاء الدليل','moments.coach.waiting':'{said} (عند بلوغ المستوى {level})',
  'moments.track.fields':'الحقول','moments.track.barnyard':'الحظيرة','moments.track.start':'أهلًا بك','moments.track.choose':'الخطوات الأولى','moments.lvl.label':'مستوى المزرعة {level}!','moments.lvl.word':'مستوى جديد!','moments.lvl.farm':'مستوى المزرعة {level}','moments.lvl.coins':' · +{n} عملة','moments.lvl.acorns':' · +{n} ثمرة بلوط','moments.tour.newAt':'جديد في المستوى {level}','moments.tour.gift':'هدية المستوى {level}','moments.showMe':'أرني','moments.gotIt':'فهمت','moments.quest.done':'اكتملت المهمة!','moments.quest.letter':'رسالة من جدتي.','moments.quest.read':'اقرأها','moments.quest.coins':'{n} عملة',
  'goals.j.stats.we':'ما أنجزناه','goals.j.stats.twoOfYou':'أصدقاء الحديقة','goals.j.stats.person':'المستوى {level} · {n} قلب','goals.j.stats.pair':'{a} و{b}','goals.j.stats.letters':'رسائل الصداقة','goals.j.stats.hint':'تُحفظ إنجازات كل لاعب هنا. تنمو الصداقة بالهدايا والمساعدة والعمل معًا.',
  'goals.j.handIn':'تسليم','goals.j.xp':'+{n} خبرة','goals.j.newStory':'حكاية جديدة','goals.j.answered':'الرسائل المكتملة','goals.j.beats':'حكايات للذكرى','goals.j.noLetters':'لا رسائل الآن. سيكتب {who} عند المستوى {n}.',
  'front.hero.tag':'أعد الحياة إلى حديقة الجدة، واكتشف حكايتها رسالة بعد رسالة.',
"""))
edit('public/js/i18n/en/goals.js',lambda s:re.sub(r"'goals.j.stats.sub': [^\n]+", "'goals.j.stats.sub': 'Your progress and memories with a friend: harvests, gifts, and shared moments. You can play on your own too.',",s))
edit('public/js/i18n/en/front.js',lambda s:s.replace('A cozy 3D farm for two, live in your browser.','Bring Grandma’s garden back to life, one letter at a time.'))
# Main title must also translate on the loading screen.
edit('public/index.html',lambda s:s.replace('<small>A story to grow into</small>Grandma’s<br>Last Garden','<small data-i18n="garden.tagline">A story to grow into</small><span data-i18n="garden.title">Grandma’s Last Garden</span>').replace('Grandma’s Last Garden има нужда от JavaScript и WebGL2.','تحتاج حديقة جدتي إلى JavaScript وWebGL2.'))
# Reuse the new painting for the landing and farm gate too.
edit('public/css/garden.css',lambda s:s+"\n.ld-hero,.gate-art { background-image:url('../assets/art/grandmas-garden-intro.png'); }\n")
for filename in ['index.html','landing.html']:
 edit('public/'+filename,lambda s:s.replace('/assets/art/welcome-couple_960.webp','/assets/art/grandmas-garden-intro.png').replace('/assets/art/welcome-couple.webp','/assets/art/grandmas-garden-intro.png').replace('/assets/art/welcome_960.webp','/assets/art/grandmas-garden-intro.png').replace('/assets/art/welcome.webp','/assets/art/grandmas-garden-intro.png').replace('/assets/art/logo-wide.webp','/assets/art/garden-logo.svg').replace('/assets/art/logo-wide.png','/assets/art/garden-logo.svg'))
edit('public/js/i18n/ar/names.js',lambda s:s.replace('قمح','قمح بلدي').replace('جزر','جزر ذهبي').replace('فراولة','فراولة برية').replace('خزامى','مريمية').replace('زعتر بري','إكليل الجبل').replace('"ورد"','"ورد دمشقي"'))
# Match the item names (crop output and seed lists) with the crop varieties.
edit('shared/content/index.js',lambda s:s.replace('items: ITEMS,', "items: ITEMS.map(i => GARDEN_CROPS[i.id] ? { ...i, name: GARDEN_CROPS[i.id].name, sell: GARDEN_CROPS[i.id].sell ?? i.sell } : i),"))
