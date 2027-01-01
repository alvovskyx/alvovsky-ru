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
  if(b){b.classList.add('bye');setTimeout(function(){b.remove()},260)}
  if(v==='yes')start();else{forget();if(w.ym)location.reload()}
 }
 var T={ru:['Угостите сайт печеньем?','Cookie Яндекс Метрики подсказывают, какие страницы полезны, а какие пора переписать. Имя и почту мы не спрашиваем.','Согласен','Отказаться','На что соглашаюсь','Согласие на cookie'],
  en:['Got a cookie for this site?','Yandex Metrica cookies show which pages help and which need a rewrite. We never ask for your name or email.','Sounds good','No, thanks','What I agree to','Cookie consent']};
 var CSS='.ck{position:fixed;z-index:60;left:24px;bottom:calc(24px + env(safe-area-inset-bottom,0px));width:min(408px,calc(100vw - 32px));padding:22px 22px 14px;border:1px solid var(--line,#ffffff2e);border-radius:22px;background:var(--bg2,#16191c);color:var(--ink,#f4f6f7);font:400 15px/1.5 var(--sans,system-ui,sans-serif);box-shadow:0 24px 70px -12px #000a;animation:ck-in .55s cubic-bezier(.2,.9,.25,1.08) both}'
  +'.ck *{box-sizing:border-box}.ck .t{display:flex;gap:16px;align-items:center}.ck svg{flex:none;width:60px;height:60px;transform-origin:50% 60%;animation:ck-rock 1.1s .5s ease-out both}'
  +'.ck h2{margin:0;font:600 20px/1.25 var(--head,var(--sans,system-ui,sans-serif));letter-spacing:-.01em;text-wrap:balance;color:inherit}.ck p{margin:12px 0 18px;color:inherit;opacity:.86;text-wrap:pretty}'
  +'.ck .b{display:flex;gap:10px}.ck button{min-height:50px;border-radius:14px;font:600 16px/1 var(--sans,system-ui,sans-serif);cursor:pointer;transition:transform .15s,filter .15s,background .15s}'
  +'.ck .y{flex:1.5;border:0;background:var(--shift,var(--acc,#ffd400));color:#15120a}.ck .n{flex:1;border:1px solid var(--ul,#777);background:none;color:inherit;font-weight:500;font-size:15px}'
  +'.ck button:active{transform:scale(.98)}.ck button:focus-visible,.ck a:focus-visible{outline:2px solid var(--ink,#fff);outline-offset:3px}@media(hover:hover){.ck .y:hover{filter:brightness(1.08);transform:translateY(-1px)}.ck .n:hover{background:#8882}}'
  +'.ck a{display:flex;align-items:center;justify-content:center;width:max-content;margin:4px auto 0;min-height:44px;color:inherit;opacity:.75;font-size:13px;text-decoration:underline;text-underline-offset:.2em}.ck a:hover{opacity:1}'
  +'.ck.bye{opacity:0;transform:translateY(16px);transition:.25s}@keyframes ck-in{from{opacity:0;transform:translateY(36px)}}@keyframes ck-rock{0%{transform:rotate(-16deg)}35%{transform:rotate(11deg)}65%{transform:rotate(-5deg)}100%{transform:none}}'
  +'@media(max-width:600px){.ck{left:12px;width:auto;right:12px;bottom:calc(12px + env(safe-area-inset-bottom,0px));padding:18px 18px 8px}.ck svg{width:52px;height:52px}.ck p{margin:10px 0 14px}}@media(prefers-reduced-motion:reduce){.ck,.ck svg{animation:none}}@media print{.ck{display:none}}';
 var SVG='<svg viewBox="0 0 64 64" aria-hidden="true"><path fill="#e0a458" d="M33 4a28 28 0 1 0 27 32 9 9 0 0 1-11-8 9 9 0 0 1-9-10 9 9 0 0 1-7-14z"/><path fill="#f0bf78" d="M31 9a23 23 0 0 0-21 20c4-9 12-15 23-15a12 12 0 0 1-2-5z"/><g fill="#5b3420"><circle cx="22" cy="25" r="4"/><circle cx="35" cy="33" r="4.5"/><circle cx="20" cy="42" r="4.5"/><circle cx="38" cy="49" r="4"/><circle cx="49" cy="42" r="2.6"/><circle cx="29" cy="17" r="2.2"/></g><g fill="#e0a458"><circle cx="50" cy="13" r="2.6"/><circle cx="57" cy="21" r="1.7"/></g></svg>';
 function show(focus){
  if(box)return;
  var t=T[d.documentElement.lang==='ru'?'ru':'en'];
  if(!d.getElementById('ck-css')){var s=d.createElement('style');s.id='ck-css';s.textContent=CSS;d.head.appendChild(s)}
  box=d.createElement('section');box.className='ck';box.setAttribute('aria-label',t[5]);
  box.innerHTML='<div class="t">'+SVG+'<h2>'+t[0]+'</h2></div><p>'+t[1]+'</p><div class="b"><button type="button" class="y">'+t[2]+'</button><button type="button" class="n">'+t[3]+'</button></div><a href="https://alvovsky.ru/consent/">'+t[4]+'</a>';
  box.querySelector('.y').onclick=function(){choose('yes')};box.querySelector('.n').onclick=function(){choose('no')};
  d.body.appendChild(box);if(focus)box.querySelector('.y').focus();
 }
 d.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-consent]');if(a){e.preventDefault();show(true)}});
 var v=get();
 if(v==='yes')start();
 else if(!v&&!/^\/(privacy|consent)\//.test(location.pathname))setTimeout(function(){if(!get())show()},900);
})();
