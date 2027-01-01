// Согласие на cookie для alvovsky.ru и atlas.alvovsky.ru. Метрика не загружается, пока человек не согласился.
// Правится здесь; копия для атласа: ANA_SELDON/app/static/consent.js (cp). Открыть снова: ссылка [data-consent].
(function(){
 var ID=115172465,d=document,w=window,me=d.currentScript,last='',box;
 var wv=!(me&&me.hasAttribute('data-nowv'));
 var host=/(^|\.)alvovsky\.ru$/.test(location.hostname)?'; domain=.alvovsky.ru; secure':'';
 var get=function(){var m=d.cookie.match(/(?:^|; )alv_consent=(yes|no)/);return m&&m[1]};
 var put=function(v){d.cookie='alv_consent='+v+'; path=/; max-age=31536000; samesite=lax'+host};
 function start(){
  if(w.ym)return;
  w.ym=function(){(w.ym.a=w.ym.a||[]).push(arguments)};w.ym.l=1*new Date();
  var s=d.createElement('script');s.async=true;s.src='https://mc.yandex.ru/metrika/tag.js?id='+ID;d.head.appendChild(s);
  last=location.href;
  w.ym(ID,'init',{webvisor:wv,clickmap:wv,ecommerce:'dataLayer',referrer:d.referrer,url:last,accurateTrackBounce:true,trackLinks:true});
 }
 // Атлас меняет страницы без перезагрузки и сам зовёт эту функцию.
 w.alvHit=function(){if(w.ym&&location.href!==last){var r=last;last=location.href;w.ym(ID,'hit',last,{referer:r,title:d.title})}};
 function forget(){
  d.cookie.split('; ').forEach(function(c){var n=c.split('=')[0];if(/^_ym/.test(n)){d.cookie=n+'=; path=/; max-age=0';d.cookie=n+'=; path=/; max-age=0; domain=.alvovsky.ru'}});
  try{Object.keys(localStorage).forEach(function(k){if(/^_ym/.test(k))localStorage.removeItem(k)})}catch(e){}
 }
 function choose(v){
  put(v);var b=box;box=null;
  if(b){b.classList.remove('in');setTimeout(function(){b.remove()},900)}
  if(v==='yes')start();else{forget();if(w.ym)setTimeout(function(){location.reload()},700)}
 }
 var T={ru:['Cookie Яндекс Метрики показывают, что на сайте полезно, а\u00a0что пора переписать.','Подробнее','Согласен','Отказаться','Согласие на cookie'],
  en:['Yandex Metrica cookies show what is useful here and what needs a\u00a0rewrite.','Details','Agree','Decline','Cookie consent']};
 // Не карточка, а строка в языке сайта: линия света прочерчивается, слова проступают; при выборе всё гаснет в обратном порядке.
 var CSS='.ck{--l:var(--arc,var(--acc,#ffd400));position:fixed;z-index:60;inset:auto 0 0;display:flex;align-items:center;gap:10px 28px;padding:14px max(2vw,16px,env(safe-area-inset-right,0px)) calc(14px + env(safe-area-inset-bottom,0px)) max(2vw,16px,env(safe-area-inset-left,0px));background:color-mix(in srgb,var(--bg,#0c0f12) 86%,transparent);-webkit-backdrop-filter:blur(18px) saturate(1.3);backdrop-filter:blur(18px) saturate(1.3);color:var(--ink,#f4f6f7);font:400 15px/1.45 var(--sans,system-ui,sans-serif);opacity:0;transform:translateY(100%);transition:transform .8s .12s cubic-bezier(.28,.11,.32,1),opacity .5s .2s}'
  +'.ck.at{padding-inline:var(--g,20px)}.ck.in{opacity:1;transform:none;transition-delay:0s}'
  +'.ck::before{content:"";position:absolute;inset:0 0 auto;height:1px;background:linear-gradient(90deg,var(--l),color-mix(in srgb,var(--l) 25%,transparent) 55%,transparent);transform:scaleX(0);transform-origin:0 50%;transition:transform .6s cubic-bezier(.28,.11,.32,1)}.ck.in::before{transform:none;transition:transform 1.5s .35s cubic-bezier(.28,.11,.32,1)}'
  +'.ck>*{opacity:0;filter:blur(6px);transform:translateY(8px);transition:opacity .3s,filter .3s,transform .3s}.ck.in>*{opacity:1;filter:none;transform:none;transition:opacity .7s,filter .7s,transform .7s cubic-bezier(.28,.11,.32,1)}.ck.in>p{transition-delay:.45s}.ck.in>div{transition-delay:.65s}'
  +'.ck p{flex:1;margin:0;max-width:none;text-wrap:pretty}.ck a{color:inherit;text-decoration:underline 1px var(--ul,#777);text-underline-offset:.25em;white-space:nowrap}.ck a:hover{text-decoration-color:currentColor}.ck div{display:flex;align-items:center;gap:22px;flex:none}'
  +'.ck button{min-height:44px;margin:0;border:0;font:500 15px/1 var(--sans,system-ui,sans-serif);cursor:pointer}.ck button:focus-visible{outline:2px solid var(--l);outline-offset:3px}'
  +'.ck .y{position:relative;padding:0 26px;border-radius:999px;background:var(--acc,#ffd400);color:var(--on-acc,#000);font-weight:600;box-shadow:0 0 22px -4px color-mix(in srgb,var(--l) 65%,transparent);transition:box-shadow .35s,filter .35s}.ck.at .y{border-radius:2px;background:#e5e4e2}.ck.in .y{animation:ck-glow 3.2s 1.5s ease-in-out 3}'
  +'.ck .n{padding:0 4px;background:none;color:var(--mute,#8c8c8c);font-weight:400;font-size:14px;transition:color .25s}.ck.at .n{opacity:.72}@media(hover:hover){.ck .y:hover{filter:brightness(1.06);box-shadow:0 0 34px 0 color-mix(in srgb,var(--l) 75%,transparent)}.ck .n:hover{color:var(--ink,#fff);opacity:1}}'
  +'@keyframes ck-glow{50%{box-shadow:0 0 36px 2px color-mix(in srgb,var(--l) 80%,transparent)}}'
  +'@media(max-width:700px){.ck{flex-direction:column;align-items:stretch;padding-top:16px;font-size:14px}.ck div{justify-content:space-between}.ck .y{flex:1;order:0}.ck .n{padding:0 12px}}@media(prefers-reduced-motion:reduce){.ck,.ck>*,.ck::before{transition:opacity .2s!important;transform:none!important;filter:none!important}.ck.in .y{animation:none}}@media print{.ck{display:none}}';
 function show(focus){
  if(box)return;
  var t=T[d.documentElement.lang==='ru'?'ru':'en'];
  if(!d.getElementById('ck-css')){var s=d.createElement('style');s.id='ck-css';s.textContent=CSS;d.head.appendChild(s)}
  box=d.createElement('section');box.className='ck'+(getComputedStyle(d.documentElement).getPropertyValue('--arc')?' at':'');box.setAttribute('aria-label',t[4]);
  box.innerHTML='<p>'+t[0]+' <a href="https://alvovsky.ru/consent/">'+t[1]+'</a></p><div><button type="button" class="y">'+t[2]+'</button><button type="button" class="n">'+t[3]+'</button></div>';
  box.querySelector('.y').onclick=function(){choose('yes')};box.querySelector('.n').onclick=function(){choose('no')};
  d.body.appendChild(box);box.offsetWidth;box.classList.add('in');if(focus)box.querySelector('.y').focus({preventScroll:true});
 }
 d.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-consent]');if(a){e.preventDefault();show(true)}});
 var v=get();
 if(v==='yes')start();
 else if(!v&&!/^\/(privacy|consent)\//.test(location.pathname))setTimeout(function(){if(!get())show()},1400);
})();
