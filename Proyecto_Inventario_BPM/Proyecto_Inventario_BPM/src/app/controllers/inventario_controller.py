from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from ..models.inventario import InventarioUsuario
from ..models.producto import ProductoStore

inventario_bp = Blueprint('inventory', __name__, url_prefix='/inventario')

@inventario_bp.route('/')
def index():
    """
    Muestra el inventario del usuario autenticado.

    Obtiene los productos del inventario, el catálogo general,
    la capacidad máxima y el espacio disponible, para luego renderizar
    la vista correspondiente.

    Returns
    -------
    str
        Renderización del template `inventario/list.html`.
    """
    user_id = session.get('user_id')
    if not user_id:
        flash('Debe iniciar sesión para ver su inventario', 'danger')
        return redirect(url_for('user.login'))
    inv = InventarioUsuario.cargar_usuario(user_id)
    productos = inv.productos_con_detalle()
    catalogo = ProductoStore.get_all()
    capacidad = inv.capacidad
    espacio = inv.espacio_disponible()
    return render_template('inventario/list.html',productos=productos,inventario=inv,catalogo=catalogo,capacidad=capacidad,espacio_disponible=espacio)

@inventario_bp.route('/agregar', methods=['POST'])
def agregar():
    """
    Agrega productos al inventario del usuario autenticado.

    Obtiene los valores enviados por formulario, intenta agregar el producto,
    y muestra mensajes de estado según el resultado.

    Returns
    -------
    werkzeug.wrappers.Response
        Redirección hacia `inventory.index`.
    """
    user_id = session.get('user_id')
    if not user_id:
        flash('Debe iniciar sesión para agregar productos', 'danger')
        return redirect(url_for('user.login'))
    producto_id = request.form.get('producto_id')
    cantidad = int(request.form.get('cantidad') or 0)
    inv = InventarioUsuario.cargar_usuario(user_id)
    try:
        inv.agregar_producto(producto_id, cantidad)
        flash('Producto agregado al inventario', 'success')
    except Exception as e:
        flash(str(e), 'danger')
    return redirect(url_for('inventory.index'))

@inventario_bp.route('/retirar', methods=['POST'])
def retirar():
    """
    Retira productos del inventario del usuario autenticado.

    Obtiene los valores del formulario y realiza la operación,
    mostrando mensajes de error o éxito según corresponda.

    Returns
    -------
    werkzeug.wrappers.Response
        Redirección hacia `inventory.index`.
    """
    user_id = session.get('user_id')
    if not user_id:
        flash('Debe iniciar sesión para retirar productos', 'danger')
        return redirect(url_for('user.login'))
    producto_id = request.form.get('producto_id')
    cantidad = int(request.form.get('cantidad') or 0)
    inv = InventarioUsuario.cargar_usuario(user_id)
    try:
        inv.retirar_producto(producto_id, cantidad)
        flash('Producto retirado del inventario', 'success')
    except Exception as e:
        flash(str(e), 'danger')
    return redirect(url_for('inventory.index'))

@inventario_bp.route('/espacio', methods=['GET', 'POST'])
def espacio():
    """
    Permite consultar y modificar la capacidad del inventario del usuario.

    - **GET:** Muestra la capacidad actual.
    - **POST:** Actualiza la capacidad con el valor proporcionado.

    Returns
    -------
    str or werkzeug.wrappers.Response
        - GET: Renderización del template `inventario/espacio.html`.
        - POST: Redirección hacia `inventory.index`.
    """
    user_id = session.get('user_id')
    if not user_id:
        flash('Debe iniciar sesión', 'danger')
        return redirect(url_for('user.login'))
    inv = InventarioUsuario.cargar_usuario(user_id)
    if request.method == 'POST':
        cap = int(request.form.get('capacidad') or 0)
        try:
            inv.set_capacidad(cap)
            flash('Capacidad actualizada', 'success')
        except Exception as e:
            flash(str(e), 'danger')
        return redirect(url_for('inventory.index'))
    return render_template('inventario/espacio.html', inventario=inv)