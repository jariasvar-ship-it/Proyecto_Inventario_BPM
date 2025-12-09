import json, os
from .inventario import Inventario, InventarioUsuario
from .historial_helpers import Operacion, HistorialOperaciones

class GestorInventario:
    """
    Clase principal encargada de coordinar la administración del inventario, 
    el proveedor y el historial de operaciones.

    Esta clase permite:
    - Mantener información del último movimiento realizado.
    - Activar o desactivar un modo automático de gestión.
    - Guardar y cargar datos del gestor en formato JSON.

    Atributos:
        inventario (Inventario): Instancia del inventario principal.
        proveedor (object): Proveedor asociado (opcional).
        historial (HistorialOperaciones): Registro de operaciones.
        _ultimo_movimiento (int): ID o contador del último movimiento registrado.
        _modo_automatico (bool): Estado del modo automático.
    """

    _folder = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "data", "gestor_inventario"))
    _file = "gestor.json"

    def __init__(self, inventario: Inventario, proveedor=None, historial=None):
        """
        Inicializa un gestor de inventario con sus componentes principales.

        Args:
            inventario (Inventario): Objeto de inventario a administrar.
            proveedor (object, optional): Proveedor asociado al sistema.
            historial (HistorialOperaciones, optional): Historial de operaciones.
        """
        self.inventario = inventario
        self.proveedor = proveedor
        self.historial = historial or HistorialOperaciones()
        self._ultimo_movimiento = 0
        self._modo_automatico = False

    def __repr__(self):
        """
        Representación legible del estado interno del gestor.

        Returns:
            str: Representación del objeto con datos relevantes.
        """
        return f"GestorInventario(ultimo_mov={self._ultimo_movimiento}, modo_auto={self._modo_automatico})"

    def to_dict(self):
        """
        Convierte los datos del gestor a un diccionario serializable.

        Returns:
            dict: Datos mínimos guardables del gestor.
        """
        return {
            "ultimo_movimiento": self._ultimo_movimiento,
            "modo_automatico": self._modo_automatico
        }

    @classmethod
    def _db_path(cls):
        """
        Construye y asegura la ruta donde se guarda el archivo JSON del gestor.

        Returns:
            str: Ruta absoluta del archivo JSON.
        """
        os.makedirs(cls._folder, exist_ok=True)
        return os.path.join(cls._folder, cls._file)

    def guardar_json(self, ruta: str = None):
        """
        Guarda los datos del gestor en un archivo JSON.

        Args:
            ruta (str, optional): Ruta de guardado personalizada.
                Si no se especifica, se utiliza la ruta por defecto.

        Returns:
            None
        """
        ruta = ruta or self._db_path()
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, indent=4, ensure_ascii=False)

    @classmethod
    def cargar_json(cls, ruta: str = None, inventario=None, proveedor=None, historial=None):
        """
        Carga el gestor desde un archivo JSON, o crea uno nuevo si no existe.

        Args:
            ruta (str, optional): Ruta del archivo a cargar.
            inventario (Inventario, optional): Inventario inicial en caso de creación.
            proveedor (object, optional): Proveedor asociado.
            historial (HistorialOperaciones, optional): Historial existente.

        Returns:
            GestorInventario: Instancia completamente inicializada.
        """
        path = ruta or cls._db_path()
        if not os.path.exists(path):
            return cls(inventario or Inventario(), proveedor, historial)

        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        gestor = cls(inventario or Inventario(), proveedor, historial)
        gestor._ultimo_movimiento = data.get("ultimo_movimiento", 0)
        gestor._modo_automatico = data.get("modo_automatico", False)
        return gestor