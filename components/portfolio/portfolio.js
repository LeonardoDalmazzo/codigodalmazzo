// O deslocamento horizontal deriva da rolagem nativa do documento.
function initPortfolio(section) {
  const scene = section.querySelector('.portfolio__scene');
  const panel = scene.querySelector('.portfolio__panel');
  const viewport = panel.querySelector('.portfolio__viewport');
  const track = viewport.firstElementChild;
  const cards = [...track.children];
  if (cards.length < 2) return;
  const controls = panel.querySelector('.portfolio__controls');
  const select = controls.querySelector('select');
  const output = controls.querySelector('output');
  const previous = controls.querySelector('[data-project-step="-1"]');
  const next = controls.querySelector('[data-project-step="1"]');
  const media = matchMedia('(prefers-reduced-motion: no-preference)');
  const format = number => String(number).padStart(2, '0');
  let pinned = false;
  let top = 0;
  let distance = 0;
  let viewportWidth = 1;
  let offsets = [];
  let active = -1;
  let paintFrame = 0;
  let measureFrame = 0;
  let lastX = -1;

  function paint() {
    paintFrame = 0;
    if (!pinned) return;
    const x = Math.min(distance, Math.max(0, window.scrollY - top));
    if (lastX === x) return;
    lastX = x;
    track.style.setProperty('--portfolio-x', `${-x}px`);
    for (let i = 0; i < cards.length; i++) {
      const phase = (x - offsets[i]) / viewportWidth;
      if (Math.abs(phase) <= 1) cards[i].style.setProperty('--mockup-x', (phase * 3).toFixed(2) + '%');
    }
    controls.style.setProperty('--portfolio-progress', (1 + x / distance * (cards.length - 1)) / cards.length);
    const index = offsets.reduce((nearest, offset, i) =>
      Math.abs(offset - x) < Math.abs(offsets[nearest] - x) ? i : nearest, 0);
    if (index !== active) {
      active = index;
      select.value = String(index);
      output.textContent = format(index + 1) + ' / ' + format(cards.length);
      // aria-disabled mantém o foco no acionador ao chegar a uma extremidade.
      previous.setAttribute('aria-disabled', String(index === 0));
      next.setAttribute('aria-disabled', String(index === cards.length - 1));
      cards.forEach((card, i) => card.querySelectorAll('a, button').forEach(link => {
        link.tabIndex = i === index ? 0 : -1;
      }));
    }
  }

  function onScroll() {
    if (pinned && !paintFrame) paintFrame = requestAnimationFrame(paint);
  }

  function measure() {
    measureFrame = 0;
    pinned = media.matches;
    section.toggleAttribute('data-pinned', pinned);
    controls.hidden = !pinned;
    if (pinned) {
      viewportWidth = viewport.clientWidth;
      distance = track.scrollWidth - viewportWidth;
      pinned = distance > 0 && panel.offsetHeight <= window.innerHeight + 1;
    }
    if (pinned) {
      top = scene.getBoundingClientRect().top + window.scrollY;
      offsets = cards.map(card => card.offsetLeft);
      scene.style.setProperty('--portfolio-travel', distance + 'px');
      lastX = -1;
      paint();
    } else {
      section.removeAttribute('data-pinned');
      controls.hidden = true;
      scene.style.removeProperty('--portfolio-travel');
      track.style.removeProperty('--portfolio-x');
      if (active >= 0) {
        track.querySelectorAll('a[tabindex], button[tabindex]').forEach(link => link.removeAttribute('tabindex'));
        active = -1;
      }
    }
  }
  function scheduleMeasure() {
    if (!measureFrame) measureFrame = requestAnimationFrame(measure);
  }
  function go(index) {
    if (!pinned || index < 0 || index >= cards.length) return;
    window.scrollTo({ top: top + offsets[index], behavior: 'instant' });
    paint();
  }

  select.addEventListener('change', () => go(select.selectedIndex));
  previous.addEventListener('click', () => go(active - 1));
  next.addEventListener('click', () => go(active + 1));
  track.addEventListener('focusin', event => {
    const card = event.target.closest('.project-card');
    if (card && cards.indexOf(card) !== active) go(cards.indexOf(card));
  });
  const dialog = section.querySelector('.portfolio__dialog');
  track.addEventListener('click', event => {
    const button = event.target.closest('.project-card__details');
    if (!button) return;
    const card = button.closest('.project-card');
    dialog.querySelector('h3').textContent = card.querySelector('h3').textContent;
    const copy = card.querySelector('.project-card__copy').cloneNode(true);
    copy.querySelectorAll('[tabindex]').forEach(link => link.removeAttribute('tabindex'));
    dialog.querySelector('.portfolio__detail-content').replaceChildren(copy);
    dialog.showModal();
  });
  const contents = section.querySelector('details');
  contents.addEventListener('click', event => {
    const link = event.target.closest('a');
    if (!link) return;
    contents.open = false;
    if (!pinned) return;
    event.preventDefault();
    measure();
    const index = cards.findIndex(card => '#' + card.id === link.hash);
    if (index >= 0) {
      go(index);
      cards[index].focus({ preventScroll: true });
    }
  });
  function alignHash() {
    const index = cards.findIndex(card => '#' + card.id === location.hash);
    if (index >= 0) go(index);
  }
  window.addEventListener('hashchange', alignHash);
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', scheduleMeasure);
  media.addEventListener('change', scheduleMeasure);
  if ('ResizeObserver' in window) {
    const observer = new ResizeObserver(scheduleMeasure);
    observer.observe(document.body);
    observer.observe(viewport);
  }
  document.fonts.ready.then(scheduleMeasure);
  measure();
  alignHash();
}

document.querySelectorAll('[data-portfolio]').forEach(initPortfolio);
