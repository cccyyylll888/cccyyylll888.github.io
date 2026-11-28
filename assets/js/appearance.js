// Apply the saved appearance before the first paint; navigation needs no JS.
(() => {
  'use strict';
  const key = 'yuliang-chen-theme';
  const valid = value => ['system', 'light', 'dark'].includes(value);
  const system = window.matchMedia('(prefers-color-scheme: dark)');
  let preference = 'system';
  let select;
  try {
    const saved = window.localStorage.getItem(key);
    if (valid(saved)) preference = saved;
  } catch (_) { /* Storage can be blocked; the switch still works. */ }

  function apply() {
    const theme = preference === 'system' ? (system.matches ? 'dark' : 'light') : preference;
    document.documentElement.dataset.theme = theme;
    const meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.content = theme === 'dark' ? '#191d22' : '#ffffff';
    if (select) select.value = preference;
  }
  apply();
  system.addEventListener('change', () => {
    if (preference === 'system') apply();
  });
  window.addEventListener('storage', event => {
    if (event.key !== key && event.key !== null) return;
    preference = valid(event.newValue) ? event.newValue : 'system';
    apply();
  });
  document.addEventListener('DOMContentLoaded', () => {
    select = document.getElementById('theme-select');
    if (select) {
      select.disabled = false;
      select.addEventListener('change', () => {
        preference = valid(select.value) ? select.value : 'system';
        apply();
        try { window.localStorage.setItem(key, preference); } catch (_) { /* Optional persistence. */ }
      });
      apply();
    }
    const picker = document.querySelector('.language-picker');
    if (!picker) return;
    document.addEventListener('click', event => {
      if (!picker.contains(event.target)) picker.open = false;
    });
    document.addEventListener('keydown', event => {
      if (event.key === 'Escape' && picker.open) {
        picker.open = false;
        picker.querySelector('summary').focus();
      }
    });
  });
})();
