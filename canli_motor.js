(function(){
  const inp = document.getElementById('ri');
  const rc = document.getElementById('rchips');
  if(!inp) return;

  if(rc && !document.getElementById('azBar')){
    const az = document.createElement('div');
    az.id = 'azBar';
    az.style.cssText = 'display:flex;flex-wrap:wrap;gap:4px;margin-bottom:10px';
    'ABCÇDEFGĞIİJKLMNOÖPRSŞTUÜVYZ'.split('').forEach(h => {
      const b = document.createElement('button');
      b.type = 'button';
      b.textContent = h;
      b.style.cssText = 'background:#1e1b4b;color:#38bdf8;border:1px solid #475569;border-radius:6px;padding:4px 8px;font-weight:800;font-size:12px;cursor:pointer';
      b.onclick = () => harfAra(h);
      az.appendChild(b);
    });
    rc.parentNode.insertBefore(az, rc);
  }

  async function harfAra(h){
    const o = document.getElementById('ro');
    o.style.display = 'block';
    o.innerHTML = '<div style="color:#38bdf8;font-weight:700">🔤 <b>'+h+'</b> harfi ile başlayan gerçek rüya tabirleri yükleniyor...</div>';
    try{
      const r = await fetch('/api/ruya?harf=' + encodeURIComponent(h));
      const d = await r.json();
      if(d && d.ok && d.liste && d.liste.length){
        let html = '<b style="color:#38bdf8;font-size:16px">🔤 "'+h+'" Harfi Rüya Tabirleri ('+d.liste.length+' Tabir):</b><div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:10px">';
        d.liste.forEach(item => {
          html += '<button type="button" onclick="document.getElementById(\'ri\').value=this.innerText;window.ry()" style="background:#0f172a;color:#e2e8f0;border:1px solid #475569;border-radius:8px;padding:6px 10px;font-size:12.5px;cursor:pointer">'+item+'</button>';
        });
        html += '</div>';
        o.innerHTML = html;
      } else {
        o.innerHTML = '<b style="color:#fbbf24">⚠️ Bu harf için liste şu an alınamadı.</b>';
      }
    }catch(e){
      o.innerHTML = '<b style="color:#ef4444">Bağlantı hatası.</b>';
    }
  }

  window.ry = async function(){
    const raw = (inp.value || '').trim();
    if(raw.length < 2) return alert('Lütfen aramak istediğiniz rüya sembolünü yazın!');
    const o = document.getElementById('ro');
    o.style.display = 'block';
    o.innerHTML = '<div style="color:#38bdf8;font-weight:700">🔄 Canlı rüya sözlüğünde aranıyor: <i>"'+raw+'"</i>...</div>';
    try{
      const r = await fetch('/api/ruya?q=' + encodeURIComponent(raw));
      const d = await r.json();
      if(d && d.ok && d.ana){
        let html = '<div style="border-bottom:1px solid #334155;padding-bottom:10px;margin-bottom:10px"><b style="color:#38bdf8;font-size:18px">🌙 '+d.baslik+'</b><p style="margin:8px 0 0 0;color:#f1f5f9">'+d.ana+'</p></div>';
        if(d.alt && d.alt.length){
          html += '<b style="color:#f59e0b;font-size:14px">📌 Bu Rüyayla İlgili Diğer Detaylı Tabirler:</b>';
          d.alt.forEach(([hb, pb]) => {
            html += '<div style="margin-top:8px;padding:10px;border-radius:10px;border:1px solid #1e293b;background:#0f172a"><b style="color:#e879f9">| '+hb+'</b><div style="margin-top:4px;font-size:13.5px;color:#cbd5e1">'+pb+'</div></div>';
          });
        }
        if(d.benzer && d.benzer.length){
          html += '<div style="margin-top:12px"><b style="color:#94a3b8;font-size:13px">🔗 İlgili Diğer Tabirler (Tıklayıp Oku):</b><div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:6px">';
          d.benzer.forEach(b => {
            html += '<button type="button" onclick="document.getElementById(\'ri\').value=this.innerText;window.ry()" style="background:#1e1b4b;color:#38bdf8;border:1px solid #475569;border-radius:8px;padding:5px 9px;font-size:12px;cursor:pointer">'+b+'</button>';
          });
          html += '</div></div>';
        }
        o.innerHTML = html;
        if(typeof addTools === 'function') addTools('ro');
      } else {
        o.innerHTML = '<div style="padding:8px"><strong style="color:#f43f5e;font-size:16px">“'+raw+'” — 0 tabir bulundu</strong><p style="margin:6px 0 0 0;color:#cbd5e1;font-size:13.5px">Bu ifadeyle eşleşen bir tabir bulamadık. Daha belirgin bir kelime veya rüyanızdaki ana sembolü (örneğin: <i>eşek tepmesi, uğur böceği, deve kuşu, beyaz at</i>) deneyin ya da yukarıdaki <b>A–Z harflerinden</b> keşfedin.</p></div>';
      }
    }catch(e){
      o.innerHTML = '<b style="color:#ef4444">Sunucu bağlantısı kurulamadı.</b>';
    }
  };
})();
(function(){
  const SLUGLAR = ['koc','boga','ikizler','yengec','aslan','basak','terazi','akrep','yay','oglak','kova','balik'];
  const ayFazi = () => {
    const lp = 2551443, now = new Date(), newMoon = new Date(1970,0,7,20,35,0);
    const res = Math.floor((((now.getTime()-newMoon.getTime())/1000)%lp)/lp*8);
    return ['🌑 Yeniay (Yeni Başlangıçlar)','🌒 Hilal (Büyüme Enerjisi)','🌓 İlkdördün (Karar Zamanı)','🌔 Şişkin Ay (Hazırlık)','🌕 Dolunay (Zirve & Netleşme)','🌖 Küçülen Ay (Arınma)','🌗 Sondördün (Değerlendirme)','🌘 Kapanan Hilal (Dinlenme)'][res];
  };

  window.burcGoster = async function(i, tarih){
    const b = BURC[i];
    const o = document.getElementById('bo');
    o.style.display = 'block';
    o.innerHTML = '<div style="color:#38bdf8;font-weight:700">🔭 '+b.ad+' için bugünün canlı astroloji verileri çekiliyor...</div>';
    let canliMetin = '';
    try{
      const r = await fetch('/api/burc?b=' + SLUGLAR[i]);
      const d = await r.json();
      if(d && d.ok && d.yorum) canliMetin = d.yorum;
    }catch(e){}
    const now = new Date(), d = tarih ? new Date(tarih) : now;
    const seed = now.getDate()*7 + (now.getMonth()+1)*13 + d.getDate()*3 + d.getMonth()*5 + i*11;
    const ap = 62 + (seed % 37), pp = 60 + ((seed * 3) % 39);
    const ek = tarih ? '<br>🔢 <b>Doğum Tarihi ('+tarih+'):</b> Yaşam yolu titreşimin <b>'+(1+(d.getFullYear()+d.getDate()+d.getMonth())%9)+'</b> numara.' : '';
    const anaYorum = canliMetin ? '<div style="margin:10px 0;padding:10px;border-radius:10px;background:#0f172a;border:1px solid #1e293b;color:#f1f5f9"><b>🌌 Günün Canlı Gökyüzü Yorumu:</b><br>'+canliMetin+'</div>' : '';
    o.innerHTML = '<b style="color:#38bdf8;font-size:18px">'+b.ad+'</b> ('+b.el+' | Yönetici: '+b.gez+')'+ek+anaYorum+'❤️ <b>Aşk Enerjisi (%'+ap+'):</b> '+b.ask+'<br>💰 <b>Kariyer & Para (%'+pp+'):</b> '+b.para+'<br>🌙 <b>Ay Evresi:</b> '+ayFazi()+'<div style="margin-top:8px;padding-top:8px;border-top:1px dashed #475569;color:#fbbf24"><b>🤣 Günün Esprili Notu:</b> '+b.komik+'</div>';
    if(typeof addTools === 'function') addTools('bo');
  };

  Object.assign(MS, {
    "🕌 Hayırlı Cumalar": [
      "Rabbim bu mübarek Cuma günü hürmetine hayırlı dualarımızı kabul eylesin. Cumanız mübarek olsun 🕌🤲",
      "Gönüller duada birleşince Cumalar güzelleşir. Evinize bereket, kalbinize huzur dolsun. Hayırlı Cumalar 🌹",
      "Allah'ım gönlümüzden geçen her hayırlı duayı kaderimize nasip eyle. Hayırlı, nurlu Cumalar 🕌✨",
      "Cuma'nın bereketi ve rahmeti üzerinize olsun. Sevdiklerinizle huzurlu bir gün dilerim 🤲🌸",
      "Bugün edilen her dua semaya yükselsin, gönüllere şifa olsun. Cumanız mübarek olsun 🌹✨",
      "Kalbiniz imanla, eviniz huzurla, sofranız bereketle dolsun. Hayırlı Cumalar dilerim 🤲🌿",
      "Rabbim sıkıntıda olanlara ferahlık, hastalara şifa, dertlilere deva nasip etsin. Hayırlı Cumalar 🌹",
      "Güneşin doğduğu en hayırlı gün Cumadır. Bu güzel gün hepimize sağlık ve mutluluk getirsin 🕌☀️",
      "Dualarımızın kabul, kalplerimizin huzurla dolduğu mübarek bir Cuma dilerim 🤲✨",
      "Ey Rabbim! Bize dünya ve ahirette iyilik ve güzellik ver. Hayırlı Cumalar 🕌🌸"
    ],
    "☀️ Günaydın": [
      "Günaydın! Yeni gün sana sağlık, huzur, bereket ve mutluluk getirsin ☀️",
      "Sabahın ışığı gönlüne doğsun, bugün tuttuğun her iş rast gitsin. Günaydın! 🌼",
      "Yeni bir güne Bismillah! Yüzünden gülücük, kalbinden sevgi eksik olmasın. Günaydın 🌞✨",
      "Çayın sıcak, neşen bol, günün bereketli olsun. Hayırlı sabahlar, günaydın ☕☀️",
      "Dünün yorgunluğunu geride bırak, bugünün güzelliklerine kucak aç. Günaydın! 🌈",
      "Güne gülümseyerek başla ki bütün günün güzel geçsin. Harika bir gün dilerim, günaydın 🌻",
      "Sevdiklerinle birlikte sağlıklı, huzurlu ve kazançlı bir gün geçirmen dileğiyle. Günaydın! 🌹",
      "Her yeni sabah yeni bir umuttur. Umutlarının yeşerdiği güzel bir gün olsun, günaydın ✨🌿",
      "Gözlerini açtığın bu yeni günde tüm güzellikler seni bulsun. Mutlu sabahlar, günaydın ☀️💛",
      "Bereketi bol, enerjisi yüksek, yüzünü güldüren haberlerle dolu bir gün dilerim. Günaydın! 🌸"
    ],
    "❤️ Sevgili & Aşk": [
      "Sen benim her sabah uyandığımda şükrettiğim en güzel sebebimsin. Seni çok seviyorum ❤️",
      "Gözlerine baktığımda dünyadaki tüm yorgunluğum bitiyor. İyi ki varsın ❤️✨",
      "Kalbim senin adını her andığında yeniden atmaya başlıyor. Ömrümün en güzel yanı sensin 🌹❤️",
      "Sesini duyduğum an bütün dünyam güzelleşiyor. İyi ki hayatımdasın sevgilim ❤️",
      "Seninle geçen bir dakika, sensiz geçen bir ömre bedel. Seni çok seviyorum 💞",
      "Gülüşün güneş gibi içimi ısıtıyor. Kalbimin tek sahibi, iyi ki benimsin ❤️☀️",
      "Dünyaya bir daha gelsem yine seni sever, yine seni seçerdim. Canım sevgilim ❤️",
      "Yanımda olduğun her an dünyanın en şanslı insanı gibi hissediyorum. Seni seviyorum 🌹✨",
      "Aklımdan bir an bile çıkmayan en güzel düşüncemsin. İyi ki benimlesin ❤️💫",
      "Ellerini tuttuğumda bütün dünya dursa bile bana yeter. Seni her şeyden çok seviyorum ❤️"
    ],
    "🌙 İyi Geceler": [
      "Günün yorgunluğu geride kalsın, yıldızlar uykuna eşlik etsin. İyi geceler 🌙✨",
      "Huzur dolu bir uyku ve tatlı rüyalar seninle olsun. Allah rahatlık versin, iyi geceler 🌌💫",
      "Ay ışığı odana, huzur yüreğine dolsun. Tatlı rüyalar, iyi geceler 🌕💫",
      "Gözlerini kapattığında tüm dertlerin uzaklaşsın, kalbin huzurla dolsun. İyi geceler ✨💤",
      "Yıldızlar kadar parlak ve huzurlu bir gece dilerim. İyi geceler, tatlı rüyalar 🌙❤️",
      "Yarın sabah en güzel haberlere uyanman dileğiyle, Allah rahatlık versin 🌙🤲",
      "Gecenin sessizliği ruhuna dinlendirici bir huzur getirsin. İyi geceler ✨🌟"
    ],
    "✨ Kandil & Bayram": [
      "Bu mübarek gecenin feyzi üzerinize olsun, dualarınız kabul olsun. Hayırlı Kandiller 🕌✨",
      "Sevdiklerinizle sağlık ve huzur dolu nice bayramlara. İyi Bayramlar 🍬🌸",
      "Ellerin semaya, dillerin duaya açıldığı bu gecede Rabbim tüm dualarınızı kabul etsin 🤲✨",
      "Kardeşliğin ve sevginin daim olduğu, şeker tadında mutlu bir bayram dilerim 🍬🌹",
      "Gönüller bir olsun, sofralar bereketle dolsun. İyi Bayramlar dilerim 🌸✨"
    ],
    "🎂 Doğum Günü": [
      "Yeni yaşın sana sağlık, mutluluk, başarı ve hayal ettiğin tüm güzellikleri getirsin. İyi ki doğdun! 🎂🎉",
      "Doğum günün kutlu olsun! Yüzündeki gülümseme hiç solmasın, sevdiklerinle nice mutlu yıllara 🥳🎈",
      "İyi ki doğdun, iyi ki varsın! Hayatının her yılı bir öncekinden daha güzel geçsin 🎂✨",
      "Sağlık, huzur ve bol kahkahalı nice güzel yaşların olsun. Doğum günün kutlu olsun! 🎉🌹"
    ]
  });
  const mk = document.getElementById('mk');
  if(mk){
    mk.innerHTML = '';
    Object.keys(MS).forEach(k => {
      const b = document.createElement('button');
      b.type = 'button'; b.className = 'ch'; b.textContent = k;
      b.onclick = () => mAc(k);
      mk.appendChild(b);
    });
    mAc("🕌 Hayırlı Cumalar");
  }
})();
