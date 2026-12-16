(function(){
  async function ekranUyanikTut(){
    try{ if('wakeLock' in navigator) await navigator.wakeLock.request('screen'); }catch(e){}
  }
  document.addEventListener('pointerdown', ekranUyanikTut, {once:true});
  setInterval(() => { fetch('/ping').catch(()=>{}); }, 300000);
})();
