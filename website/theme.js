// Apply the saved theme before painting; no external requests.
try {
  const preference = localStorage.getItem('original-writer-theme') || 'system';
  document.documentElement.dataset.theme = preference === 'dark' ||
    (preference !== 'light' && matchMedia('(prefers-color-scheme: dark)').matches) ? 'dark' : 'light';
} catch (_) {}
