const root = document.documentElement;
const toggle = document.getElementById("theme-toggle");

function applyTheme(theme) {
  const dark = theme === "dark";
  root.dataset.theme = dark ? "dark" : "light";
  toggle.textContent = dark ? "Light mode" : "Dark mode";
  toggle.setAttribute("aria-pressed", String(dark));
  toggle.setAttribute("aria-label", dark ? "Enable light mode" : "Enable dark mode");
}

try {
  const saved = localStorage.getItem("resume-theme");
  applyTheme(saved || (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"));
} catch {
  applyTheme("light");
}

toggle.addEventListener("click", () => {
  const next = root.dataset.theme === "dark" ? "light" : "dark";
  applyTheme(next);
  try { localStorage.setItem("resume-theme", next); } catch { /* Theme still works. */ }
});
