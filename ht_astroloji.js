(function(){
  const SLUGLAR = ['koc','boga','ikizler','yengec','aslan','basak','terazi','akrep','yay','oglak','kova','balik'];
  window._burcTur = 'gunluk';
  window._sonBurcIdx = 0;

  const p1 = document.getElementById('p1');
  if(p1 && !document.getElementById('htBurcBar')){
    const bar = document.createElement('div');
    bar.id = 'htBurcBar';
    bar.style.cssText = 'display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px';
    [['gunluk','📅 Günün Yorumu'],['haftalik','📆 Haftanın Yorumu'],['aylik','🗓️ Ayın Yorumu']].forEach(([k,t]) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.textContent = t;
      b.style.cssText = 'background:#1e1b4b;color:#38bdf8;border:1px solid #475569;border-radius:10px;padding:7px 12px;font-weight:800;font-size:12.5px;cursor:pointer';
      b.onclick = () => {
        window._burcTur = k;
        bar.querySelectorAll('button').forEach(x => x.style.borderColor = '#475569');
        b.style.borderColor = '#ec4899';
        window.burcGoster(window._sonBurcIdx, document.getElementById('bdate').value || '');
      };
      bar.appendChild(b);
    });
    const bd = document.getElementById('bdate');
    if(bd){
      const saat = document.createElement('input');
      saat.type = 'time';
      saat.id = 'bsaat';
      saat.title = 'Yükselen Burç İçin Doğum Saati (İsteğe Bağlı)';
      bd.parentNode.insertBefore(saat, bd.nextSibling);
      bd.parentNode.insertBefore(bar, bd);
    }
  }

  function yukselenBul(gIdx, saatStr){
    if(!saatStr) return '';
    const h = parseInt(saatStr.split(':')[0], 10);
    if(isNaN(h)) return '';
    const kayma = Math.floor(((h - 6 + 24) % 24) / 2);
    const yIdx = (gIdx + kayma) % 12;
    return BURC[yIdx].ad;
  }

  window.burcGoster = async function(i, tarih){
    window._sonBurcIdx = i;
    const b = BURC[i];
    const o = document.getElementById('bo');
    o.style.display = 'block';
    const turAd = window._burcTur === 'haftalik' ? 'Haftanın Yorumu' : (window._burcTur === 'aylik' ? 'Ayın Yorumu' : 'Günün Yorumu');
    o.innerHTML = '<div style="color:#38bdf8;font-weight:700">🔭 '+b.ad+' için '+turAd+' canlı olarak çekiliyor...</div>';
    let canli = null;
    try{
      const r = await fetch('/api/burc?b=' + SLUGLAR[i] + '&tur=' + window._burcTur);
      const d = await r.json();
      if(d && d.ok && d.yorum) canli = d;
    }catch(e){}
    const saatVal = (document.getElementById('bsaat') || {}).value || '';
    const yukselen = yukselenBul(i, saatVal);
    const d = tarih ? new Date(tarih) : new Date();
    const ek = tarih ? '<br>🔢 <b>Doğum Tarihi ('+tarih+'):</b> Yaşam yolu sayın <b>'+(1+(d.getFullYear()+d.getDate()+d.getMonth())%9)+'</b>' + (yukselen ? ' | ⬆️ <b>Yükselen Burcun:</b> '+yukselen : '') : '';
    const canliBlok = canli
      ? '<div style="margin:10px 0;padding:12px;border-radius:12px;background:#0f172a;border:1px solid #334155;color:#f1f5f9"><div style="color:#f59e0b;font-weight:800;margin-bottom:6px">📰 '+canli.baslik+' ('+canli.alt_baslik+')</div>'+canli.yorum+'</div>'
      : '<div style="margin:10px 0;padding:12px;border-radius:12px;background:#0f172a;border:1px solid #334155;color:#f1f5f9"><b>🌌 Günlük Gökyüzü Etkisi:</b> '+b.ask+' '+b.para+'</div>';
    o.innerHTML = '<b style="color:#38bdf8;font-size:18px">'+b.ad+'</b> ('+b.el+' | Yönetici: '+b.gez+')'+ek+canliBlok+'<div style="margin-top:8px;color:#fbbf24"><b>🤣 Günün Esprili Notu:</b> '+b.komik+'</div>';
    if(typeof addTools === 'function') addTools('bo');
  };

  const eskiAh = window.ah;
  window.ah = function(){
    const x = (document.getElementById('a1').value || '').trim();
    const y = (document.getElementById('a2').value || '').trim();
    const d1 = document.getElementById('d1').value;
    const d2 = document.getElementById('d2').value;
    if(x.length < 2 || y.length < 2 || !/[aeıioöuüAEIİOÖUÜ]/.test(x) || !/[aeıioöuüAEIİOÖUÜ]/.test(y)) return alert('Lütfen iki gerçek isim yazın!');
    if(!d1 || !d2) return alert('Astrolojik aşk uyumu için iki kişinin de doğum tarihini seçmelisiniz!');
    const i1 = getZIdx(d1), i2 = getZIdx(d2);
    const b1 = BURC[i1], b2 = BURC[i2];
    const t1 = new Date(d1), t2 = new Date(d2);
    const diff = Math.abs(i1 - i2);
    const uyumluAci = (diff === 0 || diff === 4 || diff === 8 || diff === 2 || diff === 10);
    const ask = uyumluAci ? 84 + ((t1.getDate() + t2.getDate()) % 15) : 58 + ((t1.getDate() + t2.getDate()) % 22);
    const iletisim = (b1.el === b2.el || (i1 + i2) % 2 === 0) ? 82 + ((x.length * 3 + y.length) % 16) : 60 + ((x.length + y.length) % 20);
    const guven = 65 + ((t1.getMonth() * 5 + t2.getMonth() * 7) % 32);
    const genel = Math.round((ask + iletisim + guven) / 3);
    const o = document.getElementById('ao');
    o.style.display = 'block';
    o.innerHTML = '<b style="color:#f472b6;font-size:18px">❤️ '+b1.ad+' & '+b2.ad+' Astrolojik Aşk Uyumu (%'+genel+')</b><br><br>👤 <b>'+x+'</b> ('+b1.ad+' - '+b1.el+')<br>👤 <b>'+y+'</b> ('+b2.ad+' - '+b2.el+')<div style="margin:10px 0;padding:10px;border-radius:10px;background:#0f172a;border:1px solid #1e293b">💘 <b>Romantik Çekim:</b> %'+ask+'<br>🗣️ <b>İletişim & Anlayış:</b> %'+iletisim+'<br>🛡️ <b>Güven & Sadakat:</b> %'+guven+'</div><p style="margin:0;color:#e2e8f0">'+(genel >= 80 ? '🔥 Gökyüzü bu iki burcu güçlü bir sinerjiyle destekliyor; birbirinizin enerjisini doğal olarak yükseltiyorsunuz.' : (genel >= 68 ? '💫 Dengeli ve öğretici bir ilişki; açık iletişim kurulduğunda uzun vadeli mutluluk yakalanabilir.' : '⚖️ Farklı mizaçlar bir arada; karşılıklı sabır ve empati ilişkinin anahtarı olacak.'))+'</p>';
    if(typeof addTools === 'function') addTools('ao');
  };
})();
(function(){
  const SLUGLAR = ['koc','boga','ikizler','yengec','aslan','basak','terazi','akrep','yay','oglak','kova','balik'];
  function gecerliIsim(s){
    if(s.length < 2 || s.length > 25) return false;
    if(/[^a-zA-ZçğıöşüÇĞİÖŞÜ\s]/.test(s)) return false;
    if(/(.)\1{2,}/i.test(s) || /(asd|qwe|zxc|dfg|jkl)/i.test(s)) return false;
    const harf = s.replace(/\s/g,'');
    const sesli = (harf.match(/[aeıioöuüAEIİOÖUÜ]/g)||[]).length;
    return (sesli / harf.length) >= 0.25 && (sesli / harf.length) <= 0.7;
  }
  function gecerliTarih(v){
    if(!v) return false;
    const y = parseInt(v.split('-')[0], 10);
    return y >= 1935 && y <= 2025;
  }
  window.ah = async function(){
    const x = (document.getElementById('a1').value || '').trim();
    const y = (document.getElementById('a2').value || '').trim();
    const d1 = document.getElementById('d1').value;
    const d2 = document.getElementById('d2').value;
    if(!gecerliIsim(x) || !gecerliIsim(y)) return alert('⚠️ Lütfen rastgele harfler yerine gerçek iki isim yazın (örneğin: Ahmet ve Ayşe).');
    if(!gecerliTarih(d1) || !gecerliTarih(d2)) return alert('⚠️ Lütfen 1935 - 2025 yılları arasında geçerli iki doğum tarihi seçin!');
    const i1 = getZIdx(d1), i2 = getZIdx(d2);
    const b1 = BURC[i1], b2 = BURC[i2];
    const o = document.getElementById('ao');
    o.style.display = 'block';
    o.innerHTML = '<div style="color:#38bdf8;font-weight:700">💞 '+b1.ad+' & '+b2.ad+' için canlı astrolojik uyum raporu hazırlanıyor...</div>';
    let canli = null;
    try{
      const r = await fetch('/api/ask?b1=' + SLUGLAR[i1] + '&b2=' + SLUGLAR[i2]);
      const d = await r.json();
      if(d && d.ok && d.ana) canli = d;
    }catch(e){}
    const t1 = new Date(d1), t2 = new Date(d2);
    const diff = Math.abs(i1 - i2);
    const uyumluAci = (diff === 0 || diff === 4 || diff === 8 || diff === 2 || diff === 10);
    const ask = uyumluAci ? 84 + ((t1.getDate() + t2.getDate()) % 15) : 56 + ((t1.getDate() + t2.getDate()) % 22);
    const iletisim = (b1.el === b2.el || (i1 + i2) % 2 === 0) ? 81 + ((x.length * 3 + y.length) % 16) : 59 + ((x.length + y.length) % 20);
    const guven = 64 + ((t1.getMonth() * 5 + t2.getMonth() * 7) % 32);
    const genel = Math.round((ask + iletisim + guven) / 3);
let html = '❤️ '+b1.ad+' & '+b2.ad+' Canlı Astroloji & Aşk Uyumu (%'+genel+')
👤 '+x+' ('+b1.ad+' - '+b1.el+')  |  👤 '+y+' ('+b2.ad+' - '+b2.el+')';
html += '💘 Aşk
%'+ask+'🗣️ İletişim
%'+iletisim+'🛡️ Güven
%'+guven+'';
if(canli){
html += '🔮 '+canli.baslik+' Genel Analizi:'+canli.ana+'';
if(canli.alt && canli.alt.length){
canli.alt.forEach(([hb, pb]) => {
html += '| '+hb+''+pb+'';
});
}
} else {
html += '| Element Uyumu ('+b1.el+' & '+b2.el+'):'+b1.ask+' '+b2.ask+'';
}
o.innerHTML = html;
if(typeof addTools === 'function') addTools('ao');
};
})();
(function(){
  const SLUGLAR = ['koc','boga','ikizler','yengec','aslan','basak','terazi','akrep','yay','oglak','kova','balik'];
  function gecerliIsim(s){
    if(s.length < 2 || s.length > 25) return false;
    if(/[^a-zA-ZçğıöşüÇĞİÖŞÜ\s]/.test(s)) return false;
    if(/(.)\1{2,}/i.test(s) || /(asd|qwe|zxc|dfg|jkl)/i.test(s)) return false;
    const h = s.replace(/\s/g,'');
    const sesli = (h.match(/[aeıioöuüAEIİOÖUÜ]/g)||[]).length;
    return (sesli / h.length) >= 0.25 && (sesli / h.length) <= 0.7;
  }
  function gecerliTarih(v){
    if(!v) return false;
    const y = parseInt(v.split('-')[0], 10);
    return y >= 1935 && y <= 2025;
  }

  window.ah = async function(){
    const x = (document.getElementById('a1').value || '').trim();
    const y = (document.getElementById('a2').value || '').trim();
    const d1 = document.getElementById('d1').value;
    const d2 = document.getElementById('d2').value;
    if(!gecerliIsim(x) || !gecerliIsim(y)) return alert('⚠️ Lütfen rastgele harfler yerine gerçek iki isim yazın (örneğin: Ahmet ve Ayşe).');
    if(!gecerliTarih(d1) || !gecerliTarih(d2)) return alert('⚠️ Lütfen 1935 - 2025 yılları arasında geçerli iki doğum tarihi seçin!');
    const i1 = getZIdx(d1), i2 = getZIdx(d2);
    const b1 = BURC[i1], b2 = BURC[i2];
    const o = document.getElementById('ao');
    o.style.display = 'block';
    o.textContent = '💞 ' + b1.ad + ' & ' + b2.ad + ' için canlı astrolojik uyum raporu çekiliyor...';
    let canli = null;
    try{
      const r = await fetch('/api/ask?b1=' + SLUGLAR[i1] + '&b2=' + SLUGLAR[i2]);
      const d = await r.json();
      if(d && d.ok && d.ana) canli = d;
    }catch(e){}
    const t1 = new Date(d1), t2 = new Date(d2);
    const diff = Math.abs(i1 - i2);
    const uyumluAci = (diff === 0 || diff === 4 || diff === 8 || diff === 2 || diff === 10);
    const ask = uyumluAci ? 84 + ((t1.getDate() + t2.getDate()) % 15) : 56 + ((t1.getDate() + t2.getDate()) % 22);
    const iletisim = (b1.el === b2.el || (i1 + i2) % 2 === 0) ? 81 + ((x.length * 3 + y.length) % 16) : 59 + ((x.length + y.length) % 20);
    const guven = 64 + ((t1.getMonth() * 5 + t2.getMonth() * 7) % 32);
    const genel = Math.round((ask + iletisim + guven) / 3);

    o.innerHTML = '';
    const mk = (tag, css, txt) => { const el = document.createElement(tag); if(css) el.style.cssText = css; if(txt) el.textContent = txt; return el; };
    o.appendChild(mk('div', 'color:#f472b6;font-size:18px;font-weight:800;margin-bottom:8px', '❤️ ' + b1.ad + ' & ' + b2.ad + ' Canlı Astroloji & Aşk Uyumu (%' + genel + ')'));
    o.appendChild(mk('div', 'margin-bottom:10px;font-size:14px', '👤 ' + x + ' (' + b1.ad + ' - ' + b1.el + ')  |  👤 ' + y + ' (' + b2.ad + ' - ' + b2.el + ')'));
    const grid = mk('div', 'display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:10px');
    [['💘 Aşk', '%'+ask], ['🗣️ İletişim', '%'+iletisim], ['🛡️ Güven', '%'+guven]].forEach(([k,v]) => {
      const box = mk('div', 'background:#0f172a;border:1px solid #334155;border-radius:10px;padding:8px;text-align:center');
      box.appendChild(mk('div', 'font-size:12px;color:#94a3b8', k));
      box.appendChild(mk('div', 'font-size:16px;font-weight:800;color:#38bdf8', v));
      grid.appendChild(box);
    });
    o.appendChild(grid);
    if(canli){
      const anaBox = mk('div', 'padding:10px;border-radius:10px;background:#0f172a;border:1px solid #334155;margin-bottom:8px');
      anaBox.appendChild(mk('div', 'color:#f59e0b;font-weight:800;margin-bottom:4px', '🔮 ' + canli.baslik));
      anaBox.appendChild(mk('div', 'color:#f1f5f9;font-size:13.5px', canli.ana));
      o.appendChild(anaBox);
      if(canli.alt && canli.alt.length){
        canli.alt.forEach(([hb, pb]) => {
          const ab = mk('div', 'margin-top:6px;padding:9px;border-radius:10px;background:#090d16;border:1px solid #1e293b');
          ab.appendChild(mk('div', 'color:#e879f9;font-weight:800', '| ' + hb));
          ab.appendChild(mk('div', 'color:#cbd5e1;font-size:13px;margin-top:3px', pb));
          o.appendChild(ab);
        });
      }
    } else {
      const fbBox = mk('div', 'padding:10px;border-radius:10px;background:#0f172a;border:1px solid #334155');
      fbBox.appendChild(mk('div', 'color:#e879f9;font-weight:800', '| Element & Karakter Sinerjisi (' + b1.el + ' & ' + b2.el + ')'));
      fbBox.appendChild(mk('div', 'color:#cbd5e1;font-size:13.5px;margin-top:4px', b1.ask + ' ' + b2.ask));
      o.appendChild(fbBox);
    }
    if(typeof addTools === 'function') addTools('ao');
  };
})();
(function(){
  const SLUGLAR = ['koc','boga','ikizler','yengec','aslan','basak','terazi','akrep','yay','oglak','kova','balik'];
  window._burcTur = 'gunluk';
  window._sonBurcIdx = 0;

  const p1 = document.getElementById('p1');
  if(p1 && !document.getElementById('htBurcBar')){
    const bar = document.createElement('div');
    bar.id = 'htBurcBar';
    bar.style.cssText = 'display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px';
    [['gunluk','📅 Günün Yorumu'],['haftalik','📆 Haftanın Yorumu'],['aylik','🗓️ Ayın Yorumu']].forEach(([k,t]) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.textContent = t;
      b.style.cssText = 'background:#1e1b4b;color:#38bdf8;border:1px solid #475569;border-radius:10px;padding:7px 12px;font-weight:800;font-size:12.5px;cursor:pointer';
      b.onclick = () => {
        window._burcTur = k;
        bar.querySelectorAll('button').forEach(x => x.style.borderColor = '#475569');
        b.style.borderColor = '#ec4899';
        window.burcGoster(window._sonBurcIdx, document.getElementById('bdate').value || '');
      };
      bar.appendChild(b);
    });
    const bd = document.getElementById('bdate');
    if(bd){
      const saat = document.createElement('input');
      saat.type = 'time';
      saat.id = 'bsaat';
      bd.parentNode.insertBefore(saat, bd.nextSibling);
      bd.parentNode.insertBefore(bar, bd);
    }
  }

  function gecerliYil(v){
    if(!v) return true;
    const y = parseInt(v.split('-')[0], 10);
    return y >= 1935 && y <= 2025;
  }

  window.burcBul = function(){
    const v = document.getElementById('bdate').value;
    if(!v) return alert('Lütfen doğum tarihinizi seçin!');
    if(!gecerliYil(v)) return alert('⚠️ Lütfen 1935 - 2025 yılları arasında geçerli bir doğum tarihi girin!');
    window.burcGoster(getZIdx(v), v);
  };

  window.burcGoster = async function(i, tarih){
    if(tarih && !gecerliYil(tarih)) return alert('⚠️ Lütfen 1935 - 2025 yılları arasında geçerli bir doğum tarihi girin!');
    window._sonBurcIdx = i;
    const b = BURC[i];
    const o = document.getElementById('bo');
    o.style.display = 'block';
    const turAd = window._burcTur === 'haftalik' ? 'Haftanın Yorumu' : (window._burcTur === 'aylik' ? 'Ayın Yorumu' : 'Günün Yorumu');
    o.textContent = '🔭 ' + b.ad + ' için ' + turAd + ' canlı olarak çekiliyor...';
    let canli = null;
    try{
      const r = await fetch('/api/burc?b=' + SLUGLAR[i] + '&tur=' + window._burcTur);
      const d = await r.json();
      if(d && d.ok && d.yorum) canli = d;
    }catch(e){}

    o.innerHTML = '';
    const mk = (tag, css, txt) => { const el = document.createElement(tag); if(css) el.style.cssText = css; if(txt) el.textContent = txt; return el; };
    o.appendChild(mk('div', 'color:#38bdf8;font-size:18px;font-weight:800;margin-bottom:6px', b.ad + ' (' + b.el + ' | Yönetici: ' + b.gez + ')'));
    if(tarih){
      const d = new Date(tarih);
      const sv = (document.getElementById('bsaat')||{}).value || '';
      const yuks = sv ? (' | ⬆️ Yükselen: ' + BURC[(i + Math.floor(((parseInt(sv.split(':')[0],10)-6+24)%24)/2))%12].ad) : '';
      o.appendChild(mk('div', 'font-size:13.5px;color:#cbd5e1;margin-bottom:8px', '🔢 Doğum Tarihi (' + tarih + '): Yaşam yolu sayın ' + (1+(d.getFullYear()+d.getDate()+d.getMonth())%9) + yuks));
    }
    const box = mk('div', 'padding:12px;border-radius:12px;background:#0f172a;border:1px solid #334155;margin-bottom:8px');
    if(canli){
      box.appendChild(mk('div', 'color:#f59e0b;font-weight:800;margin-bottom:5px', '📰 ' + canli.baslik));
      box.appendChild(mk('div', 'color:#f1f5f9;font-size:14px;line-height:1.5', canli.yorum));
    } else {
      box.appendChild(mk('div', 'color:#f59e0b;font-weight:800;margin-bottom:5px', '🌌 ' + turAd + ' (' + b.ad + ')'));
      box.appendChild(mk('div', 'color:#f1f5f9;font-size:14px', b.ask + ' ' + b.para));
    }
    o.appendChild(box);
    o.appendChild(mk('div', 'color:#fbbf24;font-size:13px', '🤣 Günün Esprili Notu: ' + b.komik));
    if(typeof addTools === 'function') addTools('bo');
  };
})();
