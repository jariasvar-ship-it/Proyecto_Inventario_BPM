"""
Módulo principal de ejecución de la aplicación Flask.

Este archivo inicializa y ejecuta la aplicación utilizando la función
`create_app` definida en `src.app`.
"""

from src.app import create_app
app = create_app()
if __name__ == "__main__":
    app.run(debug=True)