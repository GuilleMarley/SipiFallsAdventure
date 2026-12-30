(() => {
 const menu=document.querySelector('#nav-links'), toggle=document.querySelector('.navbtn');
 toggle?.addEventListener('click',()=>{const open=menu.classList.toggle('open');toggle.setAttribute('aria-expanded',String(open));});
 document.addEventListener('keydown',e=>{if(e.key==='Escape'){document.querySelectorAll('details[open].navdrop').forEach(x=>x.open=false);if(menu?.classList.contains('open')){menu.classList.remove('open');toggle.setAttribute('aria-expanded','false');toggle.focus();}}});
 document.addEventListener('click',e=>{document.querySelectorAll('details[open].navdrop').forEach(x=>{if(!x.contains(e.target))x.open=false;});});
 const form=document.querySelector('#booking');
 if(form)form.addEventListener('submit',e=>{e.preventDefault();const f=new FormData(form);const msg=['Hello Sipi Falls Adventure! I would like to enquire about a visit.', 'Activity: '+f.get('activity'),f.get('date')?'Preferred date: '+f.get('date'):'', 'Travellers: '+f.get('people'),f.get('note')?'Message: '+f.get('note'):''].filter(Boolean).join('\n');location.href='https://wa.me/256752335809?text='+encodeURIComponent(msg);});
})();
