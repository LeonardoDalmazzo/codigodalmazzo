// Carregado antes do CSS para que a primeira pintura use a escolha salva.
try {
  const choice = localStorage.getItem('codigodalmazzo.theme');
  if (choice === 'light' || choice === 'dark') document.documentElement.dataset.theme = choice;
} catch {
  // O CSS segue a preferência do sistema quando o armazenamento está indisponível.
}
