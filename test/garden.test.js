import {test} from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {CONTENT, GROWTH, validateContent, UPGRADES} from '../shared/content/index.js';
import {START} from '../shared/content/config.js';
import {CROPS} from '../shared/content/crops.js';
import {GARDEN_CROPS} from '../shared/content/garden.js';
import {allAreas} from '../public/js/i18n/catalogs.js';
import {LANGS, detectLang, setLang, t, fmtDuration, name, ctext} from '../public/js/i18n/index.js';
import {CHAPTERS} from '../public/js/garden-story.js';

test('garden content validates, crop and inventory prices agree, and watering follows the faster timers',()=>{
 assert.deepEqual(validateContent(),[]);
 assert.equal(START.coins,1500);assert.equal(START.acorns,15);
 for(const base of CROPS){const c=CONTENT.crops.get(base.id);assert.equal(c.growMs,Math.max(15000,base.growMs/4));assert.equal(c.waterable,c.growMs>=GROWTH.water.minCropMs);}
 for(const id of Object.keys(GARDEN_CROPS)){assert.equal(CONTENT.items.get(id).name,CONTENT.crops.get(id).name);assert.equal(CONTENT.items.get(id).sell,CONTENT.crops.get(id).sell);}
});
test('restoration tiers unlock in order and progressively improve the well',()=>{
 for(const group of Object.values(UPGRADES)){for(let i=1;i<group.tiers.length;i++){assert.ok(group.tiers[i].unlock>group.tiers[i-1].unlock);assert.ok(group.tiers[i].coins>group.tiers[i-1].coins);}}
 assert.equal(UPGRADES.well.tiers[0].unlock,2);assert.equal(UPGRADES.well.tiers[0].coins,450);
 assert.deepEqual(UPGRADES.well.tiers.map(t=>t.bonus.waterBp),[500,750,1000]);
});
test('English and Arabic switch, format time, and localize names and the new story',async()=>{
 assert.deepEqual(LANGS,['en','ar']);assert.equal(detectLang(null,['ar-EG']),'ar');assert.equal(detectLang('bg',['en-US']),'en');
 await setLang('ar',{persist:false});assert.equal(t('garden.title'),'حديقة جدتي الأخيرة');assert.equal(t('goals.j.tab.stats'),'الصداقة');
 assert.equal(name('carrot'),'جزر ذهبي');assert.match(fmtDuration(90000),/د/);assert.doesNotMatch(fmtDuration(90000),/[\u0400-\u04ff]/);
 assert.equal(ctext('upgrades','well.1','name','fallback'),'بئر الحجر الجيري');
 await setLang('en',{persist:false});assert.equal(t('garden.title'),'Grandma’s Last Garden');
});
const tokens=v=>[...new Set((JSON.stringify(v).match(/\{[\w$]+(?::\w+)?\}/g)||[]).map(x=>x.replace(/:\w+/,'')).sort())];
test('translated catalog entries preserve source placeholders',async()=>{
 const failures=[];
 for(const [area,en,load] of await allAreas()){const ar=(await load()).default;for(const [key,value]of Object.entries(ar)){if(JSON.stringify(tokens(value))!==JSON.stringify(tokens(en[key])))failures.push(`${area}/${key}: ${tokens(value)} != ${tokens(en[key])}`);}}
 assert.deepEqual(failures,[]);
});
test('letters are bilingual and unlock progressively, and original music is present',()=>{
 assert.deepEqual(CHAPTERS.map(x=>x.level),[1,2,4,8,12]);
 for(const c of CHAPTERS){assert.equal(c.en.length,5);assert.equal(c.ar.length,5);assert.match(c.ar[0],/[\u0600-\u06ff]/);}
 const tracks=JSON.parse(fs.readFileSync(new URL('../public/assets/audio/music/tracks.json',import.meta.url),'utf8')).tracks;
 const original=tracks.find(t=>t.id==='grandmas-letter');assert.equal(original.format,'wav');assert.ok(original.moods.includes('title'));
 const music=fs.readFileSync(new URL('../public/assets/audio/music/grandmas-letter.wav',import.meta.url));assert.equal(music.toString('ascii',0,4),'RIFF');assert.ok(music.length>100000);
});
