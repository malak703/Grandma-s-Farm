from pathlib import Path
import re
R=Path(__file__).resolve().parents[1]
def edit(f,fn):
 p=R/f;p.write_text(fn(p.read_text(encoding='utf-8')),encoding='utf-8')
# Namespace only literal storage keys, never JavaScript identifiers.
for folder in ['server','shared','public']:
 for p in (R/folder).rglob('*'):
  if p.suffix not in ['.js','.html']:continue
  s=p.read_text(encoding='utf-8').replace('glg.','hh.')
  for q in ["'",'"','`']:s=s.replace(q+'hh.',q+'glg.')
  p.write_text(s,encoding='utf-8')
edit('public/js/i18n/en/goals.js',lambda s:s.replace("'goals.j.tab.stats': 'Together'","'goals.j.tab.stats': 'Friendship'"))
edit('public/js/i18n/en/shell.js',lambda s:s.replace("'Who is playing on this screen?'","'Who is coming home to the garden?'").replace("'Pick one farmer for this screen. Your partner takes the other one on their own screen.'","'Grandma left you a key, a tin of savings, and letters among the seeds. Choose your gardener. A friend can join you later.'"))
# New crop varieties use existing compatible mesh families, with their own colours and economy.
edit('shared/content/garden.js',lambda s:s+'''\nexport const GARDEN_CROPS = {
  carrot: { name: 'Golden Carrot', hue: '#ddb24b', seed: 4, sell: 7 },
  strawberry: { name: 'Wild Strawberry', hue: '#b44e57', seed: 70, sell: 65 },
  lavender: { name: 'Garden Sage', hue: '#91a882', seed: 110, sell: 170 },
  savory: { name: 'Rosemary', hue: '#718873', seed: 55, sell: 60 },
  rose: { name: 'Damask Rose', hue: '#c27c89', seed: 320, sell: 450 },
  wheat: { name: 'Heirloom Wheat', hue: '#c6ad68', seed: 2, sell: 3 },
};\n''')
edit('shared/content/index.js',lambda s:s.replace('{ GARDEN_PACING }','{ GARDEN_PACING, GARDEN_CROPS }').replace('({ ...c, growMs:', '({ ...c, ...GARDEN_CROPS[c.id], growMs:'))
# Earlier and affordable restoration tiers; keep established geometry and tested bonus types.
edit('shared/content/upgrades.js',lambda s:s.replace("name: 'Stone Rim', unlock: 5, coins: 2800", "name: 'Limestone Well', unlock: 2, coins: 450").replace("waterBp: 250", "waterBp: 500").replace('watering saves 2.5 % more time (crops 17.5 %, trees 22.5 %)','watering saves 5 % more time (crops 20 %, trees 25 %)').replace("name: 'Crank & Bucket', unlock: 10, coins: 7500", "name: 'Copper Bucket & Pulley', unlock: 6, coins: 2400").replace("name: 'Shingled Roof', unlock: 16, coins: 23_000", "name: 'Jasmine Well Shelter', unlock: 10, coins: 8500").replace("name: 'Porch Swing & Window Boxes', unlock: 6, coins: 7200, items: { planks: 3 }", "name: 'Grandma’s Reading Porch', unlock: 3, coins: 900, items: {}").replace("name: 'Glass Sunroom', unlock: 12, coins: 24_000", "name: 'Herb-Drying Sunroom', unlock: 8, coins: 6500").replace("name: 'Weathervane & Lamp-lit Path', unlock: 18, coins: 58_000", "name: 'Lantern Walk', unlock: 14, coins: 19000").replace("name: 'Soft Cushions', unlock: 4, coins: 1000", "name: 'Handwoven Cushions', unlock: 2, coins: 250").replace("name: 'Flower Planters', unlock: 8, coins: 3200", "name: 'Rosemary Planters', unlock: 5, coins: 1200").replace("name: 'Lantern Arch', unlock: 14, coins: 11_000", "name: 'Evening Lantern Arch', unlock: 9, coins: 4500"))
# Give the second well tier an actual step up from the first.
edit('shared/content/upgrades.js',lambda s:s.replace("items: { planks: 3 }, bonus: { waterBp: 500 }", "items: { planks: 3 }, bonus: { waterBp: 750 }").replace("look: 'crank', text: 'A crank and a big bucket: watering saves 5 % more time (crops 20 %, trees 25 %)'", "look: 'crank', text: 'A copper bucket: watering saves 7.5 % more time (crops 22.5 %, trees 27.5 %)'").replace("bonus: { waterBp: 750 }, look: 'roof'", "bonus: { waterBp: 1000 }, look: 'roof'").replace('watering saves 7.5 % more time (crops 22.5 %, trees 27.5 %)\' },', 'watering saves 10 % more time (crops 25 %, trees 30 %)\' },'))
