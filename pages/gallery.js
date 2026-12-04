const studies = [
  { file: 'toro', title: 'Toro em torção', alt: 'Escultura anelar formada por lâminas com uma torção contínua.' },
  { file: 'onda', title: 'Onda helicoidal', alt: 'Lâminas elípticas dispostas em uma onda helicoidal.' },
  { file: 'torre', title: 'Torre modular', alt: 'Planos quadrados sobrepostos e girados em torno de um eixo.' },
];
const gallery = document.querySelector('[data-gallery]');
if (gallery) {
  const image = gallery.querySelector('img');
  const controls = gallery.querySelector('.study__controls');
  let index = 0;
  controls.addEventListener('click', event => {
    const button = event.target.closest('button');
    if (!button) return;
    index = (index + Number(button.dataset.step) + studies.length) % studies.length;
    const study = studies[index];
    const base = new URL('../assets/images/' + study.file, import.meta.url).href;
    image.srcset = `${base}-480.webp 480w, ${base}-960.webp 960w`;
    image.src = base + '-960.webp';
    image.alt = study.alt;
    gallery.querySelector('[data-counter]').textContent = 'Estudo ' + String(index + 1).padStart(2, '0');
    gallery.querySelector('[data-study-name]').textContent = study.title;
  });
  controls.hidden = false;
}
