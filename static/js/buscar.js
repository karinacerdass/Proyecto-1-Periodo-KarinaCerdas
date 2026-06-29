/* =============================================
   PULSE CONTACTS — buscar.js
   UI helpers (la búsqueda real la hace Flask)
   ============================================= */
const buscarInput = document.getElementById('buscar-input');
const buscarClear = document.getElementById('buscar-clear');

if (buscarInput && buscarClear) {
  // Mostrar X si hay texto
  buscarClear.classList.toggle('visible', buscarInput.value.length > 0);

  buscarInput.addEventListener('input', () => {
    buscarClear.classList.toggle('visible', buscarInput.value.length > 0);
  });

  buscarClear.addEventListener('click', () => {
    buscarInput.value = '';
    buscarClear.classList.remove('visible');
    window.location.href = window.location.pathname;
  });
}
