export function initReveals() {
  const elements = document.querySelectorAll('[data-reveal]');
  if (!elements.length || !('IntersectionObserver' in window)) return;
  document.querySelectorAll('[data-stagger]').forEach(group => {
    group.querySelectorAll(':scope > [data-reveal]').forEach((item, index) => {
      item.style.setProperty('--stagger-delay', `${Math.min(index, 4) * 70}ms`);
    });
  });
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add('is-entering');
      observer.unobserve(entry.target);
    }
  }, { threshold: .08 });
  elements.forEach(item => observer.observe(item));
}
