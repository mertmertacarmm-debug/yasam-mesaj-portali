(function(){
  const az = document.getElementById('azBar');
  if(az){
    az.querySelectorAll('button').forEach(b => {
      const h = b.textContent.trim();
      b.onclick = () => {
        const inp = document.getElementById('ri');
        if(inp){ inp.value = h.toLowerCase(); window.ry(); }
      };
    });
  }
  const eski = document.getElementById('kardesSiteKart');
  if(eski) eski.remove();
  const eskiGrid = document.getElementById('ayriSitelerGrid');
  if(eskiGrid) eskiGrid.remove();

  const u1 = 'https://nobetci-eczane-0oko.' + 'https://onrender.com';
  const u2 = 'https://akaryakit-hal-canli.' + 'https://onrender.com';

  const grid = document.createElement('div');
  grid.id = 'ayriSitelerGrid';
  grid.style.cssText = 'max-width:920px;margin:12px auto;display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px';

  // 1. Ayrı Kutu: Nöbetçi Eczane
  const k1 = document.createElement('div');
  k1.style.cssText = 'padding:16px;border-radius:16px;background:linear-gradient(145deg,#022c22,#064e3b);border:1.5px solid #10b981;display:flex;flex-direction:column;justify-content:space-between;gap:12px;box-shadow:0 8px 24px rgba(16,185,129,.18)';
  k1.innerHTML = '<div><div style="font-weight:900;font-size:16px;color:#34d399">🏥 81 İl Nöbetçi Eczane</div><div style="font-size:12.5px;color:#d1fae5;margin-top:4px;line-height:1.45">İnegöl, Bursa ve tüm Türkiye genelinde 7/24 açık nöbetçi eczaneleri harita ve telefonla görüntüleyin.</div></div>';
  const a1 = document.createElement('a');
  a1.href = u1; a1.target = '_blank'; a1.textContent = '💊 Nöbetçi Eczane Sitesine Git ›';
  a1.style.cssText = 'display:block;text-align:center;background:#10b981;color:#022c22;font-weight:900;font-size:13.5px;padding:10px 14px;border-radius:10px;text-decoration:none';
  k1.appendChild(a1);

  // 2. Ayrı Kutu: Akaryakıt & Hal Fiyatları
  const k2 = document.createElement('div');
  k2.style.cssText = 'padding:16px;border-radius:16px;background:linear-gradient(145deg,#271705,#451a03);border:1.5px solid #f59e0b;display:flex;flex-direction:column;justify-content:space-between;gap:12px;box-shadow:0 8px 24px rgba(245,158,11,.18)';
  k2.innerHTML = '<div><div style="font-weight:900;font-size:16px;color:#fbbf24">⛽ Canlı Akaryakıt & Hal Fiyatları</div><div style="font-size:12.5px;color:#fef3c7;margin-top:4px;line-height:1.45">Güncel benzin, motorin, LPG pompa fiyatlarını, döviz/altın kurlarını ve günlük hal piyasasını takip edin.</div></div>';
  const a2 = document.createElement('a');
  a2.href = u2; a2.target = '_blank'; a2.textContent = '📊 Akaryakıt & Hal Sitesine Git ›';
  a2.style.cssText = 'display:block;text-align:center;background:#f59e0b;color:#271705;font-weight:900;font-size:13.5px;padding:10px 14px;border-radius:10px;text-decoration:none';
  k2.appendChild(a2);

  grid.append(k1, k2);
  const tabs = document.querySelector('.tabs');
  const wrap = document.querySelector('.wrap') || document.body;
  if(tabs && tabs.parentNode) tabs.parentNode.insertBefore(grid, tabs);
  else wrap.prepend(grid);
})();
