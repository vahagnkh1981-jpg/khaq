/* ԽԱՔ Արտադրություն — общий слой Mini App: дата отчёта, черновик, отправка боту. Экраны не меняет. */
(function(){
const TG=window.Telegram&&window.Telegram.WebApp;
if(TG){try{TG.ready();TG.expand();}catch(e){}}
const qs=new URLSearchParams(location.search);
const pad=n=>String(n).padStart(2,'0');
/* дата отчёта по часам телефона: после полуночи (до 8:00) — ещё вчерашний день (решение владельца 06.12).
   Дата из кнопки не используется: если ноутбук был выключен в 8:00, на старой кнопке осталась бы вчерашняя дата. */
const t0=new Date(Date.now()-((new Date().getHours()<8)?8*3600e3:0));
let iso=t0.getFullYear()+'-'+pad(t0.getMonth()+1)+'-'+pad(t0.getDate());
if(/^\d{4}-\d{2}-\d{2}$/.test(qs.get('test')||''))iso=qs.get('test');
/* 12.12: просмотр владельца — в адресе после # то, что работник отправил (JSON, base64url); дата берётся из отчёта */
let VIEW=null;
/* 21.12: данные и в ?v= (Telegram дописывает в # свои tgWebApp… и затирал их), # — для старых ссылок */
const RAW=(()=>{if(qs.get('v'))return qs.get('v');const h=location.hash.slice(1);if(!h||h.startsWith('tgWebApp'))return'';return h.split('&tgWebApp')[0].split('#')[0]})();
if(qs.get('ro')==='1'&&RAW){try{let b=RAW.replace(/-/g,'+').replace(/_/g,'/');while(b.length%4)b+='=';VIEW=JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(b),c=>c.charCodeAt(0))))}catch(e){VIEW=null}}
if(VIEW&&/^\d{4}-\d{2}-\d{2}$/.test(VIEW.d||''))iso=VIEW.d;
const [Y,M,D]=iso.split('-');
const K={date:iso,dt:D+'.'+M,tg:TG};
const ls={get(k,def){try{const v=localStorage.getItem(k);return v?JSON.parse(v):def}catch(e){return def}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
K.ls=ls;
let saver=null;
K.onSave=f=>{saver=f};
const save=()=>{if(saver)try{saver()}catch(e){}};
document.addEventListener('input',()=>setTimeout(save,0),true);
document.addEventListener('click',()=>setTimeout(save,0),true);
document.addEventListener('submit',()=>setTimeout(save,0),true);
document.addEventListener('change',()=>setTimeout(save,0),true);
window.addEventListener('pagehide',save);
document.addEventListener('visibilitychange',save);
K.save=save;
/* убрать старые черновики (старше 10 дней) */
try{Object.keys(localStorage).forEach(k=>{const m=k.match(/_day_(\d{4}-\d{2}-\d{2})$/);if(m&&(new Date(iso)-new Date(m[1]))>864e6)localStorage.removeItem(k)})}catch(e){}
K.send=function(obj){
 obj.d=iso;obj.v_=1;
 const s=JSON.stringify(obj);const bytes=new TextEncoder().encode(s).length;
 if(bytes>4096){alert('Too much data ('+bytes+' bytes). Please call the owner. / Շատ տվյալ է, զանգահարեք։');return false}
 if(TG&&TG.initData!==undefined&&TG.platform!=='unknown'){try{TG.sendData(s);return true}catch(e){alert('Error / Սխալ: '+e.message);return false}}
 window.__khaq_last=s;
 if(qs.get('test')){console.log('KHAQ send (test):',s);return true}
 alert('Not sent! Open this screen from the button in the Telegram bot @khaq_production_bot.\nՉի ուղարկվել։ Բացեք Telegram-ի բոտի կոճակից։');return false;
};
/* 12.12: режим владельца «только просмотр» (?ro=1, кнопка из бота продаж): отправка выключена, сверху плашка */
K.ro=qs.get('ro')==='1';K.view=VIEW;
if(K.ro){
 K.send=function(){alert('👁 Только просмотр — отправить нельзя.');return false};
 const bar=()=>{if(document.getElementById('ro_bar'))return;const b=document.createElement('div');b.id='ro_bar';b.textContent='👁 Только просмотр · отправить нельзя';b.style.cssText='position:sticky;top:0;z-index:9999;background:#fde68a;color:#222;text-align:center;font:600 14px sans-serif;padding:6px';document.body.prepend(b);const st=document.createElement('style');st.textContent='.phone{height:calc(100vh - 30px)!important;height:calc(100dvh - 30px)!important}';document.head.appendChild(st)};
 if(document.body)bar();else document.addEventListener('DOMContentLoaded',bar);
}
window.KHAQ=K;
})();
