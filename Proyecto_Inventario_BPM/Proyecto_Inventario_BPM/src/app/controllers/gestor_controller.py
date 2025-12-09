from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from ..models.inventario import InventarioUsuario
from ..models.producto import ProductoStore, producto_factory
from ..models.historial import Historial

gestor_bp = Blueprint('manager', __name__, url_prefix='/gestor')

@gestor_bp.route('/')
def index():
    """
    Renderiza el panel principal del gestor para el usuario autenticado.

    Obtiene el inventario del usuario, la lista de productos disponibles y
    el historial de operaciones, y los envía al template del panel.

    Returns
    -------
    str
        Renderización del template `gestor/panel.html`.
    """
    user_id = session.get('user_id')
    if not user_id:
        flash('Debe iniciar sesión para acceder al gestor', 'danger')
        return redirect(url_for('user.login'))
    inv = InventarioUsuario.cargar_usuario(user_id)
    productos = ProductoStore.get_all()
    historial = Historial.cargar_json()
    return render_template('gestor/panel.html',productos=productos,items=inv.items,historial=historial.operaciones)

@gestor_bp.route('/recibir', methods=['POST'])
def recibir():
    """
    Registra la entrada de productos al inventario del usuario actual.

    Obtiene los datos enviados por formulario, agrega la cantidad recibida,
    y notifica el resultado al usuario mediante mensajes flash.

    Returns
    -------
    werkzeug.wrappers.Response
        Redirección a `manager.index`.
    """
    user_id = session.get('user_id')
    if not user_id:
        flash('Debe iniciar sesión', 'danger')
        return redirect(url_for('user.login'))
    producto_id = request.form.get('producto')
    cantidad = int(request.form.get('cantidad') or 0)
    inv = InventarioUsuario.cargar_usuario(user_id)
    try:
        inv.agregar_producto(producto_id, cantidad)
        flash('Producto recibido en inventario', 'success')
    except Exception as e:
        flash(str(e), 'danger')
    return redirect(url_for('manager.index'))

@gestor_bp.route('/despachar', methods=['POST'])
def despachar():
    """
    Registra la salida (despacho) de productos del inventario del usuario.

    Obtiene la información enviada por formulario, intenta retirar la
    cantidad indicada y reporta el resultado al usuario mediante mensajes flash.

    Returns
    -------
    werkzeug.wrappers.Response
        Redirección a `manager.index`.
    """
    user_id = session.get('user_id')
    if not user_id:
        flash('Debe iniciar sesión', 'danger')
        return redirect(url_for('user.login'))
    producto_id = request.form.get('producto')
    cantidad = int(request.form.get('cantidad') or 0)
    inv = InventarioUsuario.cargar_usuario(user_id)
    try:
        inv.retirar_producto(producto_id, cantidad)
        flash('Producto despachado del inventario', 'success')
    except Exception as e:
        flash(str(e), 'danger')
    return redirect(url_for('manager.index'))

@gestor_bp.route('/register', methods=['GET', 'POST'])
def register():
    """
    Permite registrar manualmente un movimiento de entrada o salida en el inventario.

    - **GET:** Muestra el formulario para registrar un movimiento.
    - **POST:** Procesa los datos ingresados y ejecuta la acción solicitada.

    Returns
    -------
    str or werkzeug.wrappers.Response
        - GET: Renderización del template `gestor/register.html`.
        - POST: Redirección a `manager.index`.
    """
    user_id = session.get('user_id')
    if not user_id:
        flash('Debe iniciar sesión', 'danger')
        return redirect(url_for('user.login'))

    if request.method == 'POST':
        producto_id = request.form.get('producto')
        accion = request.form.get('accion')
        cantidad = int(request.form.get('cantidad') or 0)
        inv = InventarioUsuario.cargar_usuario(user_id)
        try:
            if accion == 'entrada':
                inv.agregar_producto(producto_id, cantidad)
            else:
                inv.retirar_producto(producto_id, cantidad)
            flash('Movimiento registrado', 'success')
        except Exception as e:
            flash(str(e), 'danger')
        return redirect(url_for('manager.index'))
    productos = ProductoStore.get_all()
    return render_template('gestor/register.html', productos=productos)