const dialog = document.querySelector('.demo-dialog');
const opener = document.querySelector('[data-show-dialog]');
if (dialog && typeof dialog.showModal === 'function') {
  opener.hidden = false;
  opener.addEventListener('click', () => dialog.showModal());
}

const preview = document.querySelector('#contact-preview');
const form = document.querySelector('[data-contact-form]');
document.querySelector('#contact-preview-label').hidden = false;
preview.addEventListener('change', () => {
  const state = preview.value;
  const fields = form.elements;
  const button = form.querySelector('button');
  form.reset();
  form.dataset.state = state;
  form.querySelectorAll('[aria-invalid]').forEach(field => field.removeAttribute('aria-invalid'));
  form.querySelectorAll('.field-error').forEach(text => { text.textContent = ''; });
  fields.name.value = state === 'filled' ? 'Nome de exemplo' : '';
  fields.name.setAttribute('aria-invalid', String(state === 'invalid'));
  form.querySelector('#error-name').textContent = state === 'invalid' ? 'Informe seu nome.' : '';
  form.querySelector('fieldset').disabled = ['disabled', 'loading'].includes(state);
  button.disabled = form.querySelector('fieldset').disabled;
  button.textContent = state === 'loading' ? 'Enviando…' : 'Enviar mensagem';
  form.setAttribute('aria-busy', String(state === 'loading'));
  const messages = {loading: 'Prévia de envio em andamento.', success: 'Prévia de mensagem enviada.', error: 'Prévia de falha no envio.'};
  form.querySelector('[role=status]').textContent = messages[state] || '';
  if (state === 'focus') fields.name.focus();
});
