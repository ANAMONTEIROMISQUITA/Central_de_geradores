(function () {
  const form = document.getElementById("form");
  const lista = document.getElementById("lista");
  const aviso = document.getElementById("aviso");
  const copiarTudo = document.getElementById("copiar-tudo");
  const slug = form.dataset.slug;

  function parametros() {
    const params = new URLSearchParams();
    for (const el of form.elements) {
      if (!el.name) continue;
      params.set(el.name, el.type === "checkbox" ? String(el.checked) : el.value);
    }
    return params;
  }

  async function copiar(texto, botao) {
    try {
      await navigator.clipboard.writeText(texto);
    } catch (e) {
      const area = document.createElement("textarea");
      area.value = texto;
      document.body.appendChild(area);
      area.select();
      document.execCommand("copy");
      area.remove();
    }
    const original = botao.textContent;
    botao.textContent = "Copiado";
    setTimeout(() => (botao.textContent = original), 1200);
  }

  function mostrar(resultados) {
    lista.innerHTML = "";
    resultados.forEach((texto) => {
      const li = document.createElement("li");
      li.className = "item";
      const span = document.createElement("span");
      span.className = "valor";
      span.textContent = texto;
      const b = document.createElement("button");
      b.type = "button";
      b.className = "copiar";
      b.textContent = "Copiar";
      b.setAttribute("aria-label", "Copiar " + texto);
      b.addEventListener("click", () => copiar(texto, b));
      li.append(span, b);
      lista.appendChild(li);
    });
    copiarTudo.hidden = false;
    copiarTudo.onclick = () => copiar(resultados.join("\n"), copiarTudo);
  }

  async function gerar() {
    aviso.hidden = true;
    try {
      const resp = await fetch(`/api/gerar/${slug}?` + parametros());
      const dados = await resp.json();
      if (!resp.ok) {
        aviso.textContent = dados.erro || "Não foi possível gerar. Tente de novo.";
        aviso.hidden = false;
        return;
      }
      mostrar(dados.resultados);
    } catch (e) {
      aviso.textContent = "Sem conexão com o servidor. Confira se o app.py está rodando.";
      aviso.hidden = false;
    }
  }

  form.addEventListener("submit", (e) => { e.preventDefault(); gerar(); });
})();
