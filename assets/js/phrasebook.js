(function(){
  function norm(s){return (s||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();}
  var items=[].slice.call(document.querySelectorAll('.pb-item'));
  items.forEach(function(el){el._q=norm(el.getAttribute('data-q'))+' '+(el.getAttribute('data-zh')||'');});
  var q=document.getElementById('pb-q'),count=document.getElementById('pb-count');
  function run(){
    var t=norm(q.value).trim(),parts=t.split(/\s+/).filter(Boolean),n=0;
    items.forEach(function(el){
      var ok=parts.every(function(p){return el._q.indexOf(p)>-1;});
      el.hidden=!ok; if(ok)n++;
    });
    [].slice.call(document.querySelectorAll('.pb-sec')).forEach(function(s){
      var vis=s.querySelectorAll('.pb-item:not([hidden])').length;
      s.hidden=(parts.length>0&&vis===0);
      [].slice.call(s.querySelectorAll('.pb-group')).forEach(function(g){
        var nx=g.nextElementSibling; g.hidden=nx&&nx.querySelectorAll('.pb-item:not([hidden])').length===0;
      });
    });
    count.textContent=n+' phrase'+(n===1?'':'s');
  }
  q.addEventListener('input',run);
  try{var m=/[?&]q=([^&]*)/.exec(location.search);if(m){q.value=decodeURIComponent(m[1].replace(/\+/g,' '));}}catch(e){}
  run();
  var ov=document.getElementById('pb-show'),big=ov.querySelector('.big'),small=ov.querySelector('.small');
  document.addEventListener('click',function(e){
    var b=e.target.closest('.pb-show-btn');
    if(b){var li=b.closest('.pb-item');big.textContent=li.getAttribute('data-zh');
      small.innerHTML='';var d=document.createElement('div');d.textContent=li.getAttribute('data-en');
      var i=document.createElement('i');i.textContent=li.getAttribute('data-py');d.appendChild(i);small.appendChild(d);
      ov.classList.add('on');return;}
    if(e.target.closest('#pb-show .close')||e.target===ov)ov.classList.remove('on');
  });
  document.addEventListener('keydown',function(e){if(e.key==='Escape')ov.classList.remove('on');});
})();
