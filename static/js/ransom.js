(function () {
  const ESTILOS = 10;

  function semente(texto) {
    let h = 2166136261;
    for (const ch of texto) { h ^= ch.charCodeAt(0); h = Math.imul(h, 16777619); }
    return h >>> 0;
  }
  function mulberry32(a) {
    return function () {
      a |= 0; a = (a + 0x6D2B79F5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function recorte(rand) {
    const a = () => (rand() * 7).toFixed(1) + "%";
    const b = () => (100 - rand() * 7).toFixed(1) + "%";
    return `polygon(${a()} ${a()}, 35% ${a()}, 70% ${a()}, ${b()} ${a()}, ${b()} 50%, ` +
           `${b()} ${b()}, 65% ${b()}, 30% ${b()}, ${a()} ${b()}, ${a()} 45%)`;
  }

  function montar(el) {
    const texto = el.dataset.ransom || el.textContent.trim();
    const rand = mulberry32(semente(texto));
    let anterior = Math.floor(rand() * ESTILOS);
    el.setAttribute("aria-label", texto);
    el.textContent = "";
    texto.split(" ").forEach((palavra) => {
      const p = document.createElement("span");
      p.className = "p";
      p.setAttribute("aria-hidden", "true");
      for (const letra of palavra) {
        const c = document.createElement("span");
        anterior = (anterior + 1 + Math.floor(rand() * (ESTILOS - 1))) % ESTILOS;
        c.className = "c e" + anterior;
        c.textContent = letra;
        const giro = (rand() * 8 - 4).toFixed(1);
        const sobe = (rand() * 0.14 - 0.07).toFixed(2);
        c.style.transform = `rotate(${giro}deg) translateY(${sobe}em)`;
        c.style.clipPath = recorte(rand);
        p.appendChild(c);
      }
      el.appendChild(p);
    });
  }

  document.querySelectorAll("[data-ransom]").forEach(montar);
})();
