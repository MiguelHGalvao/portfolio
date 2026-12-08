const one = (selector) => document.querySelector(selector);
const normalize = (text) =>
  text
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .trim();
const theme = one("#theme");
theme.hidden = false;
theme.addEventListener("click", () => {
  const root = document.documentElement;
  const current =
    root.dataset.theme ||
    (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
  root.dataset.theme = current === "light" ? "dark" : "light";
  try {
    localStorage.setItem("appearance", root.dataset.theme);
  } catch {}
});
const narrow = matchMedia("(max-width:780px)");
const menu = one("#menu");
function menuState(open) {
  menu.hidden = !narrow.matches;
  one("#nav").hidden = narrow.matches && !open;
  menu.setAttribute("aria-expanded", String(open));
}
menuState(false);
narrow.addEventListener("change", () => menuState(false));
menu.addEventListener("click", () =>
  menuState(menu.getAttribute("aria-expanded") !== "true"),
);
document.addEventListener("keydown", (event) => {
  if (
    event.key === "Escape" &&
    narrow.matches &&
    menu.getAttribute("aria-expanded") === "true"
  ) {
    menuState(false);
    menu.focus();
  }
});
const tools = one("[data-tools]");
if (tools) {
  tools.hidden = false;
  const entries = [...document.querySelectorAll("[data-entry]")];
  function filter() {
    const query = normalize(one("[data-query]").value);
    let count = 0;
    for (const entry of entries) {
      const matches = [...tools.querySelectorAll("select")].every(
        (select) =>
          !select.value || entry.dataset[select.dataset.field] === select.value,
      );
      entry.hidden = !matches || !normalize(entry.textContent).includes(query);
      if (!entry.hidden) count++;
    }
    one("[data-count]").textContent = count
      ? count + (count === 1 ? " resultado" : " resultados")
      : "Nenhum resultado. Tente outro termo.";
  }
  tools.addEventListener("input", filter);
  tools.addEventListener("change", filter);
  filter();
}
const finder = one("#finder");
if (typeof finder.showModal === "function") {
  const query = one("#quick-query");
  function search() {
    let count = 0;
    for (const li of finder.querySelectorAll("li")) {
      li.hidden = !normalize(li.textContent + " " + li.dataset.text).includes(
        normalize(query.value),
      );
      if (!li.hidden) count++;
    }
    one("#quick-status").textContent = count
      ? count + " resultados"
      : "Nenhum resultado.";
  }
  function openFinder(event) {
    event.preventDefault();
    if (!finder.open) finder.showModal();
    query.value = "";
    search();
    query.focus();
  }
  one("#open-search").addEventListener("click", openFinder);
  document.addEventListener("keydown", (event) => {
    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k")
      openFinder(event);
  });
  finder.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
      event.preventDefault();
      finder.close();
    }
  });
  query.addEventListener("input", search);
  one("#close-search").addEventListener("click", () => finder.close());
}
const printButton = one("#print");
if (printButton) {
  printButton.hidden = false;
  printButton.addEventListener("click", () => window.print());
}
const copy = one("[data-copy]");
if (copy && navigator.clipboard) {
  copy.hidden = false;
  copy.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(copy.dataset.copy);
      one("#copy-status").textContent = "Endereço copiado.";
    } catch {
      one("#copy-status").textContent =
        "Selecione o endereço acima e copie pelo menu do navegador.";
    }
  });
}
