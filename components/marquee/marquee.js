export function initMarquees() {
  const preference = matchMedia('(prefers-reduced-motion: reduce)');
  document.querySelectorAll('.marquee').forEach(band => {
    const group = band.querySelector('.marquee__group');
    const duplicate = group.cloneNode(true);
    const pixelsPerSecond = 42;
    const measure = () => band.style.setProperty('--ticker-duration', group.offsetWidth / pixelsPerSecond + 's');
    new ResizeObserver(measure).observe(group);
    duplicate.setAttribute('aria-hidden','true');
    group.after(duplicate);

    function adapt() {
      const reduced = preference.matches;
      band.toggleAttribute('data-ready', !reduced);
      duplicate.hidden = reduced;
    }
    preference.addEventListener('change', adapt);
    adapt();
  });
}
