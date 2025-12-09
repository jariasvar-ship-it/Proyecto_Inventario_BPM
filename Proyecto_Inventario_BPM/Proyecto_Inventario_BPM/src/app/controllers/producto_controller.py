from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from ..models.producto import producto_factory, ProductoStore

producto_bp = Blueprint('product', __name__, url_prefix='/producto')

@producto_bp.route('/')
def index():
    """
    Lista todos los productos registrados.

    Obtiene todos los productos almacenados en `ProductoStore`
    y los envía al template para su visualización.

    Returns
    -------
    str
        Renderización del template `producto/list.html`.
    """
    prods = ProductoStore.get_all()
    return render_template('producto/list.html', productos=prods)

@producto_bp.route('/add', methods=['GET', 'POST'])
def add():
    """
    Crea un nuevo producto en el sistema.

    - **GET:** Muestra el formulario de creación.
    - **POST:** Procesa los datos enviados, crea el producto usando
      `producto_factory`, lo almacena en `ProductoStore` y muestra mensajes
      de estado según el resultado.

    Returns
    -------
    str or werkzeug.wrappers.Response
        - GET: Renderización del formulario `producto/add.html`.
        - POST: Redirección a `product.index` o `product.add` según el resultado.
    """
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        cantidad = int(request.form.get('cantidad') or 0)
        precio = float(request.form.get('precio') or 0.0)
        punto = int(request.form.get('punto') or 5)
        owner = session.get('user_id')
        try:
            tipo = request.form.get('tipo')
            owner = session.get('user_id')
            punto = int(request.form.get('punto') or 0)
            nuevo = producto_factory.create(tipo, nombre, cantidad, precio, owner, punto)
            ProductoStore.add(nuevo)
            flash('Producto creado', 'success')
            return redirect(url_for('product.index'))
        except Exception as e:
            flash(str(e), 'danger')
            return redirect(url_for('product.add'))
    return render_template('producto/add.html')

@producto_bp.route('/<id>/detail')
def detail(id):
    """
    Muestra el detalle de un producto específico.

    Busca el producto según su ID y muestra sus datos.
    Si no se encuentra, redirige con un mensaje de error.

    Parameters
    ----------
    id : str
        Identificador del producto a consultar.

    Returns
    -------
    str or werkzeug.wrappers.Response
        Renderización del template `producto/detail.html` o
        redirección en caso de error.
    """
    p = ProductoStore.find(id)
    if not p:
        flash('Producto no encontrado', 'danger')
        return redirect(url_for('product.index'))
    return render_template('producto/detail.html', producto=p)