(function(){
var d=document,de=d.documentElement,reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var bar=d.querySelector('.progress'),m=d.querySelector('.mascot'),tt=d.querySelector('.totop');
function frame(){var h=de.scrollHeight-innerHeight,p=h>0?Math.min(1,Math.max(0,scrollY/h)):0;
if(bar)bar.style.transform='scaleX('+p+')';
if(tt)tt.classList.toggle('show',scrollY>innerHeight*1.2);
if(m&&!reduce){var w=innerWidth,y=70+p*(innerHeight-190),x=Math.sin(p*Math.PI*7)*(w<760?10:34),r=Math.cos(p*Math.PI*7)*9-6;
m.style.transform='translate3d('+(-x)+'px,'+y+'px,0) rotate('+r+'deg)';}
tick=false;}
var tick=false;function onScroll(){if(!tick){tick=true;requestAnimationFrame(frame);}}
addEventListener('scroll',onScroll,{passive:true});addEventListener('resize',onScroll);frame();
var sel='section:not(.hero) h2,.eyebrow,.split-b,.facts,.chips li,.rec,.promos li,.menu-part,.menu-card,.story,.grid figure,details,.route,iframe';
var els=[].slice.call(d.querySelectorAll(sel));
if('IntersectionObserver' in window&&!reduce){
els.forEach(function(e){e.classList.add('rv');var sib=e.parentNode?[].indexOf.call(e.parentNode.children,e):0;e.style.setProperty('--rd',((sib%4)*0.09)+'s');});
var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target);}});},{rootMargin:'0px 0px -8% 0px',threshold:0.05});
els.forEach(function(e){io.observe(e);});}
var links=[].slice.call(d.querySelectorAll('.top nav a'));
if('IntersectionObserver' in window){var map={};links.forEach(function(a){map[a.getAttribute('href').slice(1)]=a;});
var so=new IntersectionObserver(function(es){es.forEach(function(x){var a=map[x.target.id];if(a&&x.isIntersecting){links.forEach(function(l){l.classList.remove('on');});a.classList.add('on');}});},{rootMargin:'-45% 0px -50% 0px'});
Object.keys(map).forEach(function(id){var t=d.getElementById(id);if(t)so.observe(t);});}
})();
