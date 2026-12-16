import os
import http.server
import socketserver

PORT = int(os.environ.get("PORT", 8090))

HTML = r'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Rüya Tabirleri, Günlük Burç, Fal ve Hazır Mesajlar</title>
<style>
  :root { --bg: #0b0f19; --card: #151c2c; --card2: #1e293b; --border: #2e3b52; --primary: #ec4899; --secondary: #8b5cf6; --gold: #f59e0b; --text: #f8fafc; --muted: #94a3b8; }
  * { box-sizing: border-box; font-family: 'Segoe UI', system-ui, sans-serif; }
  body { background: var(--bg); color: var(--text); margin: 0; padding: 14px; }
  .container { max-width: 860px; margin: 0 auto; }
  .header { background: linear-gradient(135deg, #4c1d95, #831843); border: 1px solid #a855f7; border-radius: 18px; padding: 22px 16px; text-align: center; margin-bottom: 16px; }
  .header h1 { margin: 0 0 6px; font-size: 24px; }
  .header p { margin: 0; color: #e2e8f0; font-size: 14px; }
  .nav-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(145px, 1fr)); gap: 8px; margin-bottom: 16px; }
  .nav-btn { background: var(--card); border: 1px solid var(--border); color: var(--text); padding: 12px 10px; border-radius: 12px; font-weight: 700; font-size: 14px; cursor: pointer; }
  .nav-btn.active { background: linear-gradient(135deg, var(--secondary), var(--primary)); border-color: #f472b6; color: #fff; }
  .section { display: none; background: var(--card); border: 1px solid var(--border); border-radius: 18px; padding: 20px; }
  .section.active { display: block; }
  h2 { margin-top: 0; font-size: 20px; }
  input, textarea { width: 100%; background: #0b0f19; color: #fff; border: 1px solid var(--border); padding: 12px 14px; border-radius: 12px; font-size: 15px; margin-bottom: 12px; }
  .action-btn { width: 100%; background: linear-gradient(135deg, var(--primary), var(--secondary)); color: #fff; border: none; padding: 13px; border-radius: 12px; font-size: 16px; font-weight: 700; cursor: pointer; }
  .result-box { margin-top: 16px; background: #0b0f19; border: 1px solid #334155; border-left: 4px solid var(--gold); border-radius: 12px; padding: 16px; line-height: 1.6; display: none; }
  .zodiac-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(115px, 1fr)); gap: 10px; margin-bottom: 14px; }
  .zodiac-card { background: var(--card2); border: 1px solid var(--border); border-radius: 12px; padding: 12px 8px; text-align: center; cursor: pointer; }
  .zodiac-card:hover, .zodiac-card.selected { border-color: var(--primary); background: #2e1065; }
  .cat-pills { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 14px; }
  .pill { background: var(--card2); border: 1px solid var(--border); color: #e2e8f0; padding: 8px 14px; border-radius: 20px; font-size: 13px; font-weight: 600; cursor: pointer; }
  .pill.active { background: var(--primary); border-color: var(--primary); color: #fff; }
  .msg-card { background: #0b0f19; border: 1px solid var(--border); border-radius: 12px; padding: 14px; margin-bottom: 10px; }
  .msg-text { font-size: 15px; line-height: 1.5; margin-bottom: 10px; }
  .msg-actions { display: flex; gap: 8px; }
  .btn-copy, .btn-wa { flex: 1; padding: 8px; border-radius: 8px; border: none; font-weight: 700; font-size: 13px; cursor: pointer; text-align: center; text-decoration: none; }
  .btn-copy { background: #334155; color: #fff; }
  .btn-wa { background: #22c55e; color: #000; }
  .cups { display: flex; justify-content: center; gap: 16px; margin: 20px 0; }
  .cup { font-size: 46px; background: var(--card2); border: 2px solid var(--border); border-radius: 16px; padding: 16px 22px; cursor: pointer; }
  .cup:hover { transform: scale(1.08); border-color: var(--gold); }
  footer { text-align: center; color: var(--muted); font-size: 12px; margin-top: 24px; padding-top: 14px; border-top: 1px solid var(--border); }
</style>
<meta name="description" content="R?ya tabirleri, g?nl?k bur? yorumlar?, a?k uyumu ve en g?zel g?nayd?n, cuma, kandil ve bayram mesajlar? tek t?kla kopyala ve WhatsApp'ta payla?!">
<meta name="google-adsense-account" content="ca-pub-1891402470652561">
<script async src="https://googlesyndication.comca-pub-1891402470652561" crossorigin="anonymous"></script>
</head>
<body>

<div style="max-width:860px;margin:10px auto 0 auto;background:linear-gradient(90deg,#312e81,#6d28d9,#312e81);border:1.5px solid #c4b5fd;color:#fff;padding:8px 14px;border-radius:12px;display:flex;align-items:center;justify-content:center;gap:12px;flex-wrap:wrap;font-size:13px">
  <span>?? <strong>R?ya Tabirleri, Bur? &amp; Haz?r Mesajlar</strong> Cebinizde!</span>
  <button type="button" onclick="alert('Telefonunuzun taray?c? men?s?nden (? veya Payla?) Ana Ekrana Ekle se?ene?ine dokunarak uygulama gibi kurabilirsiniz!')" style="background:linear-gradient(90deg,#22c55e,#16a34a);color:#fff;border:none;border-radius:8px;padding:6px 14px;font-weight:800;font-size:12.5px;cursor:pointer">⬇️ Uygulamayı İndir / Kur</button>
</div>

<div class="container">
  <div class="header">
    <h1>✨ Rüya, Burç, Fal & Mesaj Dünyası</h1>
    <p>Rüyanı yorumla, günlük burcunu oku, falına bak ve en özel sözleri tek tıkla paylaş</p>
  </div>

  <div class="nav-grid">
    <button class="nav-btn active" onclick="openTab('ruya', this)">🌙 Rüya Tabiri</button>
    <button class="nav-btn" onclick="openTab('burc', this)">♈ Günlük Burç</button>
    <button class="nav-btn" onclick="openTab('fal', this)">☕ Kahve Falı</button>
    <button class="nav-btn" onclick="openTab('mesaj', this)">💌 Hazır Mesajlar</button>
    <button class="nav-btn" onclick="openTab('uyum', this)">💘 Aşk Uyumu</button>
  </div>

  <div id="ruya" class="section active">
    <h2>🌙 Detaylı Rüya Tabiri</h2>
    <p style="color:var(--muted); font-size:14px;">Rüyanda ne gördüğünü yaz (örneğin: <i>su, altın, yılan, uçmak, evlenmek, köpek, para, araba</i>):</p>
    <textarea id="dreamInput" rows="3" placeholder="Rüyanızı buraya yazın..."></textarea>
    <button class="action-btn" onclick="interpretDream()">🔮 Rüyamı Yorumla</button>
    <div id="dreamResult" class="result-box"></div>
  </div>

  <div id="burc" class="section">
    <h2>♈ Günlük Burç Yorumları</h2>
    <p style="color:var(--muted); font-size:14px;">Bugünkü yorumunu okumak için burcunu seç:</p>
    <div class="zodiac-grid" id="zodiacGrid"></div>
    <div id="zodiacResult" class="result-box"></div>
  </div>

  <div id="fal" class="section">
    <h2>☕ Sanal Kahve & Niyet Falı</h2>
    <p style="color:var(--muted); font-size:14px;">İçinden bir dilek tut ve bir fincana tıkla:</p>
    <div class="cups">
      <div class="cup" onclick="readFortune(1)">☕</div>
      <div class="cup" onclick="readFortune(2)">☕</div>
      <div class="cup" onclick="readFortune(3)">☕</div>
    </div>
    <div id="fortuneResult" class="result-box"></div>
  </div>

  <div id="mesaj" class="section">
    <h2>💌 Hazır Mesaj & Söz Kütüphanesi</h2>
    <div class="cat-pills">
      <button class="pill active" onclick="renderMessages('gunaydin', this)">☀️ Günaydın</button>
      <button class="pill" onclick="renderMessages('ask', this)">❤️ Sevgili & Aşk</button>
      <button class="pill" onclick="renderMessages('cikma', this)">💍 Çıkma Teklifi</button>
      <button class="pill" onclick="renderMessages('dogum', this)">🎂 Doğum Günü</button>
      <button class="pill" onclick="renderMessages('iyigeceler', this)">🌙 İyi Geceler</button>
    </div>
    <div id="messagesList"></div>
  </div>

  <div id="uyum" class="section">
    <h2>💘 İsim & Aşk Uyumu Hesaplayıcı</h2>
    <input type="text" id="name1" placeholder="Senin Adın">
    <input type="text" id="name2" placeholder="Onun Adı">
    <button class="action-btn" onclick="calcLove()">❤️ Uyumu Hesapla</button>
    <div id="loveResult" class="result-box"></div>
  </div>

  <footer>© 2026 Rüya, Burç, Fal & Mesaj Dünyası</footer>
</div>

<script>
<script>
function openTab(id, btn) {
  document.querySelectorAll('.section').forEach(function(s){ s.classList.remove('active'); });
  document.querySelectorAll('.nav-btn').forEach(function(b){ b.classList.remove('active'); });
  document.getElementById(id).classList.add('active');
  btn.classList.add('active');
}
var dreamDict = {
  "su": "Rüyada berrak su görmek ferahlığa, maddi kazanca ve ruhsal arınmaya işarettir.",
  "altın": "Rüyada altın görmek beklenmedik bir yerden gelecek güzel habere ve kazanca delalet eder.",
  "yılan": "Rüyada yılan görmek çevrendeki gizli bir rekabete karşı dikkatli olman gerektiğini gösterir.",
  "uçmak": "Rüyada uçmak özgürlüğe, hedeflerine hızla ulaşmaya ve yeni bir sayfa açmaya işarettir.",
  "evlenmek": "Rüyada evlenmek hayatında sorumluluk alacağın yeni bir başlangıca yorumlanır.",
  "köpek": "Rüyada dost canlısı köpek görmek sadık bir dosttan gelecek yardıma işarettir.",
  "para": "Rüyada kağıt para görmek yakın zamanda eline geçecek toplu bir kazanca delalet eder.",
  "araba": "Rüyada araba sürmek hayatının kontrolünü eline aldığını ve işlerinin yoluna gireceğini simgeler."
};
function interpretDream() {
  var txt = document.getElementById('dreamInput').value.trim().toLowerCase();
  var box = document.getElementById('dreamResult');
  if (!txt) { alert('Lütfen rüyanızı yazın.'); return; }
  var out = "";
  for (var key in dreamDict) {
    if (txt.indexOf(key) !== -1) out += "<strong>" + key.toUpperCase() + ":</strong> " + dreamDict[key] + "<br><br>";
  }
  box.innerHTML = out !== "" ? out + "<em>Genel Yorum: Yakın zamanda hayatında olumlu bir değişim yaşanacağına işaret ediyor.</em>" : "<strong>Özel Rüya Analizi:</strong> Gördüğün bu rüya, bir süredir düşündüğün konuların çözüme kavuşacağını ve güzel bir haber alacağını müjdeliyor.";
  box.style.display = 'block';
}
var burclar = [
  { ad: "Koç", tarih: "21 Mar - 20 Nis", ikon: "♈", yorum: "Bugün enerjin çok yüksek! Cesur adımlar atmak için harika bir gün." },
  { ad: "Boğa", tarih: "21 Nis - 20 May", ikon: "♉", yorum: "Maddi konularda rahatlayacağın gelişmeler kapıda. Sevdiklerinle vakit geçirmek iyi gelecek." },
  { ad: "İkizler", tarih: "21 May - 21 Haz", ikon: "♊", yorum: "İletişim trafiğinin yoğun olduğu bir gün. Yeni tanışmalar ve keyifli sohbetler gündemde." },
  { ad: "Yengeç", tarih: "22 Haz - 22 Tem", ikon: "♋", yorum: "Sezgilerinin çok güçlü olduğu bir gündesin. Aşk hayatında güzel bir uyum yakalıyorsun." },
  { ad: "Aslan", tarih: "23 Tem - 22 Ağu", ikon: "♌", yorum: "Girdiğin ortamlarda dikkatleri üzerine çekiyorsun. Ertelediğin bir işi kolayca tamamlayacaksın." },
  { ad: "Başak", tarih: "23 Ağu - 22 Eyl", ikon: "♍", yorum: "Detaylara olan dikkatin bugün sana büyük avantaj sağlayacak." },
  { ad: "Terazi", tarih: "23 Eyl - 23 Eki", ikon: "♎", yorum: "Aşk ve ikili ilişkilerde dengeyi bulduğun, güzel adımlar göreceğin bir gün." },
  { ad: "Akrep", tarih: "24 Eki - 22 Kas", ikon: "♏", yorum: "Kararlılığınla istediğini elde ediyorsun. Gizli kalmış bir konu senin lehine netleşebilir." },
  { ad: "Yay", tarih: "23 Kas - 21 Ara", ikon: "♐", yorum: "Yeni planlar ve heyecan verici haberler gündemde. Pozitif enerjin çevrene ilham veriyor." },
  { ad: "Oğlak", tarih: "22 Ara - 20 Oca", ikon: "♑", yorum: "Sorumluluklarının karşılığını almaya başlıyorsun. Verimli bir gün seni bekliyor." },
  { ad: "Kova", tarih: "21 Oca - 18 Şub", ikon: "♒", yorum: "Yaratıcı fikirlerinle fark yaratıyorsun. Beklenmedik bir teklif gününe renk katabilir." },
  { ad: "Balık", tarih: "19 Şub - 20 Mar", ikon: "♓", yorum: "Romantik ve hayal gücünün zirvede olduğu bir gün. Kalbinin sesini dinle." }
];
var zGrid = document.getElementById('zodiacGrid');
burclar.forEach(function(b) {
  var div = document.createElement('div');
  div.className = 'zodiac-card';
  div.innerHTML = '<div style="font-size:24px;">' + b.ikon + '</div><div style="font-weight:700; margin-top:4px;">' + b.ad + '</div><div style="font-size:11px; color:#94a3b8;">' + b.tarih + '</div>';
  div.onclick = function() {
    document.querySelectorAll('.zodiac-card').forEach(function(c){ c.classList.remove('selected'); });
    div.classList.add('selected');
    var r = document.getElementById('zodiacResult');
    r.innerHTML = '<strong>' + b.ikon + ' ' + b.ad + ' Burcu Günlük Yorumu:</strong><br><br>' + b.yorum;
    r.style.display = 'block';
  };
  zGrid.appendChild(div);
});
var fallar = [
  "Fincanında iki vakte kadar kapını çalacak çok temiz bir haber görünüyor. Beklediğin bir mesaj seni havalara uçuracak.",
  "Yolun açık görünüyor! Kısa bir ortam değişikliği sana büyük bir moral kazandıracak. Kalbindeki kişi de seni düşünüyor.",
  "Fincanın ortasında beliren anahtar sembolü, kilitli kalan bir dileğinin çok yakında açılacağını müjdeliyor."
];
function readFortune(n) {
  var r = document.getElementById('fortuneResult');
  r.innerHTML = '⏳ <em>Fincanın soğuyor, şekiller yorumlanıyor...</em>';
  r.style.display = 'block';
  setTimeout(function() {
    var secilen = fallar[(n + new Date().getMinutes()) % fallar.length];
    r.innerHTML = '<strong>☕ Fincan Yorumun:</strong><br><br>' + secilen;
  }, 900);
}
var mesajlar = {
  gunaydin: ["Güneşin doğuşu kadar aydınlık, gülüşün kadar güzel bir gün seninle olsun. Günaydın! ☀️", "Yeni bir gün, yeni umutlar ve güzel sürprizler getirsin. Günaydın! 🌸"],
  ask: ["Seninle geçen her saniye, hayatımın en güzel hikayesine dönüşüyor. İyi ki varsın sevgilim. ❤️", "Gözlerine baktığımda dünyadaki tüm telaş duruyor, geriye sadece huzur kalıyor. Seni çok seviyorum. 🌹"],
  cikma: ["Seninle konuşurken zamanın nasıl geçtiğini unutuyorum. Bu güzel hikayeyi birlikte yazmaya var mısın? Benimle çıkar mısın? 💍", "Hayatıma girdiğin günden beri her şey daha anlamlı. Benimle çıkar mısın? ❤️"],
  dogum: ["İyi ki doğdun, iyi ki hayatıma dokundun! Yeni yaşın sana sağlık, mutluluk ve tüm hayallerini getirsin. 🎂🎉", "Doğum günün kutlu olsun! Nice mutlu senelere! 🥳🎈"],
  iyigeceler: ["Günün tüm yorgunluğu geride kalsın, en güzel rüyalar seninle olsun. İyi geceler! 🌙✨", "Yıldızlar kadar parlak, huzur dolu bir uyku dilerim. İyi geceler. 💫"]
};
function renderMessages(cat, pill) {
  if (pill) {
    document.querySelectorAll('.pill').forEach(function(p){ p.classList.remove('active'); });
    pill.classList.add('active');
  }
  var list = document.getElementById('messagesList');
  list.innerHTML = '';
  mesajlar[cat].forEach(function(txt) {
    var card = document.createElement('div');
    card.className = 'msg-card';
    var divTxt = document.createElement('div');
    divTxt.className = 'msg-text';
    divTxt.textContent = txt;
    var actDiv = document.createElement('div');
    actDiv.className = 'msg-actions';
    var btnCopy = document.createElement('button');
    btnCopy.className = 'btn-copy';
    btnCopy.textContent = '📋 Kopyala';
    btnCopy.onclick = function() { navigator.clipboard.writeText(txt); btnCopy.textContent = '✅ Kopyalandı!'; setTimeout(function(){ btnCopy.textContent = '📋 Kopyala'; }, 1500); };
    var btnWa = document.createElement('a');
    btnWa.className = 'btn-wa';
    btnWa.target = '_blank';
    btnWa.href = 'https://wa.me' + encodeURIComponent(txt);
    btnWa.textContent = '📲 WhatsApp Gönder';
    actDiv.appendChild(btnCopy); actDiv.appendChild(btnWa);
    card.appendChild(divTxt); card.appendChild(actDiv);
    list.appendChild(card);
  });
}
renderMessages('gunaydin');
function calcLove() {
  var n1 = document.getElementById('name1').value.trim();
  var n2 = document.getElementById('name2').value.trim();
  if (!n1 || !n2) { alert('Lütfen iki ismi de girin.'); return; }
  var combined = (n1 + n2).toLowerCase();
  var sum = 0;
  for (var i = 0; i < combined.length; i++) sum += combined.charCodeAt(i);
  var score = 68 + (sum % 32);
  var r = document.getElementById('loveResult');
  r.innerHTML = '<strong>💘 ' + n1 + ' & ' + n2 + ' Aşk Uyumu: %' + score + '</strong><br><br>İkinizin enerjisi birbirini harika tamamlıyor!';
  r.style.display = 'block';
}
</script>

<script>
window.addEventListener("DOMContentLoaded", function(){
  const butonlar = Array.from(document.querySelectorAll("button, .tab, .nav-btn, [data-tab]"));
  const paneller = Array.from(document.querySelectorAll(".tab-content, .panel, .section, [id^='tab-'], [id^='sec-']"));
  if (butonlar.length && paneller.length) {
    butonlar.forEach((btn, idx) => {
      if (btn.textContent && (btn.textContent.includes("Rüya") || btn.textContent.includes("Burç") || btn.textContent.includes("Kahve") || btn.textContent.includes("Mesaj") || btn.textContent.includes("Aşk"))) {
        btn.style.cursor = "pointer";
        btn.addEventListener("click", function(e){
          e.preventDefault();
          const hedefId = btn.getAttribute("data-tab") || btn.getAttribute("data-target");
          paneller.forEach(p => p.style.display = "none");
          butonlar.forEach(b => b.classList.remove("active"));
          btn.classList.add("active");
          if (hedefId && document.getElementById(hedefId)) {
            document.getElementById(hedefId).style.display = "block";
          } else {
            const tabBtns = butonlar.filter(b => b.textContent && (b.textContent.includes("Rüya Tabiri") || b.textContent.includes("Günlük Burç") || b.textContent.includes("Kahve Falı") || b.textContent.includes("Hazır Mesajlar") || b.textContent.includes("Aşk Uyumu")));
            const sira = tabBtns.indexOf(btn);
            if (sira >= 0 && paneller[sira]) paneller[sira].style.display = "block";
          }
        });
      }
    });
  }
});
</script>
</body>
</html>'''
class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        yol = self.path.split('?')[0]
        if yol == '/ads.txt':
            icerik = b'google.com, pub-1891402470652561, DIRECT, f08c47fec0942fa0'
            self.send_response(200); self.send_header('Content-Type','text/plain; charset=utf-8'); self.send_header('Content-Length',str(len(icerik))); self.end_headers(); self.wfile.write(icerik); return
        elif yol == '/robots.txt':
            host = self.headers.get('Host', 'https://onrender.com')
            icerik = f'User-agent: *\nAllow: /\nSitemap: https://{host}/sitemap.xml\n'.encode('utf-8')
            self.send_response(200); self.send_header('Content-Type','text/plain; charset=utf-8'); self.send_header('Content-Length',str(len(icerik))); self.end_headers(); self.wfile.write(icerik); return
        elif yol == '/sitemap.xml':
            host = self.headers.get('Host', 'https://onrender.com')
            icerik = f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://sitemaps.org"><url><loc>https://{host}/</loc><changefreq>daily</changefreq><priority>1.0</priority></url></urlset>'.encode('utf-8')
            self.send_response(200); self.send_header('Content-Type','application/xml; charset=utf-8'); self.send_header('Content-Length',str(len(icerik))); self.end_headers(); self.wfile.write(icerik); return
        veri = HTML.encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type','text/html; charset=utf-8')
        self.send_header('Content-Length',str(len(veri)))
        self.end_headers()
        self.wfile.write(veri)

with socketserver.ThreadingTCPServer(('',PORT),Handler) as httpd:
    print('HAZIR 8090')
    httpd.serve_forever()

