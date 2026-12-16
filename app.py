import os, http.server, socketserver
PORT = int(os.environ.get("PORT", 10000))
HTML = r"""<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Rüya, Burç, Fal & Mesaj Dünyası PRO</title>
<meta name="google-adsense-account" content="ca-pub-1891402470652561">
<script async src="https://googlesyndication.com" crossorigin="anonymous"></script>
<style>
*{box-sizing:border-box}
body{margin:0;padding:12px 12px 95px 12px;font-family:'Segoe UI',system-ui,sans-serif;color:#f8fafc;min-height:100vh;background:linear-gradient(-45deg,#0f172a,#3b0764,#1e1b4b,#831843,#064e3b);background-size:400% 400%;animation:bg 12s ease infinite;overflow-x:hidden}
@keyframes bg{0%{background-position:0% 50%}50%{background-position:100% 50%}100%{background-position:0% 50%}}
#fx{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:1}
.w{position:relative;z-index:2;max-width:880px;margin:0 auto}
.top{background:rgba(15,23,42,.88);border:1.5px solid #c084fc;border-radius:14px;padding:8px 14px;display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;margin-bottom:12px}
.hero{background:linear-gradient(135deg,#a855f7,#ec4899,#f59e0b);border-radius:20px;padding:18px;text-align:center;margin-bottom:14px;box-shadow:0 10px 30px rgba(236,72,153,.4)}
.tabs{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:8px;margin-bottom:14px}
.tb{padding:11px 8px;border-radius:14px;border:1px solid #475569;background:rgba(15,23,42,.88);color:#e2e8f0;font-weight:800;font-size:13px;cursor:pointer}
.tb.on{background:linear-gradient(90deg,#ec4899,#8b5cf6,#06b6d4);color:#fff;border-color:#fff}
.card{background:rgba(15,23,42,.9);border:1px solid #a855f7;border-radius:18px;padding:16px}
.pn{display:none}.pn.on{display:block}
textarea,input[type="text"],select{width:100%;padding:11px;border-radius:12px;border:1px solid #475569;background:#090d16;color:#fff;font-size:14px;margin-bottom:10px}
.ab{width:100%;padding:12px;border:none;border-radius:12px;background:linear-gradient(90deg,#ec4899,#8b5cf6);color:#fff;font-weight:800;font-size:15px;cursor:pointer}
.row{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:10px}
.ch{background:#1e293b;border:1px solid #475569;color:#fff;padding:6px 11px;border-radius:20px;font-size:12px;font-weight:700;cursor:pointer}
.bg{display:grid;grid-template-columns:repeat(auto-fill,minmax(115px,1fr));gap:8px}
.bb{padding:10px 6px;border-radius:12px;border:1px solid #475569;background:#1e293b;color:#fff;font-weight:800;font-size:13px;cursor:pointer}
.out{margin-top:12px;padding:14px;border-radius:14px;background:#090d16;border:1.5px solid #38bdf8;line-height:1.6;display:none}
.mc{background:#090d16;border:1px solid #334155;border-radius:14px;padding:12px;margin-bottom:10px}
.rd{position:fixed;left:0;right:0;bottom:0;z-index:20;background:rgba(9,13,22,.96);border-top:1.5px solid #ec4899;padding:8px 12px}
.ri{max-width:880px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;font-size:12.5px}
.ri select{width:auto;margin:0;padding:5px 8px;font-size:12px}
</style></head><body><canvas id="fx"></canvas><div class="w">
<div class="top"><div>🌹 <strong>Rüya, Burç, Fal &amp; Mesaj PRO ULTRA</strong></div>
<div style="display:flex;gap:8px;flex-wrap:wrap">
<button type="button" onclick="renkDegis()" style="background:#8b5cf6;color:#fff;border:none;border-radius:8px;padding:6px 10px;font-weight:800;font-size:12px;cursor:pointer">🎨 Arka Plan</button>
<button type="button" onclick="alert('Taray?c? men?s?nden Ana Ekrana Ekle diyerek telefonunuza uygulama gibi kurabilirsiniz!')" style="background:#22c55e;color:#052e16;border:none;border-radius:8px;padding:6px 10px;font-weight:800;font-size:12px;cursor:pointer">⬇️ Uygulamayı İndir / Kur</button>
</div></div>
<div class="hero"><h1 style="margin:0 0 6px 0;font-size:24px">✨ Rüya, Burç, Fal & Mesaj Dünyası PRO</h1><p style="margin:0;font-size:13px">Rüyanı yorumla, günlük burcunu oku, kahve falına bak, Cuma &amp; Günaydın mesajlarını tek tıkla WhatsApp'ta paylaş!</p></div>
<div class="tabs">
<button type="button" class="tb on" onclick="ac(0,this)">🌙 Rüya Tabiri</button>
<button type="button" class="tb" onclick="ac(1,this)">♈ Günlük Burç</button>
<button type="button" class="tb" onclick="ac(2,this)">☕ Kahve Falı</button>
<button type="button" class="tb" onclick="ac(3,this)">💌 Hazır Mesajlar</button>
<button type="button" class="tb" onclick="ac(4,this)">❤️ Aşk Uyumu</button>
<button type="button" class="tb" onclick="ac(5,this)">😂 Espri &amp; Spiker</button>
</div>
<div class="card">
<div class="pn on" id="p0"><h2 style="margin-top:0">🌙 Detaylı Rüya Tabiri</h2><div class="row"><span class="ch" onclick="hr('Rüyamda berrak su gördüm')">💧 Su</span><span class="ch" onclick="hr('Rüyamda altın gördüm')">🪙 Altın</span><span class="ch" onclick="hr('Rüyamda yılan gördüm')">🐍 Yılan</span><span class="ch" onclick="hr('Rüyamda uçtuğumu gördüm')">🕊️ Uçmak</span><span class="ch" onclick="hr('Rüyamda para gördüm')">💵 Para</span><span class="ch" onclick="hr('Rüyamda bebek gördüm')">👶 Bebek</span></div><textarea id="ri" rows="3" placeholder="Rüyanızı buraya yazın..."></textarea><button type="button" class="ab" onclick="ry()">🔮 Rüyamı Yorumla</button><div class="out" id="ro"></div><button id="sb_ro" type="button" onclick="spiker(document.getElementById('ro').innerText)" style="margin-top:8px;background:#f59e0b;color:#052e16;border:none;border-radius:8px;padding:6px 12px;font-weight:800;cursor:pointer">🎙️ Sesli Dinle</button></div>
<div class="pn" id="p1"><h2 style="margin-top:0">♈ 12 Günlük Burç Yorumu</h2><div class="bg" id="bg"></div><div class="out" id="bo"></div></div>
<div class="pn" id="p2"><h2 style="margin-top:0">☕ Canlı Kahve Falı</h2><input type="file" accept="image/*" style="margin-bottom:10px;color:#fff"><input type="text" id="fn" value="Genel & Aşk"><button type="button" class="ab" onclick="fb()">☕ Fincanımı Yorumla</button><div class="out" id="fo"></div></div>
<div class="pn" id="p3"><h2 style="margin-top:0">💌 Hazır Mesajlar (Cuma, Günaydın, Aşk)</h2><div class="row" id="mk"></div><div id="ml"></div></div>
<div class="pn" id="p5"><h2 style="margin-top:0">😂 Günün Esprisi &amp; Sesli Spiker</h2>
<div id="espriKutu" style="padding:15px;border-radius:14px;background:#090d16;border:1.5px solid #f59e0b;font-size:15px;line-height:1.6;margin-bottom:12px"></div>
<div style="display:flex;gap:8px;flex-wrap:wrap">
<button type="button" class="ab" style="flex:1;min-width:140px" onclick="yeniEspri()">🎲 Yeni Espri</button>
<button type="button" class="ab" style="flex:1;min-width:140px;background:linear-gradient(90deg,#f59e0b,#ef4444)" onclick="spikerOku(document.getElementById('espriKutu').innerText)">🎙️ Spiker Okusun</button>
<button type="button" class="ab" style="flex:1;min-width:120px;background:#3b82f6" onclick="espriWa()">💬 WhatsApp</button>
</div></div>
<div class="pn" id="p4"><h2 style="margin-top:0">❤️ Aşk Uyumu Hesaplayıcı</h2><input type="text" id="a1" placeholder="Senin Adın..."><input type="text" id="a2" placeholder="Sevdiğinin Adı..."><button type="button" class="ab" onclick="ah()">❤️ Aşk Uyumunu Hesapla</button><div class="out" id="ao"></div></div>
</div>
<footer style="margin-top:16px;padding:12px;background:rgba(15,23,42,.85);border:1px solid #334155;border-radius:14px;text-align:center;font-size:12px;color:#94a3b8">Rüya, Burç, Fal &amp; Mesaj Pro &bull; Hakkımızda &bull; Gizlilik Politikası &bull; İletişim: mertmertacar403@gmail.com</footer>
</div>
<div class="rd"><div class="ri">
<div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap"><strong style="color:#f472b6">📻 RADYO:</strong>
<select id="rs" onchange="rd()"><option value="https://streamtheworld.com">JoyTürk</option><option value="https://streamtheworld.com">Süper FM</option><option value="https://streamtheworld.com">Joy FM</option><option value="https://streamtheworld.com">Metro FM</option><option value="https://streamtheworld.com">Virgin Radio</option></select>
<button type="button" id="rp" onclick="rt()" style="background:#22c55e;color:#052e16;border:none;border-radius:8px;padding:5px 12px;font-weight:800;cursor:pointer">▶ Dinle</button></div>
<div style="display:flex;align-items:center;gap:6px"><span>🌹</span><input type="range" min="0" max="100" value="80" oninput="document.getElementById('au').volume=this.value/100" style="width:65px"></div>
</div><audio id="au"></audio></div>
<script>
const TM=["linear-gradient(-45deg,#0f172a,#3b0764,#1e1b4b,#831843,#064e3b)","linear-gradient(-45deg,#1e1b4b,#0284c7,#6d28d9,#db2777,#0f172a)","linear-gradient(-45deg,#4c0519,#be185d,#7c3aed,#ea580c,#0f172a)"];let ti=0;
function renkDegis(){ti=(ti+1)%TM.length;document.body.style.background=TM[ti];document.body.style.backgroundSize="400% 400%";}
const cv=document.getElementById("fx"),cx=cv.getContext("2d");let W=cv.width=innerWidth,H=cv.height=innerHeight;
onresize=()=>{W=cv.width=innerWidth;H=cv.height=innerHeight;};
const RK=["#ec4899","#a855f7","#38bdf8","#22c55e","#f59e0b","#f43f5e"],SM=["\u2648","\u2649","\u264a","\u264b","\u264c","\u264d","\u264e","\u264f","\u2650","\u2651","\u2652","\u2653","\u2728","\u2764\ufe0f","\🌙"];
const ds=Array.from({length:34},(_,i)=>({x:Math.random()*W,y:Math.random()*H,vy:.7+Math.random()*1.5,r:5+Math.random()*8,c:RK[i%RK.length],t:i%2,s:SM[i%SM.length]}));
const pt=[];
document.addEventListener("pointerdown",e=>{for(let i=0;i<24;i++){const a=Math.PI*2*i/24,v=2+Math.random()*5;pt.push({x:e.clientX,y:e.clientY,vx:Math.cos(a)*v,vy:Math.sin(a)*v,l:1,c:RK[i%RK.length]});}});
(function loop(){cx.clearRect(0,0,W,H);for(const o of ds){o.y+=o.vy;if(o.y>H+25){o.y=-20;o.x=Math.random()*W;}cx.save();if(o.t===0){cx.globalAlpha=.32;cx.fillStyle=o.c;cx.beginPath();cx.arc(o.x,o.y,o.r,0,6.28);cx.fill();cx.fillRect(o.x-o.r*.35,o.y-o.r*2.4,o.r*.7,o.r*2.4);}else{cx.globalAlpha=.5;cx.fillStyle=o.c;cx.font="bold "+(o.r+11)+"px sans-serif";cx.fillText(o.s,o.x,o.y);}cx.restore();}for(let i=pt.length-1;i>=0;i--){const p=pt[i];p.x+=p.vx;p.y+=p.vy;p.vy+=.12;p.l-=.025;if(p.l<=0){pt.splice(i,1);continue;}cx.save();cx.globalAlpha=p.l;cx.fillStyle=p.c;cx.beginPath();cx.arc(p.x,p.y,4,0,6.28);cx.fill();cx.restore();}requestAnimationFrame(loop);})();
function ac(i,b){document.querySelectorAll(".pn").forEach((p,k)=>p.classList.toggle("on",k===i));document.querySelectorAll(".tb").forEach(x=>x.classList.remove("on"));b.classList.add("on");}
const RY={"su":"💧 Berrak su görmek ferahlığa, helal rızka ve gönül huzuruna delalet eder.","altın":"🪙 Altın görmek sevinçli habere, maddi kazanca ve değer görmeye işarettir.","yılan":"🐍 Yılan görmek gizli bir kıskanca dikkat etmeye, uzaklaştırmak zafer kazanmaya yorumlanır.","uç":"🕊️ Uçmak hedeflere hızla ulaşmaya ve büyük ferahlığa delalet eder.","para":"💵 Para görmek toplu kazanca ve işlerin açılmasına işarettir.","bebek":"👶 Bebek görmek tertemiz başlangıca ve müjdeli habere yorumlanır."};
function hr(t){document.getElementById("ri").value=t;ry();}
function ry(){const q=(document.getElementById("ri").value||"").toLowerCase();if(!q)return alert("R?yan?z? yaz?n!");let s="🌹 G?rd🌹?n?z bu r?ya; yak?nda elinize ge?ecek hayırlı bir habere ve günül ferahl🌹?na kavu?aca🌹n?za i?aret eder ?";for(const[k,v]of Object.entries(RY))if(q.includes(k)){s=v;break;}const o=document.getElementById("ro");o.style.display="block";o.innerHTML="<strong style='color:#e879f9'>🌹 Rüya Yorumunuz:</strong><br>"+s;}
const BC=[["♈ Koç","Enerjin zirvede! Yeni bir ad?m atmak i?in harika bir g?n."],["♉ Boğa","Maddi konularda rahatlayaca🌹n bereketli bir g?ndesin."],["♊ İkizler","Bekledi?in g?zel telefon veya mesaj g?n i?inde gelecek."],["♋ Yengeç","Sezgilerin ?ok g🌹l?; aile ve a?k hayat?nda g?zel geli?meler var."],["♌ Aslan","Parlad🌹?n ve takdir g?rece?in s?rprizlerle dolu bir g?n."],["♍ Başak","Planl? hareket etmen sayesinde b?y?k bir f?rsat yakalayacaks?n."],["♎ Terazi","?li?kilerde uyum ve romantizm ?n planda!"],["♏ Akrep","Kararl?l🌹?nla t?m engelleri a?aca🌹n g🌹l? bir g?n."],["♐ Yay","Yenilik, ne?e ve g?zel haberler seninle!"],["♑ Oğlak","Sabr?n?n ve eme?inin meyvesini toplama zaman?."],["♒ Kova","Yarat?c? fikirlerinle fark yarataca🌹n bir g?ndesin."],["♓ Balık","Hayallerinin ger?e?e d?n🌹meye ba?lad🌹? huzurlu bir g?n."]];
const bg=document.getElementById("bg");BC.forEach(([a,y])=>{const b=document.createElement("button");b.type="button";b.className="bb";b.textContent=a;b.onclick=()=>{const o=document.getElementById("bo");o.style.display="block";o.innerHTML="<strong style='color:#38bdf8'>"+a+" - G?nl?k Yorum:</strong><br>"+y;};bg.appendChild(b);});
function fb(){const f=["? Fincan ortas?nda ayd?nl?k uzun bir yol ve y?ld?z var! Bekledi?in haber kap?da.","? Fincan kenar?nda ku? g?r?n?yor; uzaktan sevin?li bir telefon gelecek.","? Taba🌹nda berrak akarsu ve kalp var; günül ve k?smet kap?lar?n a🌹l?yor."];const o=document.getElementById("fo");o.style.display="block";o.textContent=f[Math.floor(Math.random()*f.length)];}
const MS={
"\🕌 Hay\u0131rl\u0131 Cumalar":[
"Rabbim bu m\u00fcbarek Cuma g\u00fcn\u00fc h\u00fcrmetine hay\u0131rl\u0131 dualar\u0131m\u0131z\u0131 kabul eylesin. Cuman\u0131z m\u00fcbarek olsun \🕌\🤲",
"G\u00f6n\u00fcller duada birle\u015fince Cumalar g\u00fczelle\u015fir. Evinize bereket, kalbinize huzur dolsun. Hay\u0131rl\u0131 Cumalar \🌹"
],
"\u2600\ufe0f G\u00fcnayd\u0131n":[
"G\u00fcnayd\u0131n! Yeni g\u00fcn sana sa\u011fl\u0131k, huzur, bereket ve mutluluk getirsin \u2600\ufe0f",
"Sabah\u0131n \u0131\u015f\u0131\u011f\u0131 g\u00f6nl\u00fcne do\u011fsun, bug\u00fcn tuttu\u011fun her i\u015f rast gitsin. G\u00fcnayd\u0131n! \🌼"
],
"\u2728 Kandil & Bayram":[
"Bu m\u00fcbarek gecenin feyzi \u00fczerinize olsun, dualar\u0131n\u0131z kabul olsun. Hay\u0131rl\u0131 Kandiller \🕌\u2728",
"Sevdiklerinizle sa\u011fl\u0131k ve huzur dolu nice bayramlara. \u0130yi Bayramlar \🍬\🌸"
],
"\u2764\ufe0f Sevgili & A\u015fk":[
"Sen benim her sabah uyand\u0131\u011f\u0131mda \u015f\u00fckretti\u011fim en g\u00fczel sebebimsin. Seni \u00e7ok seviyorum \u2764\ufe0f",
"G\u00f6zlerine bakt\u0131\u011f\u0131mda d\u00fcnyadaki t\u00fcm yorgunlu\u011fum bitiyor. \u0130yi ki vars\u0131n \u2764\ufe0f\u2728"
],
"\🌙 \u0130yi Geceler":[
"G\u00fcn\u00fcn yorgunlu\u011fu geride kals\u0131n, y\u0131ld\u0131zlar uykuna e\u015flik etsin. \u0130yi geceler \🌙\u2728",
"Huzur dolu bir uyku ve tatl\u0131 r\u00fcyalar seninle olsun. Allah rahatl\u0131k versin, iyi geceler \🌌\💫"
]
};
const mk=document.getElementById("mk"),ml=document.getElementById("ml");
function mAc(k){ml.innerHTML="";(MS[k]||[]).forEach(tx=>{const c=document.createElement("div");c.className="mc";c.innerHTML=`<div style="margin-bottom:8px">${tx}</div><div style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" onclick="navigator.clipboard.writeText(this.dataset.t);this.textContent='\📋 Kopyaland?'" data-t="${tx}" style="background:#3b82f6;color:#fff;border:none;border-radius:8px;padding:6px 11px;font-weight:700;font-size:12px;cursor:pointer">\📋 Kopyala</button><a href="https://whatsapp.com{encodeURIComponent(tx)}" target="_blank" style="background:#22c55e;color:#052e16;border-radius:8px;padding:6px 11px;font-weight:800;font-size:12px;text-decoration:none">💬 WhatsApp</a></div>`;ml.appendChild(c);});}
Object.keys(MS).forEach(k=>{const b=document.createElement("button");b.type="button";b.className="ch";b.textContent=k;b.onclick=()=>mAc(k);mk.appendChild(b);});mAc("🕌 Hayırlı Cumalar");
function ah(){const x=(document.getElementById("a1").value||"").trim(),y=(document.getElementById("a2").value||"").trim();if(!x||!y)return alert("?ki ismi de yaz?n!");const s=79+((x.length*7+y.length*13)%21);const o=document.getElementById("ao");o.style.display="block";o.innerHTML=`<strong style="color:#f472b6;font-size:18px">🌹 %${s} M?kemmel Uyum!</strong><br>${x} ve ${y} aras?ndaki enerji ?ok y?ksek! 🌹`;}
let rc=false;function rt(){const a=document.getElementById("au"),b=document.getElementById("rp");if(!rc){a.src=document.getElementById("rs").value;a.play().then(()=>{rc=true;b.textContent="⏸ Durdur";b.style.background="#ef4444";b.style.color="#fff";}).catch(()=>alert("Ba?ka kanal se?in."));}else{a.pause();rc=false;b.textContent="▶ Dinle";b.style.background="#22c55e";b.style.color="#052e16";}}
function rd(){if(rc){rc=false;rt();}}
</script><script>
function spiker(tx){if(!('speechSynthesis'in window))return alert('Tarayıcı ses desteklemiyor');speechSynthesis.cancel();const u=new SpeechSynthesisUtterance((tx||'').replace(/[^a-zA-Z0-9À-ſ\s.,!?%]/g,''));u.lang='tr-TR';speechSynthesis.speak(u);}
['ro','bo','fo','ao'].forEach(id=>{const e=document.getElementById(id);if(e&&!document.getElementById('sb_'+id)){const b=document.createElement('button');b.id='sb_'+id;b.type='button';b.textContent='🎙️ Sesli Dinle';b.style.cssText='margin-top:8px;background:#f59e0b;color:#052e16;border:none;border-radius:8px;padding:6px 12px;font-weight:800;cursor:pointer';b.onclick=()=>spiker(e.innerText);e.parentNode.insertBefore(b,e.nextSibling);}});
const KB={"Koç":"Bugün yine haklısın ama kimseye anlatamıyorsun, bir çay iç sakinleş!","Boğa":"Akşam ne yesem diye düşünmekten işe odaklanamıyorsun!","İkizler":"Sabah başka akşam başka karar alıyorsun, içindeki iki kişi anlaşırsa süper!","Yengeç":"Geçen yılki olayı hatırlayıp triplere girme, gül geç!","Aslan":"Aynada yine bir dünya starı görüyorsun, ışığın göz alıyor!","Başak":"Her şeyi düzeltmeye çalışma, biraz dağınık kalsın!","Terazi":"Ne giyeceğine karar verene kadar akşam olabilir!","Akrep":"Dedektiflik modun yine açık ama fazla kurcalama, keyfine bak!","Yay":"Aklın yine tatilde ve gezmekte!","Oğlak":"Çalışmaktan başını kaldırmıyorsun, biraz dinlen!","Kova":"Uzaylılar gelse ilk seninle sohbet eder, fikirlerin çılgınca!","Balık":"Hayal dünyasında yine Oscar'lık film çekiyorsun!"};
document.querySelectorAll('#bg .bb').forEach(b=>{const o=b.onclick;b.onclick=()=>{if(o)o();const out=document.getElementById('bo');for(const[k,v]of Object.entries(KB))if(b.textContent.includes(k))out.innerHTML+='<div style="margin-top:8px;padding-top:8px;border-top:1px dashed #475569;color:#fbbf24"><strong>🤣 Komik Yorum:</strong> '+v+'</div>';};});
const ES=["😂 Adamın biri güneşte yanmış, ayda düz!","😂 Geçen gün taksi çevirdim, hâlâ dönüyor!","😂 Yıkanan tona ne denir? Washington!","😂 Sinemada on dakika ara dedi, aradım açmadı!","😂 Bugün çok çalıştım yoruldum... Neyse ki 5 dakika sürdü!"];let ei=0;
function ye(){ei=(ei+1)%ES.length;document.getElementById('ek').textContent=ES[ei];}
</script></body></html>"""

class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        y = self.path.split("?")[0]
        if y == "/ads.txt":
            b = b"google.com, pub-1891402470652561, DIRECT, f08c47fec0942fa0"
            self.send_response(200); self.send_header("Content-Type","text/plain"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b); return
        elif y == "/robots.txt":
            h = self.headers.get("Host","https://onrender.com")
            b = f"User-agent: *\nAllow: /\nSitemap: https://{h}/sitemap.xml\n".encode("utf-8")
            self.send_response(200); self.send_header("Content-Type","text/plain"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b); return
        elif y == "/sitemap.xml":
            h = self.headers.get("Host","https://onrender.com")
            b = f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://sitemaps.org"><url><loc>https://{h}/</loc><changefreq>daily</changefreq><priority>1.0</priority></url></urlset>'.encode("utf-8")
            self.send_response(200); self.send_header("Content-Type","application/xml"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b); return
        b = HTML.encode("utf-8")
        self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)

socketserver.ThreadingTCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(("0.0.0.0", PORT), H) as s:
    s.serve_forever()
