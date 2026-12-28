#!/usr/bin/env python3
"""Fabrique android/assets/index.html à partir de index.html.

- police Overpass embarquée (l'appli marche sans réseau)
- couleurs light-dark() réécrites pour les WebView plus anciennes
- bandeau « nouvelle version disponible » (dernière Release GitHub)
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()


def R(a, b):
    global h
    if a not in h:
        sys.exit('Texte introuvable dans index.html : ' + a[:90])
    h = h.replace(a, b, 1)


R('<link href="https://fonts.googleapis.com/css2?family=Overpass:wght@400;600;800&display=swap" rel="stylesheet">',
  "<style>@font-face{font-family:Overpass;src:url(overpass.woff2) format('woff2');font-weight:100 900;font-display:swap}</style>")

LD = re.compile(r'(--[\w-]+):light-dark\(([^,()]+),([^,()]+)\)')
sombre = ';'.join(f'{n}:{d}' for n, _, d in LD.findall(h))
if not sombre:
    sys.exit('Couleurs light-dark() introuvables dans index.html')
h = LD.sub(r'\1:\2', h)
if 'light-dark(' in h:
    sys.exit('Il reste un light-dark() non converti')
R('</style></head>', '@media(prefers-color-scheme:dark){:root{' + sombre + '}}\n</style></head>')

UPDATE = r"""<script>
/* ---------- nouvelle version disponible ---------- */
(function(){
  const REPO='0xilos/pepito-argent',APK='PepitoArgent.apk';
  const cur=(window.AndroidApp&&AndroidApp.version)?AndroidApp.version():null;
  if(!cur)return;
  const plusRecent=(a,b)=>{const x=a.split('.').map(Number),y=String(b).split('.').map(Number);for(let i=0;i<Math.max(x.length,y.length);i++){const d=(x[i]||0)-(y[i]||0);if(d)return d>0}return false};
  const e=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  let derniere=0;
  function afficher(v,notes,url){
    if(document.getElementById('maj'))return;
    const st=document.createElement('style');
    st.textContent='#maj{position:fixed;left:10px;right:10px;top:10px;z-index:99;background:var(--land);color:var(--ink);border:2px solid var(--route);border-radius:12px;padding:14px 16px;box-shadow:0 12px 40px rgba(0,0,0,.35)}#maj b,#maj small{display:block}#maj small{color:var(--soft);font-size:14px}#maj .r{display:flex;gap:8px;margin-top:12px}#maj button{flex:1}';
    document.head.appendChild(st);
    const d=document.createElement('div');d.id='maj';d.setAttribute('role','status');
    d.innerHTML='<b>Nouvelle version '+e(v)+' disponible</b><small>'+e(notes||'Une mise à jour est prête à être installée.')+'</small><div class="r"><button class="go" data-maj="go">Mettre à jour</button><button data-maj="no">Plus tard</button></div>';
    d.addEventListener('click',ev=>{
      const b=ev.target.closest('[data-maj]');if(!b)return;
      if(b.dataset.maj==='no'){d.remove();return}
      d.querySelector('small').textContent='Le téléchargement démarre. Quand il est fini, ouvre '+APK+' puis appuie sur Installer : tes données restent.';
      b.textContent='Téléchargement lancé';b.disabled=true;
      AndroidApp.openUrl(url);
    });
    document.body.appendChild(d);
  }
  function verifier(){
    if(Date.now()-derniere<30*60*1000)return;
    derniere=Date.now();
    fetch('https://api.github.com/repos/'+REPO+'/releases/latest',{headers:{Accept:'application/vnd.github+json'}})
      .then(r=>r.ok?r.json():null).then(rel=>{
        if(!rel)return;
        const v=String(rel.tag_name||'').replace(/^v/i,'');
        if(!/^\d+(\.\d+)*$/.test(v)||!plusRecent(v,cur))return;
        const as=rel.assets||[],a=as.find(x=>x.name===APK)||as.find(x=>/\.apk$/i.test(x.name));
        if(a)afficher(v,String(rel.body||'').split('\n')[0].slice(0,140),a.browser_download_url);
      }).catch(()=>{});
  }
  verifier();
  document.addEventListener('visibilitychange',()=>{if(!document.hidden)verifier()});
})();
</script>"""
R('</body></html>', UPDATE + '</body></html>')

DST = os.path.join(ROOT, 'android', 'assets', 'index.html')
open(DST, 'w', encoding='utf-8').write(h)
print('android/assets/index.html généré')
