const systemTheme = window.matchMedia('(prefers-color-scheme: dark)');
const storageKey = 'codigodalmazzo.theme';

export function initTheme() {
  const root = document.documentElement;
  const controls = document.querySelectorAll('[data-theme-toggle]');

  function updateControls() {
    const dark = root.dataset.theme ? root.dataset.theme === 'dark' : systemTheme.matches;
    controls.forEach(control => {
      control.hidden = false;
      control.setAttribute('aria-pressed', String(dark));
    });
  }

  controls.forEach(control => control.addEventListener('click', () => {
    const choice = control.getAttribute('aria-pressed') === 'true' ? 'light' : 'dark';
    root.dataset.theme = choice;
    try { localStorage.setItem(storageKey, choice); } catch { /* A escolha vale nesta página. */ }
    updateControls();
  }));
  systemTheme.addEventListener('change', updateControls);
  window.addEventListener('storage', event => {
    if (event.key !== storageKey && event.key !== null) return;
    if (['light', 'dark'].includes(event.newValue)) root.dataset.theme = event.newValue;
    else delete root.dataset.theme;
    updateControls();
  });
  updateControls();
}
