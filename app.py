# =====================================================
#  PULSE CONTACTS — app.py
#  Framework: Flask  |  Base de datos: contactos.xlsx
#  Librería Excel: openpyxl
# =====================================================

from flask import (Flask, render_template, request,
                   redirect, url_for, session, jsonify)
import openpyxl
from openpyxl import Workbook
import os, re
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'pulse_contacts_secret_2026'

# ── Credenciales de acceso ──────────────────────────
USUARIO_ADMIN    = 'admin'
CONTRASENA_ADMIN = '1234'

# ── Ruta del Excel ──────────────────────────────────
EXCEL_PATH = os.path.join(os.path.dirname(__file__), 'contactos.xlsx')

COLORES = [
    'linear-gradient(135deg,#e87878,#8e2828)',
    'linear-gradient(135deg,#7898e0,#283878)',
    'linear-gradient(135deg,#78c0b8,#2a6860)',
    'linear-gradient(135deg,#c07880,#6a2030)',
    'linear-gradient(135deg,#a878e0,#482878)',
    'linear-gradient(135deg,#78e0a8,#286840)',
    'linear-gradient(135deg,#e0c878,#806828)',
]

# ─────────────────────────────────────────
#  UTILIDADES — Excel
# ─────────────────────────────────────────

def init_excel():
    """Crea el archivo Excel con encabezados si no existe."""
    if not os.path.exists(EXCEL_PATH):
        wb = Workbook()
        ws = wb.active
        ws.title = 'Contactos'
        ws.append(['Nombre', 'Apellido', 'Teléfono', 'Correo',
                   'Dirección', 'Categoría', 'Favorito'])
        # 5 contactos de prueba
        ws.append(['Maria',   'López',    '88001122', 'maria@email.com',   'San José',    'Familia', 'Sí'])
        ws.append(['Nate',    'Brown',    '88223344', 'nate@email.com',    'Heredia',     'Trabajo', 'No'])
        ws.append(['Sara',    'Lorenzo',  '88445566', 'sara@email.com',    'Alajuela',    'Amigos',  'No'])
        ws.append(['Frank',   'Sinatra',  '88667788', 'frank@email.com',   'Cartago',     'Otro',    'Sí'])
        ws.append(['Karen',   'Alpízar',  '88990011', 'karen@email.com',   'Liberia',     'Familia', 'Sí'])
        wb.save(EXCEL_PATH)


def leer_contactos():
    """Lee todos los contactos del Excel como lista de dicts."""
    init_excel()
    wb = openpyxl.load_workbook(EXCEL_PATH)
    ws = wb.active
    contactos = []
    for i, fila in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
        if fila[0]:
            contactos.append({
                'fila':      i,
                'nombre':    fila[0] or '',
                'apellido':  fila[1] or '',
                'telefono':  str(fila[2]) if fila[2] else '',
                'correo':    fila[3] or '',
                'direccion': fila[4] or '',
                'categoria': fila[5] or 'Otro',
                'favorito':  str(fila[6]).strip().lower() in ('sí','si','true','1','yes')
                             if fila[6] else False,
                'color':     COLORES[(i - 2) % len(COLORES)],
            })
    return contactos


def guardar_contacto(nombre, apellido, telefono, correo, direccion, categoria, favorito):
    """Agrega una nueva fila al Excel."""
    init_excel()
    wb = openpyxl.load_workbook(EXCEL_PATH)
    ws = wb.active
    fav_str = 'Sí' if favorito else 'No'
    ws.append([nombre, apellido, telefono, correo, direccion, categoria, fav_str])
    wb.save(EXCEL_PATH)


def actualizar_contacto(fila, nombre, apellido, telefono, correo, direccion, categoria, favorito):
    """Modifica una fila existente del Excel."""
    init_excel()
    wb = openpyxl.load_workbook(EXCEL_PATH)
    ws = wb.active
    fav_str = 'Sí' if favorito else 'No'
    ws.cell(fila, 1, nombre)
    ws.cell(fila, 2, apellido)
    ws.cell(fila, 3, telefono)
    ws.cell(fila, 4, correo)
    ws.cell(fila, 5, direccion)
    ws.cell(fila, 6, categoria)
    ws.cell(fila, 7, fav_str)
    wb.save(EXCEL_PATH)


def eliminar_contacto(fila):
    """Elimina una fila del Excel."""
    init_excel()
    wb = openpyxl.load_workbook(EXCEL_PATH)
    ws = wb.active
    ws.delete_rows(fila)
    wb.save(EXCEL_PATH)


def validar_telefono(tel):
    """El teléfono debe tener exactamente 8 dígitos."""
    return bool(re.fullmatch(r'\d{8}', tel.strip()))


