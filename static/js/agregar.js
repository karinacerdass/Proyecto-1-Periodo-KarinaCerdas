/* =============================================
   PULSE CONTACTS — agregar.js
   Validación front-end + tip de Nix
   ============================================= */
const nameInput   = document.getElementById('nombre');
const phoneInput  = document.getElementById('telefono');
const emailInput  = document.getElementById('correo');
const tip         = document.getElementById('nix-tip');
const photoDrop   = document.getElementById('photo-drop');
const photoFile   = document.getElementById('photo-input');
const photoPreview = document.getElementById('photo-preview');

function setTip(msg, type = '') {
  if (!tip) return;
  tip.textContent = msg;
  tip.className = 'nix-tip glass' + (type ? ' ' + type : '');
}

function updateTip() {
  const n = nameInput  ? nameInput.value.trim()  : '';
  const p = phoneInput ? phoneInput.value.trim() : '';
  const e = emailInput ? emailInput.value.trim() : '';
  if (!n && !p && !e) { setTip('Completa los campos para guardar el contacto'); return; }
  if (!n) { setTip('¡Falta el nombre!', 'warning'); return; }
  if (!p) { setTip('¡Falta el teléfono!', 'warning'); return; }
  if (p && !/^\d{8}$/.test(p)) { setTip('El teléfono debe tener 8 dígitos exactos.', 'warning'); return; }
  if (!e) { setTip('¡Falta el correo!', 'warning'); return; }
  if (e && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e)) { setTip('El correo no tiene formato válido.', 'warning'); return; }
  setTip('¡Excelente! Todo listo para guardar 🎉', 'success');
}

if (nameInput)  nameInput.addEventListener('input',  updateTip);
if (phoneInput) phoneInput.addEventListener('input', updateTip);
if (emailInput) emailInput.addEventListener('input', updateTip);

// Tip de cambios en editar
const editFields = ['nombre','apellido','telefono','correo','direccion'];
editFields.forEach(id => {
  const el = document.getElementById(id);
  if (el) el.addEventListener('input', () => {
    if (tip) setTip('Has realizado cambios. No olvides guardarlos', 'changed');
  });
});

// Preview foto (solo visual)
if (photoDrop && photoFile) {
  photoDrop.addEventListener('click', () => photoFile.click());
  photoFile.addEventListener('change', e => {
    const file = e.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = ev => {
      if (photoPreview) {
        photoPreview.innerHTML = `<img src="${ev.target.result}" style="width:100%;height:100%;object-fit:cover;border-radius:50%"/>`;
      }
    };
    reader.readAsDataURL(file);
  });
}

// Validación al submit
const form = document.getElementById('form-agregar');
if (form) {
  form.addEventListener('submit', e => {
    const n = nameInput  ? nameInput.value.trim()  : 'ok';
    const p = phoneInput ? phoneInput.value.trim() : 'ok';
    const em = emailInput ? emailInput.value.trim() : 'ok';
    let msg = '';
    if (!n)  msg = 'El nombre es obligatorio.';
    else if (!p)  msg = 'El teléfono es obligatorio.';
    else if (!/^\d{8}$/.test(p))  msg = 'El teléfono debe tener exactamente 8 dígitos.';
    else if (!em) msg = 'El correo es obligatorio.';
    else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(em)) msg = 'El correo no tiene formato válido (ej: usuario@dominio.com).';
    if (msg) { e.preventDefault(); alert(msg); }
  });
}
