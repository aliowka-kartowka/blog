const theme=document.querySelector('#theme');
try { if(localStorage.getItem('theme')==='dark') document.body.classList.add('dark'); } catch {}
theme?.addEventListener('click',()=>{document.body.classList.toggle('dark');try{localStorage.setItem('theme',document.body.classList.contains('dark')?'dark':'light')}catch{}});
let selected='All'; const search=document.querySelector('#search');
function filter(){let n=0;document.querySelectorAll('.post-card').forEach(card=>{const visible=(selected==='All'||card.dataset.topic===selected)&&card.textContent.toLowerCase().includes((search?.value||'').toLowerCase());card.hidden=!visible;if(visible)n++});const empty=document.querySelector('#empty');if(empty)empty.hidden=n>0;}
document.querySelectorAll('[data-filter]').forEach(button=>button.addEventListener('click',()=>{selected=button.dataset.filter;document.querySelectorAll('[data-filter]').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));filter()}));search?.addEventListener('input',filter);
document.querySelectorAll('.prose pre').forEach(pre=>{pre.tabIndex=0;pre.setAttribute('aria-label','Code example')});