def validar_correo(correo):
    """Formato básico de correo."""
    return bool(re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+', correo.strip()))


def login_requerido(fn):
    """Decorador: redirige al login si no hay sesión."""
    from functools import wraps
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not session.get('logged_in'):
            return redirect(url_for('login'))
        return fn(*args, **kwargs)
    return wrapper


# ─────────────────────────────────────────
#  RUTAS — Autenticación
# ─────────────────────────────────────────

@app.route('/')
def inicio():
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        usuario    = request.form.get('usuario', '').strip()
        contrasena = request.form.get('contrasena', '').strip()
        if usuario == USUARIO_ADMIN and contrasena == CONTRASENA_ADMIN:
            session['logged_in'] = True
            # Si no hay perfil guardado del registro, usar datos por defecto
            if not session.get('user_nombre'):
                session['user_nombre']   = 'Admin'
                session['user_correo']   = 'admin@pulsecontacts.com'
                session['user_inicial']  = 'A'
                session['user_color']    = 'linear-gradient(135deg,#8b2fc9,#6010a8)'
            return redirect(url_for('principal'))
        error = 'Usuario o contraseña incorrectos.'
    return render_template('index.html', error=error)


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


# ─────────────────────────────────────────
#  RUTAS — Páginas principales
# ─────────────────────────────────────────


@app.route('/registro', methods=['GET', 'POST'])
def registro():
    """
    Pantalla de registro.
    Las credenciales están fijas en el código (admin/1234).
    Esta vista informa al usuario cómo acceder.
    """
    mensaje = None
    tipo    = ''
    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        correo = request.form.get('correo', '').strip()
        if not nombre or not correo:
            mensaje = 'Por favor completa todos los campos.'
            tipo    = 'error'
        elif not validar_correo(correo):
            mensaje = 'El correo no tiene un formato válido.'
            tipo    = 'error'
        else:
            # Guardar perfil del usuario en sesión para mostrarlo en el topbar
            colores = [
                'linear-gradient(135deg,#e87878,#8e2828)',
                'linear-gradient(135deg,#7898e0,#283878)',
                'linear-gradient(135deg,#8b2fc9,#6010a8)',
                'linear-gradient(135deg,#c878a8,#682848)',
                'linear-gradient(135deg,#78c0b8,#2a6860)',
            ]
            import hashlib
            idx = int(hashlib.md5(correo.encode()).hexdigest(), 16) % len(colores)
            session['user_nombre']  = nombre
            session['user_correo']  = correo
            session['user_inicial'] = nombre[0].upper()
            session['user_color']   = colores[idx]
            mensaje = f'¡Hola {nombre}! Registro exitoso. Inicia sesión con usuario: admin / contraseña: 1234'
            tipo    = 'success'
    return render_template('registro.html', mensaje=mensaje, tipo=tipo)


@app.route('/principal')
@login_requerido
def principal():
    contactos  = leer_contactos()
    total      = len(contactos)
    favoritos  = sum(1 for c in contactos if c['favorito'])
    recientes  = contactos[-4:][::-1]
    return render_template('principal.html',
                           total=total, favoritos=favoritos,
                           recientes=recientes)


@app.route('/agregar', methods=['GET', 'POST'])
@login_requerido
def agregar():
    errores = {}
    datos   = {}

    if request.method == 'POST':
        nombre    = request.form.get('nombre',    '').strip()
        apellido  = request.form.get('apellido',  '').strip()
        telefono  = request.form.get('telefono',  '').strip()
        correo    = request.form.get('correo',    '').strip()
        direccion = request.form.get('direccion', '').strip()
        categoria = request.form.get('categoria', 'Otro').strip()
        favorito  = request.form.get('favorito') == 'on'

        datos = dict(nombre=nombre, apellido=apellido, telefono=telefono,
                     correo=correo, direccion=direccion, categoria=categoria,
                     favorito=favorito)

        # Validaciones back-end
        if not nombre:
            errores['nombre'] = 'El nombre es obligatorio.'
        if not telefono:
            errores['telefono'] = 'El teléfono es obligatorio.'
        elif not validar_telefono(telefono):
            errores['telefono'] = 'El teléfono debe tener exactamente 8 dígitos.'
        if not correo:
            errores['correo'] = 'El correo es obligatorio.'
        elif not validar_correo(correo):
            errores['correo'] = 'El correo no tiene un formato válido.'

        if not errores:
            guardar_contacto(nombre, apellido, telefono, correo,
                             direccion, categoria, favorito)
            return redirect(url_for('principal'))

    return render_template('agregar.html', errores=errores, datos=datos)


@app.route('/buscar')
@login_requerido
def buscar():
    query     = request.args.get('q', '').strip()
    ordenar   = request.args.get('ordenar', '')
    contactos = leer_contactos()

    if query:
        q = query.lower()
        contactos = [c for c in contactos
                     if q in c['nombre'].lower()
                     or q in c['apellido'].lower()
                     or q in (c['nombre'] + ' ' + c['apellido']).lower()]

    if ordenar == 'az':
        contactos = sorted(contactos, key=lambda c: c['nombre'].lower())

    return render_template('buscar.html', contactos=contactos,
                           query=query, ordenar=ordenar)


@app.route('/contactos')
@login_requerido
def contactos():
    ordenar    = request.args.get('ordenar', '')
    lista      = leer_contactos()
    if ordenar == 'az':
        lista = sorted(lista, key=lambda c: c['nombre'].lower())
    return render_template('contactos.html', contactos=lista, ordenar=ordenar)


@app.route('/contacto/<int:fila>')
@login_requerido
def ver_contacto(fila):
    """Pantalla de detalle de un contacto (más información)."""
    lista = leer_contactos()
    c = next((x for x in lista if x['fila'] == fila), None)
    if not c:
        return redirect(url_for('contactos'))
    return render_template('detalle.html', c=c)


@app.route('/editar/<int:fila>', methods=['GET', 'POST'])
@login_requerido
def editar(fila):
    lista = leer_contactos()
    c = next((x for x in lista if x['fila'] == fila), None)
    if not c:
        return redirect(url_for('contactos'))

    errores = {}

    if request.method == 'POST':
        nombre    = request.form.get('nombre',    '').strip()
        apellido  = request.form.get('apellido',  '').strip()
        telefono  = request.form.get('telefono',  '').strip()
        correo    = request.form.get('correo',    '').strip()
        direccion = request.form.get('direccion', '').strip()
        categoria = request.form.get('categoria', 'Otro').strip()
        favorito  = request.form.get('favorito') == 'on'

        if not nombre:
            errores['nombre'] = 'El nombre es obligatorio.'
        if not telefono:
            errores['telefono'] = 'El teléfono es obligatorio.'
        elif not validar_telefono(telefono):
            errores['telefono'] = 'El teléfono debe tener exactamente 8 dígitos.'
        if not correo:
            errores['correo'] = 'El correo es obligatorio.'
        elif not validar_correo(correo):
            errores['correo'] = 'El correo no tiene un formato válido.'

        if not errores:
            actualizar_contacto(fila, nombre, apellido, telefono,
                                correo, direccion, categoria, favorito)
            return redirect(url_for('contactos'))

        c.update(nombre=nombre, apellido=apellido, telefono=telefono,
                 correo=correo, direccion=direccion, categoria=categoria,
                 favorito=favorito)

    return render_template('editar.html', c=c, errores=errores)


@app.route('/eliminar/<int:fila>', methods=['POST'])
@login_requerido
def eliminar(fila):
    eliminar_contacto(fila)
    return redirect(url_for('contactos'))


@app.route('/perfil', methods=['GET', 'POST'])
@login_requerido
def perfil():
    """Pantalla de perfil del usuario logueado."""
    mensaje = None
    tipo    = ''

    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        correo = request.form.get('correo', '').strip()

        if not nombre:
            mensaje = 'El nombre no puede estar vacío.'
            tipo    = 'error'
        elif not validar_correo(correo):
            mensaje = 'El correo no tiene un formato válido.'
            tipo    = 'error'
        else:
            colores = [
                'linear-gradient(135deg,#e87878,#8e2828)',
                'linear-gradient(135deg,#7898e0,#283878)',
                'linear-gradient(135deg,#8b2fc9,#6010a8)',
                'linear-gradient(135deg,#c878a8,#682848)',
                'linear-gradient(135deg,#78c0b8,#2a6860)',
            ]
            import hashlib
            idx = int(hashlib.md5(correo.encode()).hexdigest(), 16) % len(colores)
            session['user_nombre']  = nombre
            session['user_correo']  = correo
            session['user_inicial'] = nombre[0].upper()
            session['user_color']   = colores[idx]
            mensaje = '¡Perfil actualizado correctamente!'
            tipo    = 'success'

    # Pasar stats de contactos al perfil
    lista     = leer_contactos()
    session['total_contactos'] = len(lista)
    session['total_favoritos'] = sum(1 for c in lista if c['favorito'])
    return render_template('perfil.html', mensaje=mensaje, tipo=tipo)


@app.route('/reportes')
@login_requerido
def reportes():
    lista     = leer_contactos()
    total     = len(lista)
    favoritos = sum(1 for c in lista if c['favorito'])
    resto     = total - favoritos
    fav_pct   = round(favoritos / total * 100) if total else 0
    rest_pct  = 100 - fav_pct

    meses_nombres = ['Ene','Feb','Mar','Abr','May','Jun',
                     'Jul','Ago','Sep','Oct','Nov','Dic']
    por_mes_data = []
    acumulado = 0
    for i, mes in enumerate(meses_nombres[:6]):
        acumulado += max(1, total // 6) if i < 5 else (total - acumulado)
        por_mes_data.append({'mes': mes, 'cantidad': min(acumulado, total)})

    # Categorías
    cats = {}
    for c in lista:
        cat = c.get('categoria', 'Otro')
        cats[cat] = cats.get(cat, 0) + 1

    return render_template('reportes.html',
                           total=total, favoritos=favoritos,
                           resto=resto, fav_pct=fav_pct,
                           rest_pct=rest_pct, por_mes=por_mes_data,
                           categorias=cats)


# ─────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────
if __name__ == '__main__':
    init_excel()
    app.run(debug=True)
