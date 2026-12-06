const failure = 'Não foi possível enviar sua mensagem. Tente novamente ou entre em contato pelo WhatsApp.';
const emit = (name, detail = {}) => document.dispatchEvent(new CustomEvent(name, {detail}));

function formatPhone(value) {
  const digits = value.replace(/\D/g, '');
  if (!/^[+\d ().-]+$/.test(value)) return value;
  const brazil = digits.match(/^(55)?(\d{2})(\d{4,5})(\d{4})$/);
  return brazil ? (brazil[1] ? '+55 ' : '') + '(' + brazil[2] + ') ' + brazil[3] + '-' + brazil[4] : value;
}

export function initContactForms() {
  document.querySelectorAll('.contact-whatsapp').forEach(link =>
    link.addEventListener('click', () => emit('whatsapp_click', {
      contact_method: 'whatsapp', contact_recipient: link.dataset.recipient,
      contact_placement: 'contact_section',
      contact_division: link.closest('[data-contact-division]')?.dataset.contactDivision || 'codigodalmazzo'
    })));
  document.querySelectorAll('[data-contact-form]').forEach(form => {
    const fields = form.elements;
    const button = form.querySelector('[type=submit]');
    const feedback = form.querySelector('[role=status]');
    const subject = new URLSearchParams(location.search).get('assunto');
    if ([...fields.subject.options].some(option => option.value === subject)) fields.subject.value = subject;
    let started = false;
    function error(field, message) {
      field.setAttribute('aria-invalid', String(Boolean(message)));
      form.querySelector('#error-' + field.name).textContent = message;
    }
    form.addEventListener('input', event => {
      if (!event.target.hasAttribute('aria-describedby')) return;
      if (!started) { emit('contact_form_start'); started = true; }
      error(event.target, '');
      feedback.textContent = '';
    });
    fields.phone.addEventListener('blur', () => { fields.phone.value = formatPhone(fields.phone.value.trim()); });
    form.addEventListener('invalid', event => {
      if (event.target.hasAttribute('aria-describedby')) error(event.target, event.target.validationMessage);
    }, true);
    form.addEventListener('submit', async event => {
      event.preventDefault();
      if (button.disabled) return;
      const invalid = [
        [fields.name, !/\p{L}/u.test(fields.name.value), 'Informe seu nome.'],
        [fields.message, fields.message.value.trim().length < 10, 'Escreva pelo menos 10 caracteres.']
      ].find(([, fails]) => fails);
      if (invalid) {
        error(invalid[0], invalid[2]);
        invalid[0].focus();
        return;
      }
      emit('contact_form_submit');
      const body = new URLSearchParams(new FormData(form));
      const fieldset = form.querySelector('fieldset');
      fieldset.disabled = true;
      button.disabled = true;
      button.textContent = 'Enviando…';
      form.setAttribute('aria-busy', 'true');
      feedback.textContent = 'Envio em andamento.';
      const controller = new AbortController();
      const timeout = setTimeout(() => controller.abort(), 45000);
      try {
        const response = await fetch(form.action, {method: 'POST', headers: {Accept: 'application/json'},
          body, signal: controller.signal});
        const result = await response.json();
        if (!response.ok || result.ok !== true) {
          const invalid = Object.entries(result.errors || {}).filter(([key]) =>
            ['name','subject','email','phone','message'].includes(key));
          invalid.forEach(([key, message]) => error(fields[key], message));
          fieldset.disabled = false;
          form.dataset.state = 'error';
          if (invalid.length) fields[invalid[0][0]].focus();
          feedback.textContent = result.message || failure;
          emit('contact_form_error');
          return;
        }
        form.dataset.state = 'success';
        form.reset();
        form.querySelectorAll('[aria-invalid]').forEach(field => error(field, ''));
        feedback.textContent = result.message;
        started = false;
        emit('generate_lead');
      } catch {
        form.dataset.state = 'error';
        feedback.textContent = failure;
        emit('contact_form_error');
      } finally {
        clearTimeout(timeout);
        fieldset.disabled = false;
        button.disabled = false;
        button.textContent = 'Enviar mensagem';
        form.removeAttribute('aria-busy');
      }
    });
  });
}
