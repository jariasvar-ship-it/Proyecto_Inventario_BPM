import json, os, datetime

class Historial:
    """
    Clase encargada de administrar y persistir un registro de operaciones
    realizadas por los usuarios sobre el inventario.

    El historial se almacena en un archivo JSON y cada operación incluye:
    - Usuario responsable
    - Acción realizada
    - Producto afectado
    - Cantidad
    - Marca de tiempo (UTC)

    Atributos:
        operaciones (list): Lista de operaciones registradas.
    """
    _folder = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "data", "historial"))
    _file = "historial.json"

    def __init__(self, operaciones=None):
        self.operaciones = operaciones or []  
    @classmethod
    def _db_path(cls):
        """
        Construye la ruta absoluta del archivo JSON donde se almacena el historial.

        Returns:
            str: Ruta absoluta del archivo JSON.
        """
        os.makedirs(cls._folder, exist_ok=True)
        return os.path.join(cls._folder, cls._file)

    @classmethod
    def cargar_json(cls):
        """
        Carga el historial desde el archivo JSON.  
        Si el archivo no existe, se crea un historial vacío.

        Returns:
            Historial: Instancia del historial cargada desde el archivo.
        """
        try:
            with open(cls._db_path(),"r",encoding="utf-8") as f:
                data = json.load(f)
        except FileNotFoundError:
            data = {"operaciones":[]}
        return Historial(data.get("operaciones",[]))

    def guardar_json(self):
        """
        Guarda la lista de operaciones en el archivo JSON correspondiente.

        Returns:
            None
        """
        with open(self._db_path(),"w",encoding="utf-8") as f:
            json.dump({"operaciones": self.operaciones}, f, indent=4, ensure_ascii=False)

    def agregar_operacion(self, usuario_id, accion, producto_id, cantidad):
        """
        Registra una nueva operación en el historial.

        Args:
            usuario_id (str): Identificador del usuario que realizó la acción.
            accion (str): Descripción de la operación realizada.
            producto_id (str): ID del producto involucrado.
            cantidad (int): Cantidad afectada en la operación.

        Returns:
            None
        """
        self.operaciones.append({
            "usuario": usuario_id,
            "accion": accion,
            "producto_id": producto_id,
            "cantidad": cantidad,
            "timestamp": datetime.datetime.utcnow().isoformat()
        })