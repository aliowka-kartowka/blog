(() => {
  const button = document.querySelector('#motion');
  const preference = matchMedia('(prefers-reduced-motion: reduce)');
  let paused = preference.matches;
  try { const saved = localStorage.getItem('dev-world-motion'); if (saved !== null) paused = saved === 'paused'; } catch {}
  function render() {
    document.body.classList.toggle('motion-paused', paused);
    button.setAttribute('aria-pressed', String(paused));
    button.textContent = paused ? 'Play motion' : 'Pause motion';
  }
  button?.addEventListener('click', () => {
    paused = !paused;
    try { localStorage.setItem('dev-world-motion', paused ? 'paused' : 'playing'); } catch {}
    render();
  });
  preference.addEventListener('change', event => { paused = event.matches; render(); });
  if (button) render();
})();
