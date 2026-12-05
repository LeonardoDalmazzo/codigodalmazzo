function initGallery(gallery) {
  const stage = gallery.querySelector('.study__art');
  const slides = [...stage.querySelector('.study__object').children];
  const controls = gallery.querySelector('.study__controls');
  let current = 0;
  let requested = 0;

  // Cada estudo adicional só é carregado quando o visitante o seleciona.
  function getImage(index) {
    const slide = slides[index];
    if (!(slide instanceof HTMLTemplateElement)) return slide;
    const image = slide.content.querySelector('.geometry').cloneNode(true);
    image.setAttribute('aria-hidden', 'true');
    slide.replaceWith(image);
    slides[index] = image;
    return image;
  }

  controls.addEventListener('click', async event => {
    const button = event.target.closest('[data-step]');
    if (!button) return;
    const index = (requested + Number(button.dataset.step) + slides.length) % slides.length;
    requested = index;
    if (index === current) return;
    const next = getImage(index);
    try {
      const asset = new Image();
      asset.src = next.querySelector('use').getAttribute('href').split('#')[0];
      await asset.decode();
    } catch {
      if (requested === index) requested = current;
      return;
    }
    if (index !== requested || current === index) return;
    slides[current].classList.remove('is-current');
    slides[current].setAttribute('aria-hidden', 'true');
    next.removeAttribute('aria-hidden');
    next.classList.add('is-current');
    current = index;
    gallery.querySelector('[data-counter]').textContent = 'Estudo ' + String(index + 1).padStart(2, '0');
    gallery.querySelector('[data-study-name]').textContent = next.dataset.title;
  });
  controls.hidden = false;
}

document.querySelectorAll('[data-gallery]').forEach(initGallery);
