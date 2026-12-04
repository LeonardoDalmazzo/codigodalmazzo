export function initMarquees() {
  const preference = matchMedia('(prefers-reduced-motion: reduce)');
  document.querySelectorAll('.marquee').forEach(band => {
    const group = band.querySelector('.marquee__group');
    const duplicate = group.cloneNode(true);
    const toggle = band.querySelector('button');
    duplicate.setAttribute('aria-hidden','true');
    group.after(duplicate);

    function adapt() {
      const reduced = preference.matches;
      band.toggleAttribute('data-ready', !reduced);
      toggle.hidden = reduced;
      duplicate.hidden = reduced;
    }
    toggle.addEventListener('click', () => {
      const paused = band.classList.toggle('is-paused');
      toggle.setAttribute('aria-pressed', String(paused));
    });
    if ('IntersectionObserver' in window) {
      const observer = new IntersectionObserver(([entry]) => band.classList.toggle('is-idle', !entry.isIntersecting));
      observer.observe(band);
    }
    preference.addEventListener('change', adapt);
    adapt();
  });
}
