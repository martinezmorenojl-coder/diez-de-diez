/* ---------- Efectos sonoros ---------- */
/* Todo se genera con Web Audio, sin archivos. El contexto nace con el primer toque y se reanuda si el móvil lo para. */
const SON=(()=>{
  let ac=null,sal,rui,mudo=false;
  try{mudo=localStorage.getItem('serie-mute')==='1'}catch(e){}
  function abre(){
    if(mudo)return;
    if(ac){if(ac.state!=='running')ac.resume().catch(()=>{});return}
    try{ac=new(window.AudioContext||window.webkitAudioContext)();
      const c=ac.createDynamicsCompressor();c.threshold.value=-14;c.ratio.value=5;sal=ac.createGain();sal.gain.value=.8;sal.connect(c).connect(ac.destination);
      rui=ac.createBuffer(1,ac.sampleRate,ac.sampleRate);const d=rui.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;
      if(ac.state!=='running')ac.resume().catch(()=>{})}catch(e){ac=null}}
  for(const t of['touchend','pointerup','click','keydown'])addEventListener(t,abre,true);
  const env=(v,t,len,att)=>{const g=ac.createGain();g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(v,t+att);g.gain.exponentialRampToValueAtTime(.0001,t+len);g.connect(sal);return g};
  /* f: frecuencia inicial y final; v: volumen; len: duración; at: retraso */
  function tono(f,to,v,len,at=0,type='sine'){const t=ac.currentTime+at,o=ac.createOscillator();o.type=type;o.frequency.setValueAtTime(f,t);o.frequency.exponentialRampToValueAtTime(to,t+len);o.connect(env(v,t,len,.004));o.start(t);o.stop(t+len+.02)}
  function soplo(type,f,q,v,len,at=0,att=.003){const t=ac.currentTime+at,s=ac.createBufferSource(),b=ac.createBiquadFilter();s.buffer=rui;s.loop=true;b.type=type;b.frequency.value=f;b.Q.value=q;s.connect(b).connect(env(v,t,len,att));s.start(t,Math.random()*.9);s.stop(t+len+.02)}
  function pito(at,len){const t=ac.currentTime+at,g=ac.createGain(),m=ac.createGain(),l=ac.createOscillator();g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(.09,t+.02);g.gain.setValueAtTime(.09,t+len-.04);g.gain.linearRampToValueAtTime(.0001,t+len);
    m.gain.value=.65;l.frequency.value=36;const p=ac.createGain();p.gain.value=.35;l.connect(p).connect(m.gain);l.start(t);l.stop(t+len);
    for(const f of[2310,2440]){const o=ac.createOscillator();o.frequency.value=f;o.connect(m);o.start(t);o.stop(t+len)}m.connect(g).connect(sal);soplo('bandpass',2400,3,.05,len,at,.02)}
  const ESC=[0,2,4,7,9,12,14,16,19,21,24],nota=(n,b=392)=>b*2**(ESC[Math.min(Math.max(n,0),ESC.length-1)]/12);
  const publico=(at,v=.3)=>{soplo('bandpass',850,.6,v,2.1,at,.28);soplo('bandpass',1700,.8,v*.45,1.7,at+.05,.35)};
  const FX={
    toque(){tono(620,540,.3,.09)},
    tecla(){tono(520,440,.38,.08);soplo('highpass',2600,.7,.14,.03)},
    borra(){tono(420,240,.36,.12)},
    letra(n){tono(nota(n-1),nota(n-1),.34,.16,0,'triangle')},
    /* Acierto: sube de tono con cada uno */
    bien(n){const f=nota(n-1);tono(f,f,.26,.16,0,'triangle');tono(f*1.5,f*1.5,.26,.32,.09,'triangle');tono(f*3,f*3,.05,.3,.09)},
    no(){tono(230,170,.5,.18,0,'triangle')},
    mal(){tono(233,220,.26,.16,0,'triangle');tono(165,139,.3,.34,.13,'triangle');soplo('lowpass',420,.7,.2,.12)},
    pista(){[1047,1319,1568].forEach((f,i)=>tono(f,f,.18,.24,i*.07))},
    /* Pase: 0 patada, 1 bote, 2 palmada */
    pase(k){if(k===1){tono(230,95,.7,.14);soplo('lowpass',700,.8,.25,.05);tono(180,80,.22,.1,.16)}else if(k===2){soplo('bandpass',1400,.9,1.1,.07);tono(260,130,.5,.11)}else{tono(210,60,.9,.17);soplo('lowpass',1400,.8,.7,.06)}},
    /* Lo has completado: fanfarria y grada */
    fin(){[523,659,784,1047].forEach((f,i)=>tono(f,f,.22,.2,i*.1,'triangle'));for(const f of[523,784,1047,1319])tono(f,f,.12,.9,.42,'triangle');publico(.3)},
    /* Se acabó sin completarlo: tres pitidos del árbitro */
    final(){pito(.25,.16);pito(.5,.16);pito(.75,.55)}
  };
  let hecho=false;
  const son=(n,x)=>{hecho=true;if(mudo||!ac)return;try{FX[n](x)}catch(e){}};
  /* Los botones que no tienen sonido propio dan un toque suave. Se mira al empezar el clic porque el juego puede repintarlos */
  let boton=false;
  addEventListener('click',e=>{hecho=false;boton=!!e.target.closest?.('button:not([type=submit]),a')},true);
  addEventListener('click',()=>{if(boton&&!hecho)son('toque')});
  const PALABRA={es:'Sonido',en:'Sound',nl:'Geluid',de:'Ton',it:'Audio',el:'Ήχος',sv:'Ljud',da:'Lyd',bg:'Звук'};
  const botones=[];
  function rotula(){for(const b of botones){b.setAttribute('aria-label',PALABRA[document.documentElement.lang]||'Sonido');b.setAttribute('aria-pressed',!mudo);b.querySelector('.on').style.display=mudo?'none':'';b.querySelector('.off').style.display=mudo?'':'none'}}
  function botonSonido(){const b=document.createElement('button');b.type='button';b.className='son';
    b.innerHTML='<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" style="display:block;width:24px;height:24px;margin:auto" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5Z" fill="currentColor"/><path class="on" d="M15.5 9a4.2 4.2 0 0 1 0 6M18 6.2a8.2 8.2 0 0 1 0 11.6"/><path class="off" d="M16 9.5l5 5M21 9.5l-5 5"/></svg>';
    b.addEventListener('click',()=>{mudo=!mudo;try{localStorage.setItem('serie-mute',mudo?'1':'0')}catch(e){}abre();rotula()});botones.push(b);rotula();return b}
  return{son,botonSonido,rotula}
})();
/* El juego marca cada jugada con la clase de #msg; aquí se mira qué ha cambiado en el tablero y suena lo que toca */
{
const $=i=>document.getElementById(i),{son,botonSonido}=SON;
document.querySelector('header nav').append(botonSonido());
const mira=()=>({ok:document.querySelectorAll('#board .hit').length,mal:document.querySelectorAll('#lives .lost').length,fin:!$('end').hidden});
let a=mira();
new MutationObserver(()=>{const b=mira(),c=$('msg').className,total=$('board').children.length;
  if(c==='good'&&b.ok>a.ok)son(b.ok===total?'fin':'bien',Math.ceil(b.ok/total*10));
  else if(c==='bad'&&b.mal>a.mal){son('mal');if(b.fin)son('final')}
  else if(c==='bad')son('no');
  a=b}).observe($('msg'),{attributes:true,attributeFilter:['class']});
$('giveUp').addEventListener('click',()=>son('final'));
}
