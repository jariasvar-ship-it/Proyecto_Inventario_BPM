from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from ..models.usuario import Usuario

usuario_bp = Blueprint('user', __name__, url_prefix='/usuario')

@usuario_bp.route('/')
def index():
    """
    Muestra la lista completa de usuarios registrados en el sistema.

    Returns:
        str: Render del template 'usuario/list.html' con la lista de usuarios.
    """
    usuarios = Usuario.all()
    return render_template('usuario/list.html', usuarios=usuarios)


@usuario_bp.route('/registro', methods=['GET','POST'])
def registro():
    """
    Maneja el registro de un nuevo usuario.

    GET:
        Renderiza el formulario de registro.
    POST:
        Procesa los datos del formulario, intenta registrar el usuario
        y redirige al login si es exitoso.

    Returns:
        str | Response: Plantilla de registro o redirección al login.
    """
    if request.method == 'POST':
        ID = request.form.get('ID')
        nombre = request.form.get('nombre')
        correo = request.form.get('correo')
        contraseña = request.form.get('contraseña')
        try:
            u = Usuario.register(ID, nombre, correo, contraseña)
            flash('Usuario registrado', 'success')
            return redirect(url_for('user.login'))
        except Exception as e:
            flash(str(e), 'danger')
    return render_template('usuario/registro.html')


@usuario_bp.route('/login', methods=['GET','POST'])
def login():
    """
    Autentica al usuario en el sistema.

    GET:
        Muestra el formulario de login.
    POST:
        Verifica credenciales. Si son correctas, almacena la sesión del usuario
        y redirige al listado de productos.

    Returns:
        str | Response: Plantilla de login o redirección a otro blueprint.
    """
    if request.method == 'POST':
        ID = request.form.get('ID')
        contraseña = request.form.get('contraseña')
        u = Usuario.authenticate(ID, contraseña)
        if u:
            session['user_id'] = u.ID
            session['user_nombre'] = u.nombre
            flash('Login correcto','success')
            return redirect(url_for('product.index'))
        flash('Credenciales inválidas','danger')
    return render_template('usuario/login.html')


@usuario_bp.route('/logout')
def logout():
    """
    Cierra la sesión del usuario actualmente autenticado.

    Returns:
        Response: Redirección al login con un mensaje de cierre de sesión.
    """
    session.clear()
    flash('Sesión cerrada','success')
    return redirect(url_for('user.login'))