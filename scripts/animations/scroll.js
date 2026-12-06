const clamp = value => Math.max(0, Math.min(1, value));
export const alignmentProgress = .38;

export function kineticTravel(scene) {
  if (scene.hasAttribute('data-ink-ready')) {
    return parseFloat(getComputedStyle(scene, '::after').paddingTop) / alignmentProgress;
  }
  return scene.offsetHeight - scene.firstElementChild.offsetHeight;
}

export function initScroll() {
  const bar = document.querySelector('.page-progress');
  const header = document.querySelector('.site-header');
  let previousY = Math.max(0, window.scrollY);
  const scenes = [...document.querySelectorAll('[data-kinetic]')];
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let ranges = [];
  let travel = 0;
  let pending = false;

  function paint() {
    pending = false;
    const y = Math.max(0, Math.min(window.scrollY, travel));
    if (header && y !== previousY) {
      header.classList.toggle('is-scrolling-down', y > previousY);
      previousY = y;
    }
    if (bar) bar.style.setProperty('--reading-progress', clamp(y / travel));
    ranges.forEach(({ element, top, length }) => {
      const progress = clamp((y - top) / length);
      // Convergência até 38%, leitura no centro, dispersão depois de 66%.
      const offset = Math.max(0, 1 - progress / alignmentProgress) - Math.max(0, (progress - .66) / .34);
      element.style.setProperty('--spread', offset.toFixed(4));
      element.style.setProperty('--distance', Math.abs(offset).toFixed(4));
    });
  }
  function schedule() {
    if (pending) return;
    pending = true;
    requestAnimationFrame(paint);
  }
  function measure() {
    document.documentElement.classList.toggle('kinetic-enabled', !reduced.matches);
    travel = Math.max(1, document.documentElement.scrollHeight - innerHeight);
    ranges = reduced.matches ? [] : scenes.map(element => ({
      element,
      top: element.getBoundingClientRect().top + window.scrollY,
      length: Math.max(1, kineticTravel(element)),
    }));
    schedule();
  }
  window.addEventListener('scroll', schedule, { passive: true });
  window.addEventListener('resize', measure);
  reduced.addEventListener('change', measure);
  if ('ResizeObserver' in window) new ResizeObserver(measure).observe(document.body);
  document.fonts.ready.then(measure);
  measure();
}
