(function(){
var links=[].slice.call(document.querySelectorAll('a.lb'));
if(!links.length||typeof HTMLDialogElement==='undefined')return;
var d=document.createElement('dialog');d.className='lbx';
d.innerHTML='<button type="button" class="lbx-x" aria-label="__CLOSE__">&times;</button><button type="button" class="lbx-p" aria-label="__PREV__">&#8249;</button><button type="button" class="lbx-n" aria-label="__NEXT__">&#8250;</button><figure><img alt=""><figcaption></figcaption></figure>';
document.body.appendChild(d);
var img=d.querySelector('img'),cap=d.querySelector('figcaption'),group=[],cur=0;
function show(i){cur=(i+group.length)%group.length;var a=group[cur];img.src=a.href;img.alt=a.getAttribute('data-cap')||'';cap.textContent=img.alt;}
links.forEach(function(a){a.addEventListener('click',function(e){
e.preventDefault();var g=a.getAttribute('data-g');
group=links.filter(function(x){return x.getAttribute('data-g')===g;});
show(group.indexOf(a));d.showModal();});});
d.querySelector('.lbx-x').onclick=function(){d.close();};
d.querySelector('.lbx-p').onclick=function(){show(cur-1);};
d.querySelector('.lbx-n').onclick=function(){show(cur+1);};
d.addEventListener('click',function(e){if(e.target===d)d.close();});
d.addEventListener('keydown',function(e){if(e.key==='ArrowLeft')show(cur-1);else if(e.key==='ArrowRight')show(cur+1);});
d.addEventListener('close',function(){img.removeAttribute('src');});
})();
