(() => {
  const root = document.documentElement;
  const button = document.querySelector("[data-theme-toggle]");
  const stored = (() => {
    try { return localStorage.getItem("oak-lucy-theme"); } catch (_) { return null; }
  })();
  const systemDark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;

  function setTheme(theme) {
    root.dataset.theme = theme;
    root.style.colorScheme = theme;
    if (button) {
      button.textContent = theme === "dark" ? "☀" : "◐";
      button.setAttribute("aria-label", `Switch to ${theme === "dark" ? "light" : "dark"} theme`);
    }
  }

  setTheme(stored || (systemDark ? "dark" : "light"));

  if (button) {
    button.addEventListener("click", () => {
      const next = root.dataset.theme === "dark" ? "light" : "dark";
      setTheme(next);
      try { localStorage.setItem("oak-lucy-theme", next); } catch (_) {}
    });
  }
})();
