// alvovsky.ru shared: theme toggle (dark default) + 3D ring on the homepage
(function(){
 var root=document.documentElement, btn=document.getElementById('theme');
 if(btn){
  var cur=function(){return root.dataset.theme==='light'?'light':'dark'};
  var label=function(){btn.textContent=cur()==='dark'?btn.dataset.light:btn.dataset.dark};
  label();
  btn.addEventListener('click',function(){
   var n=cur()==='dark'?'light':'dark';
   if(n==='light')root.dataset.theme='light';else delete root.dataset.theme;
   try{localStorage.setItem('alv-theme',n)}catch(e){}
   label();
  });
 }
 var ring=document.getElementById('ring'), stage=document.getElementById('stage');
 if(!ring||!stage)return;
 var phrases=JSON.parse(ring.dataset.phrases);
 var build=function(){
  var r=stage.clientWidth*0.40, chars=[];
  phrases.forEach(function(p){Array.from(p).forEach(function(c){chars.push([c,''])});chars.push([' ','']);chars.push(['●','d']);chars.push([' ',''])});
  var n=chars.length, step=360/n, fs=Math.max(10,Math.min(22,2*Math.PI*r/n*1.35));
  ring.style.setProperty('--fs',fs+'px');
  ring.innerHTML=chars.map(function(x,i){return '<span class="'+x[1]+'" style="transform:translate(-50%,-50%) rotateY('+(i*step).toFixed(2)+'deg) translateZ('+r.toFixed(1)+'px)">'+x[0]+'</span>'}).join('');
 };
 if('ResizeObserver' in window)new ResizeObserver(build).observe(stage);else build();
})();
