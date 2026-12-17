import { lang, onLang } from './i18n/core.js';
import { levelFromXp } from '../../shared/content/index.js';

export const CHAPTERS = [
  { level:1, en:['The key under the pot','My dear,','If you are reading this, you found the key where I always left it. The weeds have grown tall, and the gate has forgotten the sound of footsteps. But the soil remembers.','I left 1,500 coins in the old biscuit tin. Buy what you need, plant your first wheat, and give this garden a reason to wake up. You do not have to restore everything today.','Plant and harvest wheat. Your first crop takes just 15 seconds.'], ar:['المفتاح تحت الأصيص','يا حبيبي،','إذا كنت تقرأ هذه الرسالة، فقد وجدت المفتاح حيث اعتدت أن أتركه. علت الأعشاب، ونسيت البوابة صوت الخطوات. لكن الأرض ما زالت تتذكر.','تركت لك ١٥٠٠ عملة في علبة البسكويت القديمة. اشترِ ما تحتاجه، وازرع أول حبات القمح، وأعد الحياة إلى هذه الحديقة. لا تحتاج إلى إصلاح كل شيء اليوم.','ازرع القمح واحصده. ينضج أول محصول لك خلال ١٥ ثانية فقط.'] },
  { level:2, en:['A place at the table','My dear gardener,','The first harvest was never just for us. I used to leave a basket at the village gate, and by evening it would return with bread, a note, or a handful of seeds.','Take something to the market. Learn the names of the people who buy it. A garden grows roots in a village as surely as it does in the earth.','Sell your harvest at the market and read the next quest letter in the Journal.'], ar:['مكان على المائدة','يا بستاني العزيز،','لم يكن أول حصاد لنا وحدنا قط. كنت أترك سلة عند مدخل القرية، فتعود مساءً ومعها خبز أو رسالة أو حفنة بذور.','خذ شيئًا إلى السوق، وتعرّف على من يشتريه. للحديقة جذور في القرية مثلما لها جذور في الأرض.','بِع محصولك في السوق، واقرأ رسالة المهمة التالية في الدفتر.'] },
  { level:4, en:['The orchard remembers','My dear,','There is an apple tree in almost every memory I have of this place. Its shade held our summer lunches; its branches held our hopes for the next year.','Plant a tree of your own. While it grows, mend what you can and help a neighbour. The letters I tucked away were never a list of chores. They were a way of keeping you company.','Plant Grandma’s gift tree from Build and help with the village orders.'], ar:['البستان يتذكر','يا عزيزي،','تكاد شجرة التفاح تظهر في كل ذكرياتي عن هذا المكان. تحت ظلها تناولنا غداء الصيف، وعلى أغصانها علقنا آمال العام القادم.','ازرع شجرة تخصك. وبينما تنمو، أصلح ما تستطيع وساعد جارًا. الرسائل التي خبأتها ليست قائمة واجبات؛ إنها طريقتي لأبقى بصحبتك.','ازرع شجرة هدية جدتك من قائمة البناء، وساعد في تلبية طلبات القرية.'] },
  { level:8, en:['More than a garden','My dear,','You can hear it now, can’t you? The hens, the mill, a neighbour calling from the road. For so long I worried that this place would become quiet.','Keep restoring the old buildings. Leave a bench for someone who needs to rest. What you are growing here is a home, and there is room for more than one pair of hands.','Continue the restoration projects and invite a friend to share the garden.'], ar:['أكثر من حديقة','يا عزيزي،','تسمعها الآن، أليس كذلك؟ الدجاج والطاحونة وجار ينادي من الطريق. لطالما خشيت أن يغرق هذا المكان في الصمت.','واصل ترميم المباني القديمة، واترك مقعدًا لمن يحتاج إلى الراحة. ما تنمّيه هنا هو بيت، وفيه متسع لأكثر من يدين.','واصل مشاريع الترميم، وادعُ صديقًا ليشاركك العناية بالحديقة.'] },
  { level:12, en:['A letter for tomorrow','My dear,','I called this my last garden because I thought the story ended with me. I was wrong. Every seed you have planted has written another line.','Now it is your turn: give the farm a name, choose what to grow, and make memories I could never have imagined. Leave a letter for whoever comes next.','Keep helping the village and make the garden your own.'], ar:['رسالة للغد','يا عزيزي،','سميتها حديقتي الأخيرة لأنني ظننت أن الحكاية تنتهي عندي. كنت مخطئة. كل بذرة زرعتها كتبت سطرًا جديدًا.','الآن جاء دورك: اختر اسمًا للمزرعة، وقرر ما ستزرعه، واصنع ذكريات لم أكن لأتخيلها. واترك رسالة لمن سيأتي بعدك.','واصل مساعدة القرية، واجعل هذه الحديقة حديقتك.'] },
];

export function installGardenStory(store) {
  const button = document.createElement('button');
  button.className = 'garden-letter-button';
  button.type = 'button';
  const dialog = document.createElement('dialog');
  dialog.className = 'garden-story';
  dialog.setAttribute('aria-labelledby','garden-story-title');
  document.body.append(button,dialog);
  let chosen=0;
  const level=()=>levelFromXp(store.state?.farm?.xp ?? 0);
  function render() {
    const ar=lang()==='ar', l=ar?'ar':'en';
    button.textContent=ar?'✉ رسائل جدتي':'✉ Grandma’s letters';
    dialog.replaceChildren();
    const head=document.createElement('header'); head.className='garden-story-head';
    const title=document.createElement('div');
    const eyebrow=document.createElement('div'); eyebrow.className='garden-eyebrow'; eyebrow.textContent=ar?'حديقة جدتي الأخيرة':'Grandma’s Last Garden';
    const h=document.createElement('h2'); h.id='garden-story-title'; h.textContent=ar?'رسائل بين البذور':'Letters among the seeds';
    title.append(eyebrow,h);
    const close=document.createElement('button'); close.className='garden-story-close'; close.textContent='×'; close.setAttribute('aria-label',ar?'إغلاق':'Close'); close.onclick=()=>dialog.close();
    head.append(title,close);
    const body=document.createElement('div'); body.className='garden-story-body';
    const nav=document.createElement('nav'); nav.className='garden-chapters'; nav.setAttribute('aria-label',ar?'الفصول':'Chapters');
    CHAPTERS.forEach((c,i)=>{ const b=document.createElement('button'); b.textContent=`${i+1}. ${c[l][0]}${level()<c.level ? (ar?` · المستوى ${c.level}`:` · Level ${c.level}`):''}`; b.disabled=level()<c.level; b.setAttribute('aria-pressed',String(i===chosen)); b.onclick=()=>{chosen=i;render();}; nav.append(b); });
    const letter=document.createElement('article'); letter.className='garden-letter';
    CHAPTERS[chosen][l].forEach((s,i)=>{const e=document.createElement(i===0?'h3':'p'); e.textContent=s; if(i===4)e.className='garden-letter-goal'; letter.append(e);});
    const sign=document.createElement('p'); sign.textContent=ar?'بكل حبي، جدتك هازل':'With all my love, Grandma Hazel'; letter.append(sign);
    body.append(nav,letter); dialog.append(head,body);
  }
  button.onclick=()=>{render();dialog.showModal();};
  dialog.addEventListener('click',e=>{if(e.target===dialog){const r=dialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dialog.close();}});
  onLang(render); render();
  // The letter collection follows the saved farm level, not browser-only unlocks.
  store.subscribe('xp',()=>{if(dialog.open)render();});
}
