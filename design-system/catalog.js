const dialog = document.querySelector('.demo-dialog');
const opener = document.querySelector('[data-show-dialog]');
if (dialog && typeof dialog.showModal === 'function') {
  opener.hidden = false;
  opener.addEventListener('click', () => dialog.showModal());
}
