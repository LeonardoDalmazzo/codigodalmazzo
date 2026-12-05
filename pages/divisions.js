// Uma translação por SVG. A moldura de cada card continua reservando seu lugar.
const choreography = {
  toro: { start: .10, end: .70, origin: (slot, panel) => [panel.right - slot.left + 1, panel.top - slot.bottom - 1] },
  helice: { start: .20, end: .80, origin: (slot, panel) => [0, panel.bottom - slot.top + 1] },
  torre: { start: .30, end: .90, origin: (slot, panel) => [panel.left - slot.right - 1, 0] },
};
const clamp = value => Math.min(1, Math.max(0, value));

function initDivisions(section) {
  if (!CSS.supports('position', 'sticky') || !CSS.supports('height', '100svh') || !CSS.supports('overflow', 'clip')) return;
  const panel = section.querySelector('.divisions__panel');
  const content = panel.querySelector('.container');
  const flights = [...content.querySelectorAll('.division-card')].map(card => {
    const slot = card.querySelector('.division-card__art');
    const symbol = slot.querySelector('.geometry');
    return { card, slot, symbol, path: choreography[symbol.dataset.shape] };
  });
  if (!flights.length || flights.some(flight => !flight.path)) return;
  const layout = matchMedia('(min-width: 48rem) and (prefers-reduced-motion: no-preference)');
  const mouse = matchMedia('(hover: hover) and (pointer: fine)');
  let pinned = false;
  let startY = 0;
  let travel = 1;
  let progress = -1;
  let frame = 0;
  let pointer = null;
  let hovered = null;

  function setHover(card) {
    if (hovered === card) return;
    hovered?.removeAttribute('data-ink-hover');
    card?.setAttribute('data-ink-hover', '');
    hovered = card;
  }

  function checkHover() {
    if (!pointer || !mouse.matches || document.documentElement.hasAttribute('data-study-touch')) {
      setHover(null);
      return;
    }
    // O hit test considera o traçado já transformado, o recorte e a ordem real de pintura.
    let hit = document.elementFromPoint(pointer.x, pointer.y);
    // Os links ficam clicáveis mesmo onde o desenho cruza sua área de toque.
    if (panel.contains(hit) && hit?.closest('.text-link')) {
      const underneath = document.elementsFromPoint(pointer.x, pointer.y);
      hit = underneath.find(node => node.matches('.divisions .geometry use')) || hit;
    }
    const card = hit?.closest('.division-card');
    setHover(card && panel.contains(card) && (hit.closest('.geometry') || card.hasAttribute('data-docked'))
      ? card : null);
  }

  function paint() {
    frame = 0;
    if (!pinned) return;
    const next = clamp((scrollY - startY) / travel);
    if (next !== progress) {
      progress = next;
      for (const flight of flights) {
        const { start, end } = flight.path;
        const t = clamp((progress - start) / (end - start));
        const remaining = 1 - t * t * (3 - 2 * t);
        flight.symbol.style.setProperty('--flight-x', flight.x * remaining + 'px');
        flight.symbol.style.setProperty('--flight-y', flight.y * remaining + 'px');
        flight.card.toggleAttribute('data-docked', t === 1);
      }
    }
    checkHover();
  }

  function schedule() {
    if (!pinned || frame) return;
    // Também atualiza nos saltos que atravessam a cena inteira (âncoras, Page Down).
    if (scrollY < startY - innerHeight && progress === 0 && !hovered) return;
    if (scrollY > startY + travel + innerHeight && progress === 1 && !hovered) return;
    frame = requestAnimationFrame(paint);
  }

  function measure() {
    pinned = layout.matches && content.offsetHeight + 16 <= innerHeight;
    section.toggleAttribute('data-pin', pinned);
    if (!pinned) {
      setHover(null);
      for (const { card, symbol } of flights) {
        card.removeAttribute('data-docked');
        symbol.style.removeProperty('--flight-x');
        symbol.style.removeProperty('--flight-y');
      }
      return;
    }
    const bounds = panel.getBoundingClientRect();
    startY = section.getBoundingClientRect().top + section.clientTop + scrollY;
    // A altura do espaçador mede a entrada; seu padding prolonga apenas o sticky.
    travel = parseFloat(getComputedStyle(section, '::after').height);
    for (const flight of flights) {
      [flight.x, flight.y] = flight.path.origin(flight.slot.getBoundingClientRect(), bounds);
    }
    progress = -1;
    cancelAnimationFrame(frame);
    paint();
  }

  function rememberPointer(event) {
    pointer = event.pointerType === 'touch' ? null : { x: event.clientX, y: event.clientY };
    schedule();
  }
  function forgetPointer() {
    pointer = null;
    setHover(null);
  }
  window.addEventListener('pointermove', rememberPointer, { passive: true });
  panel.addEventListener('wheel', rememberPointer, { passive: true });
  document.documentElement.addEventListener('pointerleave', forgetPointer);
  window.addEventListener('blur', forgetPointer);
  window.addEventListener('scroll', schedule, { passive: true });
  window.addEventListener('resize', measure);
  layout.addEventListener('change', measure);
  mouse.addEventListener('change', forgetPointer);
  if ('ResizeObserver' in window) {
    const observer = new ResizeObserver(measure);
    observer.observe(content);
    observer.observe(document.body);
  }
  document.fonts.ready.then(measure);
  measure();
}

document.querySelectorAll('.divisions').forEach(initDivisions);
