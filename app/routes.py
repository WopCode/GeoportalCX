import hmac
import uuid
from functools import wraps
from pathlib import Path
from urllib.parse import urlparse

from flask import (Blueprint, abort, current_app, flash, redirect,
                   render_template, request, session, url_for)
from werkzeug.utils import secure_filename

from . import repository

bp = Blueprint('main', __name__)


def login_required(vista):
    @wraps(vista)
    def envoltura(*args, **kwargs):
        if not session.get('admin'):
            return redirect(url_for('main.login', next=request.path))
        return vista(*args, **kwargs)
    return envoltura


def _destino_seguro(destino):
    """Solo rutas internas, para evitar redirecciones abiertas."""
    if destino and destino.startswith('/') and not urlparse(destino).netloc and not destino.startswith('//'):
        return destino
    return url_for('main.image')


def _lugares_con_imagenes():
    lugares = repository.listar_lugares()
    por_etiqueta = {}
    for img in repository.listar_imagenes():
        por_etiqueta.setdefault(img['ciudad'], []).append({
            'id': img['id'],
            'titulo': img['titulo'],
            'src': url_for('static', filename=img['image']),
            'url': url_for('main.viewPanel', id=img['id']),
        })
    for lugar in lugares:
        lugar['imagenes'] = por_etiqueta.get(lugar['etiqueta'], [])
    return lugares


@bp.route('/')
def home():
    return render_template('content.html',
                           image=repository.listar_imagenes(),
                           lugares=_lugares_con_imagenes())


@bp.route('/contact')
def contact():
    return render_template('contact.html', image=repository.listar_imagenes())


@bp.route('/image')
def image():
    departamento = request.args.get('departamento', '').strip() or None
    return render_template('image.html',
                           image=repository.listar_imagenes(departamento),
                           departamentos=repository.listar_departamentos(),
                           departamento=departamento)


@bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        esperado = current_app.config['ADMIN_PASSWORD']
        if esperado and hmac.compare_digest(request.form.get('password', ''), esperado):
            session['admin'] = True
            return redirect(_destino_seguro(request.args.get('next')))
        flash('Contraseña incorrecta o ADMIN_PASSWORD sin configurar.', 'danger')
    return render_template('login.html')


@bp.route('/logout', methods=['POST'])
def logout():
    session.pop('admin', None)
    return redirect(url_for('main.home'))


@bp.route('/addimage')
@login_required
def addimage():
    return render_template('add.html', lugares=repository.listar_lugares())


@bp.route('/add', methods=['POST'])
@login_required
def add():
    titulo = request.form.get('titulo', '').strip()
    ciudad = request.form.get('ciudad', '').strip()
    descripcion = request.form.get('descripcion', '').strip()
    archivo = request.files.get('image')

    etiquetas = {lugar['etiqueta'] for lugar in repository.listar_lugares()}
    errores = []
    if not titulo:
        errores.append('El título es obligatorio.')
    if ciudad not in etiquetas:
        errores.append('Elige un lugar de la lista.')
    if not descripcion:
        errores.append('La descripción es obligatoria.')
    if not archivo or not archivo.filename:
        errores.append('Selecciona una imagen.')
    else:
        extension = Path(secure_filename(archivo.filename)).suffix.lower().lstrip('.')
        if extension not in current_app.config['EXTENSIONES_PERMITIDAS']:
            errores.append('Formato no permitido (usa png, jpg, jpeg, webp o gif).')

    if errores:
        for error in errores:
            flash(error, 'danger')
        return render_template('add.html', lugares=repository.listar_lugares(),
                               form=request.form), 400

    nombre = f'{uuid.uuid4().hex}.{extension}'
    archivo.save(Path(current_app.config['UPLOAD_FOLDER']) / nombre)
    repository.insertar_imagen(titulo, ciudad, f'uploads/{nombre}', descripcion)
    flash('Imagen guardada.', 'success')
    return redirect(url_for('main.image'))


@bp.route('/viewPanel/<int:id>')
def viewPanel(id):
    imagen = repository.obtener_imagen(id)
    if imagen is None:
        abort(404)
    return render_template('vieww.html', image=imagen)


@bp.app_errorhandler(413)
def demasiado_grande(_):
    flash('La imagen supera el máximo de 5 MB.', 'danger')
    return redirect(url_for('main.addimage'))
