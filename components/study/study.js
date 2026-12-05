function initTilt(stage) {
  const enabled = matchMedia('(hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference)');
  let frame = 0;
  let point;

  function update() {
    frame = 0;
    const bounds = stage.getBoundingClientRect();
    const x = (point.x - bounds.left) / bounds.width - .5;
    const y = (point.y - bounds.top) / bounds.height - .5;
    stage.style.setProperty('--tilt-x', `${-y * 14}deg`);
    stage.style.setProperty('--tilt-y', `${x * 20}deg`);
  }
  function reset() {
    cancelAnimationFrame(frame);
    frame = 0;
    stage.style.removeProperty('--tilt-x');
    stage.style.removeProperty('--tilt-y');
  }
  stage.addEventListener('pointermove', event => {
    if (!enabled.matches || event.pointerType === 'touch') return;
    point = { x: event.clientX, y: event.clientY };
    if (!frame) frame = requestAnimationFrame(update);
  }, { passive: true });
  stage.addEventListener('pointerleave', reset);
  stage.addEventListener('pointercancel', reset);
  enabled.addEventListener('change', reset);
}

export function initStudies() {
  document.querySelectorAll('.study__art').forEach(initTilt);
  // Em equipamentos híbridos, CSS :hover pode continuar ativo depois de um toque.
  const root = document.documentElement;
  function restoreMouse(event) {
    if (event.pointerType === 'touch') return;
    root.removeAttribute('data-study-touch');
    document.removeEventListener('pointermove', restoreMouse);
  }
  document.addEventListener('pointerdown', event => {
    if (event.pointerType !== 'touch') return;
    root.setAttribute('data-study-touch', '');
    document.addEventListener('pointermove', restoreMouse, { passive: true });
  }, { passive: true });
}
