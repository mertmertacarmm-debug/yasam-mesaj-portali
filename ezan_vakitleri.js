(function(){
  const eski = document.getElementById('ezanKart');
  if(eski) eski.remove();

  const wrap = document.querySelector('.wrap') || document.body;
  const kart = document.createElement('div');
  kart.id = 'ezanKart';
  kart.style.cssText = 'max-width:920px;margin:12px auto;padding:16px;border-radius:16px;background:linear-gradient(145deg,#0f172a,#1e1b4b);border:1.5px solid #38bdf8;box-shadow:0 8px 25px rgba(56,189,248,.18)';
  kart.innerHTML = '<div style="display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-bottom:12px"><div><strong style="color:#38bdf8;font-size:17px">🕌 Canlı Ezan & Namaz Vakitleri (81 İl & 973 İlçe)</strong><div id="ezKonum" style="font-size:12.5px;color:#cbd5e1;margin-top:2px">📍 Konum algılanıyor...</div></div><div id="ezSayac" style="background:#090d16;border:1px solid #f59e0b;color:#fbbf24;padding:8px 14px;border-radius:10px;font-weight:900;font-size:14px">⏳ Hesaplanıyor...</div></div><div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:12px"><select id="ezIl" style="flex:1;min-width:140px;margin:0"></select><select id="ezIlce" style="flex:1;min-width:140px;margin:0"></select><button type="button" id="ezBtn" style="width:auto;margin:0;padding:10px 16px;background:linear-gradient(90deg,#0284c7,#10b981);color:#fff;font-weight:800;border-radius:10px">🔍 Vakitleri Getir</button></div><div id="ezGrid" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:8px"></div>';
  const tabs = document.querySelector('.tabs');
  if(tabs && tabs.parentNode) tabs.parentNode.insertBefore(kart, tabs); else wrap.prepend(kart);

  const sIl = document.getElementById('ezIl'), sIlce = document.getElementById('ezIlce');
  let TUM_ILLER = {};
  let timer = null;

  function ilceDoldur(il, secili){
    sIlce.innerHTML = '';
    const list = TUM_ILLER[il] || ['Merkez'];
    list.forEach(ic => {
      const o = document.createElement('option');
      o.value = ic;
      o.textContent = ic;
      sIlce.appendChild(o);
    });
    if(secili && list.includes(secili)) sIlce.value = secili;
  }

  function baslatSayac(vakitler){
    if(timer) clearInterval(timer);
    const sirali = Object.entries(vakitler);
    function guncelle(){
      const now = new Date();
      let hedef = null, hedefAd = '';
      for(const [ad, saat] of sirali){
        const [h, m] = saat.split(':').map(Number);
        const d = new Date(now.getFullYear(), now.getMonth(), now.getDate(), h, m, 0);
        if(d > now){ hedef = d; hedefAd = ad; break; }
      }
      if(!hedef){
        const [h, m] = sirali[0][1].split(':').map(Number);
        hedef = new Date(now.getFullYear(), now.getMonth(), now.getDate() + 1, h, m, 0);
        hedefAd = sirali[0][0];
      }
      const fark = Math.max(0, Math.floor((hedef - now) / 1000));
      const sa = String(Math.floor(fark / 3600)).padStart(2, '0');
      const dk = String(Math.floor((fark % 3600) / 60)).padStart(2, '0');
      const sn = String(fark % 60).padStart(2, '0');
      document.getElementById('ezSayac').textContent = '⏳ ' + hedefAd + ' Ezanına: ' + sa + ':' + dk + ':' + sn;
      document.querySelectorAll('.ezBox').forEach(b => {
        b.style.borderColor = (b.dataset.ad === hedefAd) ? '#f59e0b' : '#334155';
        b.style.background = (b.dataset.ad === hedefAd) ? '#1e1b4b' : '#090d16';
      });
    }
    guncelle();
    timer = setInterval(guncelle, 1000);
  }

  async function ezanYukle(il, ilce){
    const g = document.getElementById('ezGrid');
    g.innerHTML = '<div style="color:#38bdf8">Vakitler yükleniyor...</div>';
    try{
      const r = await fetch('/api/ezan?il=' + encodeURIComponent(il || '') + '&ilce=' + encodeURIComponent(ilce || ''));
      const d = await r.json();
      if(d && d.ok && d.vakitler){
        document.getElementById('ezKonum').textContent = '📍 ' + d.konum + ' (Diyanet Vakitleri)';
        if(d.il && TUM_ILLER[d.il]){
          sIl.value = d.il;
          ilceDoldur(d.il, d.ilce);
        }
        g.innerHTML = '';
        Object.entries(d.vakitler).forEach(([ad, saat]) => {
          const box = document.createElement('div');
          box.className = 'ezBox';
          box.dataset.ad = ad;
          box.style.cssText = 'background:#090d16;border:1.5px solid #334155;border-radius:12px;padding:10px;text-align:center';
          box.innerHTML = '<div style="font-size:12px;color:#94a3b8;font-weight:700">' + ad + '</div><div style="font-size:19px;font-weight:900;color:#fff;margin-top:4px">' + saat + '</div>';
          g.appendChild(box);
        });
        baslatSayac(d.vakitler);
      } else {
        g.innerHTML = '<div style="color:#fbbf24">⚠️ Bu il/ilçe için vakit alınamadı.</div>';
      }
    }catch(e){ g.innerHTML = '<div style="color:#ef4444">Bağlantı hatası.</div>'; }
  }

  sIl.onchange = () => { ilceDoldur(sIl.value); ezanYukle(sIl.value, sIlce.value); };
  sIlce.onchange = () => ezanYukle(sIl.value, sIlce.value);
  document.getElementById('ezBtn').onclick = () => ezanYukle(sIl.value, sIlce.value);

  (async function baslat(){
    try{
      const r = await fetch('/api/iller');
      const j = await r.json();
      if(j && j.ok && j.iller){
        TUM_ILLER = j.iller;
        sIl.innerHTML = '';
        Object.keys(TUM_ILLER).sort((a,b)=>a.localeCompare(b,'tr')).forEach(il => {
          const o = document.createElement('option');
          o.value = il;
          o.textContent = il;
          sIl.appendChild(o);
        });
        sIl.value = 'Bursa';
        ilceDoldur('Bursa', 'İnegöl');
      }
    }catch(e){}
    ezanYukle('', '');
  })();
})();
