/* =============================================
   PULSE CONTACTS — principal.js
   Barra de búsqueda del topbar → buscar.html
   ============================================= */
const topbarInput = document.querySelector('.search-bar input');
if (topbarInput) {
  topbarInput.addEventListener('keydown', e => {
    if (e.key === 'Enter') {
      const q = topbarInput.value.trim();
      const base = topbarInput.closest('form')
        ? null
        : '/buscar';
      if (q && base) {
        window.location.href = `${base}?q=${encodeURIComponent(q)}`;
      }
    }
  });
}
