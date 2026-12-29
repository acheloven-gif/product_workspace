const {chromium,devices}=require('playwright');
const [,,url,dir,MAX]=process.argv;
const NAV=/^(continue|next|next step|get started|start|start test|start quiz|let'?s go|got it|ok|okay|continue anyway|see (my )?results?|get (my )?(results?|plan)|show (my )?results?|reveal|unlock|i'?m ready|ready|go|yes|i understand|understand|i agree|agree|accept|confirm|submit|send|claim|entiendo|de acuerdo|enviar|confirmar|continuar|siguiente|empezar|comenzar|comencemos|empecemos|comenzar test|ver (mis )?resultados?|obtener (mi )?(plan|resultado)|listo|vamos|entendido|aceptar|weiter|avanti|continua)\b/i;
const BAD=/necesitas ayuda|faq|privacy|terms|policy|cookie|contact|support|help|refund|billing|back|atr[aá]s|privacidad|t[ée]rminos|pol[ií]tica|english|español|language|idioma|menu|log ?in|sign ?in|iniciar sesi/i;
(async()=>{const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY}});
const c=await b.newContext({...devices['iPhone 13'],locale:process.env.LOC||'en-US'});const p=await c.newPage();
await p.goto(url,{waitUntil:'domcontentloaded',timeout:60000});await p.waitForTimeout(6000);
let last='',stuck=0,n=0;
for(let i=0;i<(+MAX||120);i++){
  const t=(await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' ').trim();
  const key=p.url().split('?')[0]+t.replace(/\d/g,'').slice(0,100);
  if(key===last)stuck++;else{stuck=0;n++;last=key;console.log(n+' | '+p.url().split('?')[0].slice(-40)+' | '+t.slice(0,300));await p.screenshot({path:`${dir}/${String(n).padStart(2,'0')}.png`});}
  if(stuck>10)break;
  if(/(card number|apple pay|google pay|paypal|n[uú]mero de tarjeta|payment method|m[ée]todo de pago)/i.test(t)&&/[\$€£]|COP|MXN/.test(t)){ if(stuck>=1){console.log('PAYWALL');require('fs').writeFileSync(dir+'/paywall.txt',await p.evaluate(()=>document.body.innerText));await p.screenshot({path:`${dir}/paywall-full.png`,fullPage:true});break;} await p.waitForTimeout(1500); continue;}
  if(/\bcm\b/i.test(t)&&/height/i.test(t)){try{await p.getByText(/^cm$/i).first().click({timeout:800})}catch(e){}} if(/\bkg\b/i.test(t)&&/weight/i.test(t)){try{await p.getByText(/^kg$/i).first().click({timeout:800})}catch(e){}}
  if(/scratch/i.test(t)){const cv=p.locator('canvas:visible').first();try{const b=await cv.boundingBox({timeout:1500});if(b){await p.mouse.move(b.x+5,b.y+5);await p.mouse.down();for(let y=5;y<b.height;y+=12){await p.mouse.move(b.x+5,b.y+y,{steps:4});await p.mouse.move(b.x+b.width-5,b.y+y,{steps:8});}await p.mouse.up();await p.waitForTimeout(2500);}}catch(e){}}
  const inp=p.locator('input:visible:not([type=checkbox]):not([type=radio]):not([type=range]):not([type=file]):not([type=hidden])');
  const ni=await inp.count();
  for(let k=0;k<ni;k++){const el=inp.nth(k);const ty=(await el.getAttribute('type'))||'';const ph=((await el.getAttribute('placeholder'))||'')+((await el.getAttribute('name'))||'');
    let v='30'; if(/height|how tall/i.test(t))v=(/ft/.test(t)&&/\bin\b/.test(t)&&ni>=2)?(k===0?'5':'6'):'165'; else if(/weight/i.test(t))v=/goal|target|desired/i.test(t)?'58':'62'; else if(/\bage\b|how old/i.test(t))v='38'; if(ty==='email'||/mail|correo/i.test(ph+' '+t.slice(0,220)))v='anna.test'+Date.now()+'@yopmail.com'; else if(/name|nombre/i.test(ph))v='Anna';
    try{const cur=await el.inputValue();if(!cur||(v.includes('@')&&!cur.includes('@')))await el.fill(v,{timeout:1500})}catch(e){}}
  const cbs=p.locator('input[type=checkbox]:visible'); for(let k=0;k<await cbs.count();k++){try{if(!(await cbs.nth(k).isChecked()))await cbs.nth(k).check({timeout:1000})}catch(e){}}
  const cands=await p.evaluate((bad)=>{const B=new RegExp(bad,'i');const out=[];
    for(const el of document.querySelectorAll('button,a,[role=button],[role=radio],[role=checkbox],[role=option],label,li,div,span')){
      const r=el.getBoundingClientRect(); if(r.width<30||r.height<20||r.bottom<0||r.top>window.innerHeight)continue;
      const cs=getComputedStyle(el); if(cs.visibility==='hidden'||cs.display==='none')continue;
      const tag=el.tagName; const ptr=cs.cursor==='pointer'||['BUTTON','A','LABEL','LI'].includes(tag)||el.getAttribute('role');
      if(!ptr)continue; const tx=(el.innerText||'').trim().replace(/\s+/g,' ');
      if(tx.length>90||B.test(tx))continue;
      out.push({tx,x:r.x+r.width/2,y:r.y+r.height/2,w:r.width,h:r.height,tag});}
    return out;},BAD.source);
  const clean=x=>x.replace(/^[^\p{L}]+/u,'');const navs=cands.filter(c=>NAV.test(clean(c.tx)));
  const ans=cands.filter(c=>!NAV.test(clean(c.tx))&&c.h<220).sort((a,b)=>a.y-b.y);
  const H=(p.viewportSize()||{height:664}).height;const ans2=ans.filter(a=>a.y>H*0.18);const withT=ans2.filter(a=>a.tx);const pool=withT.length?withT:ans2;const uniq=[];for(const a of pool){if(!uniq.some(u=>Math.abs(u.y-a.y)<8&&Math.abs(u.x-a.x)<8))uniq.push(a)}
  if(uniq.length&&!(ni>0&&navs.length)){const pick=stuck<2?uniq[Math.min(stuck,uniq.length-1)]:uniq[(stuck*3+1)%uniq.length];if(stuck>=2)console.log('TRY',stuck,JSON.stringify(uniq.map(u=>u.tx+'@'+Math.round(u.y)+'/'+Math.round(u.h))).slice(0,300));let ok=false;if(pick.tx&&stuck%2===0){try{await p.getByText(pick.tx,{exact:true}).first().click({timeout:1500});ok=true}catch(e){}}if(!ok){try{await p.mouse.click(pick.x,pick.y)}catch(e){}}await p.waitForTimeout(900);}
  if(stuck>=1){const lv=await p.evaluate((bad)=>{const B=new RegExp(bad,'i');const H=window.innerHeight;const o=[];for(const el of document.querySelectorAll('body *')){if(el.children.length)continue;const tx=(el.innerText||el.textContent||'').trim();if(!tx||tx.length>40||B.test(tx))continue;const r=el.getBoundingClientRect();if(r.width<8||r.height<8||r.top<H*0.45||r.bottom>H)continue;const cs=getComputedStyle(el);if(cs.visibility==='hidden'||cs.display==='none'||cs.opacity==='0')continue;o.push({x:r.x+r.width/2,y:r.y+r.height/2,tx})}return o},BAD.source);
    if(lv.length){const q=lv[(stuck*2)%lv.length];try{await p.mouse.click(q.x,q.y)}catch(e){}await p.waitForTimeout(900);}}
  if(stuck>=1){const ims=await p.evaluate(()=>{const o=[];for(const el of document.querySelectorAll('img,svg,canvas,picture')){const r=el.getBoundingClientRect();if(r.width>25&&r.height>25&&r.top>window.innerHeight*0.3&&r.bottom<window.innerHeight)o.push({x:r.x+r.width/2,y:r.y+r.height/2})}return o});
    if(ims.length){const q=ims[(stuck-1)%ims.length];try{await p.mouse.click(q.x,q.y)}catch(e){}await p.waitForTimeout(900);}}
  const sl=p.locator('input[type=range]:visible'); if(await sl.count()){try{await sl.first().focus();await p.keyboard.press('ArrowRight')}catch(e){}}
  const navs2=await p.evaluate((nav)=>{const N=new RegExp(nav,'i');const out=[];for(const el of document.querySelectorAll('button,a,[role=button]')){const r=el.getBoundingClientRect();const tx=(el.innerText||'').trim();if(r.width>30&&r.height>20&&el.offsetParent!==null&&N.test(tx.replace(/^[^\p{L}]+/u,''))&&!el.disabled)out.push({x:r.x+r.width/2,y:r.y+r.height/2})}return out},NAV.source);
  if(navs2.length){const nv=navs2[navs2.length-1];if(nv.y>((p.viewportSize()||{height:664}).height-10)||nv.y<0){await p.mouse.wheel(0,nv.y-300);await p.waitForTimeout(500);const n3=await p.evaluate((nav)=>{const N=new RegExp(nav,'i');let o=null;for(const el of document.querySelectorAll('button,a,[role=button]')){const r=el.getBoundingClientRect();const tx=(el.innerText||'').trim();if(r.width>30&&r.height>20&&el.offsetParent!==null&&N.test(tx.replace(/^[^\p{L}]+/u,''))&&!el.disabled)o={x:r.x+r.width/2,y:r.y+r.height/2}}return o},NAV.source);if(n3){try{await p.mouse.click(n3.x,n3.y)}catch(e){}}}else{try{await p.mouse.click(nv.x,nv.y)}catch(e){}}}
  else if(stuck>=2){await p.mouse.wheel(0,600);}
  if(stuck>=1){for(const w of ['Continue','CONTINUE','Next','Next Step','Save & Continue','Get started','Get my plan','GET MY PLAN','See my results']){try{await p.getByText(w,{exact:true}).last().click({timeout:700});break}catch(e){}}}
  await p.waitForTimeout(2200);
}
await b.close()})();
