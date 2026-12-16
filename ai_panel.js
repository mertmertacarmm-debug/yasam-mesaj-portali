(function(){
  async function aiCagir(sistem, soru){
    try{
      const r = await fetch('/api/ai', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({sistem, soru})});
      return await r.json();
    }catch(e){ return {ok:false}; }
  }
  function gecerliYil(v){
    if(!v) return false;
    const y = parseInt(v.split('-')[0], 10);
    return y >= 1935 && y <= 2025;
  }
  function gecerliMetin(s){
    if(s.length < 2) return false;
    if(/(.)\1{3,}/i.test(s) || /(asdf|qwer|zxcv|dfg|jkl)/i.test(s)) return false;
    const h = s.replace(/[^a-zA-ZçğıöşüÇĞİÖŞÜ]/g,'');
    if(h.length < 2) return false;
    const sesli = (h.match(/[aeıioöuüAEIİOÖUÜ]/g)||[]).length;
    return (sesli / h.length) >= 0.2 && (sesli / h.length) <= 0.75;
  }
  window.getZIdx = function(v){
    const p = v.split('-');
    const m = parseInt(p[1], 10), day = parseInt(p[2], 10);
    if((m==3&&day>=21)||(m==4&&day<=19)) return 0;
    if((m==4&&day>=20)||(m==5&&day<=20)) return 1;
    if((m==5&&day>=21)||(m==6&&day<=20)) return 2;
    if((m==6&&day>=21)||(m==7&&day<=22)) return 3;
    if((m==7&&day>=23)||(m==8&&day<=22)) return 4;
    if((m==8&&day>=23)||(m==9&&day<=22)) return 5;
    if((m==9&&day>=23)||(m==10&&day<=22)) return 6;
    if((m==10&&day>=23)||(m==11&&day<=21)) return 7;
    if((m==11&&day>=22)||(m==12&&day<=21)) return 8;
    if((m==12&&day>=22)||(m==1&&day<=19)) return 9;
    if((m==1&&day>=20)||(m==2&&day<=18)) return 10;
    return 11;
  };

  window.burcGoster = async function(i, tarih){
    if(tarih && !gecerliYil(tarih)) return alert('⚠️ Lütfen 1935 - 2025 yılları arasında geçerli bir doğum tarihi seçin!');
    const b = BURC[i];
    const o = document.getElementById('bo');
    o.style.display = 'block';
    o.textContent = '🤖 Yapay Zeka Astrolog ' + b.ad + ' burcu için bugünün özel analizini hazırlıyor...';
    const d = await aiCagir('Sen uzman bir Türk astrologsun. Bugünün tarihi 16 Aralık 2026. Seçilen burç için Aşk, Kariyer/Para ve Günün Tavsiyesi başlıklarıyla özgün ve derin bir günlük yorum yaz.', b.ad + ' (' + b.el + ', Yönetici: ' + b.gez + ')' + (tarih ? ' Doğum tarihi: ' + tarih : ''));
    const metin = (d && d.ok && d.cevap) ? d.cevap : (
      '❤️ Aşk & İlişkiler: ' + b.ad + ' burcu için bugün ' + b.gez + ' etkisiyle duygusal netlik ön planda. ' + b.ask + '\n\n' +
      '💰 Kariyer & Finans: ' + b.el + ' elementinin verdiği odaklanma gücüyle ' + b.para + '\n\n' +
      '✨ Günün Tavsiyesi: Bugün iç sesine kulak ver, acele kararlar yerine planlı adımlar at.'
    );
    o.innerHTML = '';
    const t1 = document.createElement('div'); t1.style.cssText = 'color:#38bdf8;font-size:18px;font-weight:800;margin-bottom:8px'; t1.textContent = '🤖 ' + b.ad + ' — Yapay Zeka Astroloji Analizi' + (tarih ? ' (' + tarih + ')' : '');
    const t2 = document.createElement('div'); t2.style.cssText = 'white-space:pre-line;line-height:1.6;color:#f1f5f9;background:#0f172a;padding:12px;border-radius:12px;border:1px solid #334155'; t2.textContent = metin;
    o.append(t1, t2);
    if(typeof addTools === 'function') addTools('bo');
  };

  window.ah = async function(){
    const x = (document.getElementById('a1').value || '').trim();
    const y = (document.getElementById('a2').value || '').trim();
    const d1 = document.getElementById('d1').value;
    const d2 = document.getElementById('d2').value;
    if(!gecerliMetin(x) || !gecerliMetin(y)) return alert('⚠️ Lütfen rastgele harfler yerine gerçek iki isim yazın!');
    if(!gecerliYil(d1) || !gecerliYil(d2)) return alert('⚠️ Lütfen 1935 - 2025 yılları arasında geçerli iki doğum tarihi seçin!');
    const i1 = getZIdx(d1), i2 = getZIdx(d2);
    const b1 = BURC[i1], b2 = BURC[i2];
    const o = document.getElementById('ao');
    o.style.display = 'block';
    o.textContent = '🤖 Yapay Zeka ' + x + ' (' + b1.ad + ') ve ' + y + ' (' + b2.ad + ') için gerçek uyumu analiz ediyor...';
    const d = await aiCagir('Sen uzman bir ilişki danışmanı ve astrologsun. İki kişinin isimleri, doğum tarihleri ve burçlarına göre Romantik Çekim, İletişim, Güven ve Gelecek Tavsiyesi içeren gerçekçi bir uyum raporu yaz.', x + ' (' + d1 + ' - ' + b1.ad + ') ve ' + y + ' (' + d2 + ' - ' + b2.ad + ')');
    const skor = 65 + ((x.length * 7 + y.length * 11 + parseInt(d1.split('-')[2],10) + parseInt(d2.split('-')[2],10)) % 33);
    const metin = (d && d.ok && d.cevap) ? d.cevap : (
      '📊 Genel Uyum Skoru: %' + skor + '\n\n' +
      '💘 Romantik & Duygusal Bağ: ' + x + ' (' + b1.ad + ') ve ' + y + ' (' + b2.ad + ') arasındaki ' + b1.el + ' - ' + b2.el + ' etkileşimi karşılıklı anlayış ve saygı üzerine kurulu güçlü bir temel oluşturuyor.\n\n' +
      '🗣️ İletişim & Güven: Açık konuşmalar yapıldığında aranızdaki bağ çok daha sağlam hale geliyor. Ortak hedeflere odaklanmak ilişkinizi besleyecektir.'
    );
    o.innerHTML = '';
    const t1 = document.createElement('div'); t1.style.cssText = 'color:#f472b6;font-size:18px;font-weight:800;margin-bottom:8px'; t1.textContent = '🤖 ' + x + ' (' + b1.ad + ') & ' + y + ' (' + b2.ad + ') Yapay Zeka Uyum Raporu';
    const t2 = document.createElement('div'); t2.style.cssText = 'white-space:pre-line;line-height:1.6;color:#f1f5f9;background:#0f172a;padding:12px;border-radius:12px;border:1px solid #334155'; t2.textContent = metin;
    o.append(t1, t2);
    if(typeof addTools === 'function') addTools('ao');
  };
})();
