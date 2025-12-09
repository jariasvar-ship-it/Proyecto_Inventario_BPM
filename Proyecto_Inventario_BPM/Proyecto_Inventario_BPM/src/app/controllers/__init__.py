from .usuario_controller import usuario_bp
from .producto_controller import producto_bp
from .inventario_controller import inventario_bp
from .historial_controller import historial_bp
from .gestor_controller import gestor_bp

def register_blueprints(app):
    """
    Registra los blueprints principales de la aplicación.

    Añade a la instancia de Flask los blueprints correspondientes a los módulos
    de usuario, producto, inventario, historial y gestor.

    Parameters
    ----------
    app : Flask
        Instancia de la aplicación Flask donde se registrarán los blueprints.
    """
    app.register_blueprint(usuario_bp)
    app.register_blueprint(producto_bp)
    app.register_blueprint(inventario_bp)
    app.register_blueprint(historial_bp)
    app.register_blueprint(gestor_bp)

