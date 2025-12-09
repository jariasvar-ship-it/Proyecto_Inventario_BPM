import os
from flask import Flask

def create_app():
    """
    Crea y configura la aplicación Flask.

    Configura las carpetas de templates y archivos estáticos, establece la
    clave secreta, asegura la existencia del directorio de datos y registra
    los blueprints de la aplicación.

    Returns
    -------
    Flask
        Instancia configurada de la aplicación Flask.
    """
    app = Flask(
        __name__,
        template_folder=os.path.join(os.path.dirname(__file__), "views", "templates"),
        static_folder=os.path.join(os.path.dirname(__file__), "views", "static")
    )
    app.secret_key = os.environ.get("FLASK_SECRET", "supersecretkey")
    data_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
    os.makedirs(data_root, exist_ok=True)
    try:
        from .controllers import register_blueprints
        register_blueprints(app)
    except Exception as e:
        print("Error registering blueprints:", e)

    @app.route("/")
    def root():
        """
        Renderiza la página principal de la aplicación.

        Returns
        -------
        str
            Plantilla `base.html` renderizada.
        """
        from flask import render_template
        return render_template("base.html")
    return app