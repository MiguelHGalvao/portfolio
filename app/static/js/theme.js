try {
  const saved = localStorage.getItem("appearance");
  if (saved === "dark" || saved === "light")
    document.documentElement.dataset.theme = saved;
} catch {
  /* O tema do sistema também funciona sem armazenamento. */
}
