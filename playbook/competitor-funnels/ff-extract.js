// Выгрузка текстов экранов опубликованной воронки FunnelFox: node ff-extract.js <url воронки> <out.json>. Нужен npm-пакет compress-json. Хост воронки должен быть в разрешённых.
const {decompress}=require('compress-json');const {execFileSync}=require('child_process');const fs=require('fs');
const get=u=>execFileSync('curl',['-s','-m','30',u],{maxBuffer:1e8}).toString();
const url=process.argv[2], out=process.argv[3];
const html=get(url);
const cfg=JSON.parse(html.match(/initFunnel\((\{.*?\})\);?\s*<\/script>/s)[1]);
const base=html.match(/https:\/\/cdn\.fnlfx\.com\/[A-Z0-9]+\/public\/\d+\/_app\/immutable\//)[0];
const app=decompress(JSON.parse(get(base+cfg.app+'.json')));
const TK=new Set(['text','buttonText','title','bullets','footerText','alt','answer','content','buttonPrefix','label','placeholder','subtitle','description','caption','value']);
const res={meta:app.meta,checkout:app.checkout,screens:[]};
for(const slug of cfg.order){
  const s=decompress(JSON.parse(get(base+cfg.screens[slug]+'.json')));
  const texts=[],imgs=[],types={};
  (function w(o,k,inT){
    if(typeof o==='string'){
      if(/^https:\/\/assets\.fnlfx\.com\/.*\.(png|jpe?g|webp|gif|svg|mp4|json|lottie)/i.test(o)){imgs.push(o);return}
      if(inT){const t=o.replace(/<[^>]+>/g,' ').replace(/&nbsp;/g,' ').replace(/\s+/g,' ').trim(); if(t.length>1&&/\p{L}/u.test(t)&&!/^[a-zA-Z0-9_-]{6,12}$/.test(t)&&!/^(px|%|em|rem|auto|left|right|center|row|column|html|markdown|plain|vertical|horizontal)$/.test(t)&&!texts.includes(t))texts.push(t)}
      return}
    if(Array.isArray(o)){o.forEach(v=>w(v,k,inT));return}
    if(o&&typeof o==='object'){ if(o.type&&typeof o.type==='string')types[o.type]=(types[o.type]||0)+1;
      for(const [kk,v] of Object.entries(o)) w(v,kk, inT||TK.has(kk)&&kk!=='value' || (kk==='value'&&TK.has(k)) )}
  })(s.elements,'',false);
  res.screens.push({slug,index:s.index,types,texts,imgs});
}
fs.writeFileSync(out,JSON.stringify(res,null,1));
console.log(cfg.order.length,'screens', app.meta.funnelAlias, app.meta.publishRevision);
