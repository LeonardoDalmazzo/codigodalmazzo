export function initBriefForms() {
  document.querySelectorAll('[data-brief-form]').forEach(form => {
    const fields = form.querySelector('fieldset');
    const message = form.elements.message;
    message.addEventListener('input', () => message.setCustomValidity(''));
    form.addEventListener('submit', event => {
      event.preventDefault();
      if (!message.value.trim()) {
        message.setCustomValidity('Descreva seu projeto para preparar o briefing.');
        message.reportValidity();
        return;
      }
      const values = new FormData(form);
      const lines = ['Briefing · codigodalmazzo', values.get('subject')];
      if (values.get('author').trim()) lines.push(values.get('author').trim());
      lines.push('', message.value.trim());
      const file = new Blob([lines.join('\n')], { type: 'text/plain;charset=utf-8' });
      const url = URL.createObjectURL(file);
      const download = document.createElement('a');
      download.href = url;
      download.download = 'briefing-codigodalmazzo.txt';
      download.click();
      window.setTimeout(() => URL.revokeObjectURL(url), 1000);
    });
    fields.disabled = false;
  });
}
