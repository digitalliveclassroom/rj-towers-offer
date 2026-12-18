// Shared countdown: offer ends at midnight 1 Jan 2027, Pakistan time (same moment for every viewer).
(function(){
  const END = new Date("2027-01-01T00:00:00+05:00").getTime();
  const q = new URLSearchParams(location.search).get("name");
  document.querySelectorAll("[data-name]").forEach(el => { if (q) el.textContent = el.dataset.name.replace("{n}", q); });
  const pad = n => String(n).padStart(2, "0");
  const set = (k, v) => document.querySelectorAll("[data-t=" + k + "]").forEach(el => el.textContent = v);
  function tick(){
    const t = Math.max(0, END - Date.now());
    if (t === 0){
      document.querySelectorAll("[data-live]").forEach(e => e.style.display = "none");
      document.querySelectorAll("[data-ended]").forEach(e => e.style.display = "block");
      return;
    }
    const d = Math.floor(t/864e5);
    set("d", pad(d)); set("dd", d);
    set("h", pad(Math.floor(t/36e5)%24));
    set("m", pad(Math.floor(t/6e4)%60));
    set("s", pad(Math.floor(t/1e3)%60));
  }
  tick(); setInterval(tick, 1000);
})();
