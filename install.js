// Installing: a native prompt where the browser has one (Android, desktop), steps on iPhone. Also offline use and updates.
{
const $=i=>document.getElementById(i),b=$('install'),d=$('idlg');
const app=matchMedia('(display-mode: standalone)').matches||navigator.standalone;
const ios=/iPhone|iPad|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
let ask=null;
b.hidden=!!app;
$('isteps').innerHTML=(ios?['Open this page in <b>Safari</b>, if it isn’t already.','Tap the <b>Share</b> icon, a square with an arrow. It may be behind the <b>…</b> button.','Scroll down and tap <b>Add to Home Screen</b>.','Tap <b>Add</b>.']
 :['Open this page in <b>Chrome</b>, if it isn’t already.','Open the browser’s <b>menu</b>.','Tap <b>Install app</b> or <b>Add to Home screen</b>.']).map(x=>`<li>${x}</li>`).join('');
addEventListener('beforeinstallprompt',e=>{e.preventDefault();ask=e});
addEventListener('appinstalled',()=>{b.hidden=true;if(d.open)d.close()});
b.onclick=()=>{if(ask){const a=ask;ask=null;a.prompt()}else d.showModal()};
$('iclose').onclick=()=>d.close();
d.onclick=e=>{if(e.target===d)d.close()};
$('newver').onclick=()=>location.reload();
if('serviceWorker'in navigator){
 const sw=navigator.serviceWorker,had=!!sw.controller;let used=false,done=false;
 addEventListener('pointerdown',()=>used=true,{capture:true});
 document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')sw.getRegistration().then(r=>r?.update()).catch(()=>{})});
 // a new version loads straight away if nothing has been tapped yet; otherwise a button offers it
 sw.addEventListener('controllerchange',()=>{if(!had||done)return;done=true;if(used)$('newver').hidden=false;else location.reload()});
 sw.register('sw.js',{updateViaCache:'none'}).catch(()=>{});
}
}
