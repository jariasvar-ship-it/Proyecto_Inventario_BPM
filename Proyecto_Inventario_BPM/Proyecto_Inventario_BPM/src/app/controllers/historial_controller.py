from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from ..models.historial import Historial

historial_bp = Blueprint('history', __name__, url_prefix='/historial')

@historial_bp.route('/')
def index():
    """
    Muestra el historial de operaciones.

    Si hay un usuario autenticado, filtra las operaciones para mostrar solo
    las asociadas a dicho usuario. Finalmente, renderiza la vista correspondiente.

    Returns
    -------
    str
        Renderización del template `historial/view.html` con las operaciones.
    """
    user_id = session.get('user_id')
    h = Historial.cargar_json()
    ops = h.operaciones
    if user_id:
        ops = [op for op in ops if op.get("usuario") == user_id]
    return render_template('historial/view.html', operaciones=ops)

@historial_bp.route('/add', methods=['GET', 'POST'])
def add():
    """
    Agrega una nueva operación al historial.

    - **GET:** Renderiza el formulario para agregar una operación.
    - **POST:** Obtiene los datos enviados, registra la operación en el archivo JSON
      y redirige a la vista del historial.

    Returns
    -------
    str or werkzeug.wrappers.Response
        - GET: Renderización del template `historial/add.html`.
        - POST: Redirección hacia `history.index` tras guardar la operación.
    """
    from ..models.historial import Historial
    if request.method == 'POST':
        usuario = request.form.get('usuario')
        accion = request.form.get('accion')
        producto_id = request.form.get('producto_id')
        cantidad = int(request.form.get('cantidad') or 0)
        h = Historial.cargar_json()
        h.agregar_operacion(usuario, accion, producto_id, cantidad)
        h.guardar_json()
        flash('Operación agregada al historial', 'success')
        return redirect(url_for('history.index'))
    return render_template('historial/add.html')