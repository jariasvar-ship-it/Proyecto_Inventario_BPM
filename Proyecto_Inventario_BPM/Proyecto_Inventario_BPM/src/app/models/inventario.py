import json, os, datetime
from typing import List
from .producto import ProductoStore
from .historial import Historial

class Strategy:
    """
    Clase base para estrategias de filtrado de productos.
    """
    def filter(self, productos):
        """
        Método abstracto que define la operación de filtrado.

        Parameters
        ----------
        productos : list
            Lista de productos a filtrar.

        Returns
        -------
        list
            Lista filtrada de productos.

        Raises
        ------
        NotImplementedError
            Si no es implementado en la subclase.
        """
        raise NotImplementedError

class StrategyAll(Strategy):
    """
    Estrategia que retorna todos los productos sin filtrar.
    """
    def filter(self, productos):
        """
        Retorna la lista completa sin aplicar filtros.

        Parameters
        ----------
        productos : list
            Lista de productos.

        Returns
        -------
        list
            Los mismos productos recibidos.
        """
        return productos

class StrategyByUser(Strategy):
    """
    Estrategia que filtra los productos por ID del usuario propietario.

    Parameters
    ----------
    usuario_id : str
        ID del usuario para filtrar productos.
    """
    def __init__(self, usuario_id):
        self.usuario_id = usuario_id
    def filter(self, productos):
        """
        Filtra los productos por el usuario propietario.

        Parameters
        ----------
        productos : list
            Lista completa de productos.

        Returns
        -------
        list
            Productos cuyo campo 'owner' coincida con el usuario.
        """
        return [p for p in productos if p.get('owner') == self.usuario_id]

class InventarioUsuario:
    """
    Representa el inventario asociado a un usuario específico.

    Cada usuario tiene un archivo JSON independiente donde se almacenan
    sus productos, cantidades y capacidad máxima del inventario.

    Ruta: `src/data/inventario/<user_id>.json`

    Parameters
    ----------
    usuario_id : str
        Identificador del usuario.
    items : list, optional
        Lista de productos almacenados (dicts con producto_id, cantidad, timestamp).
    capacidad : int, optional
        Capacidad máxima del inventario (por defecto, 50).
    """
    _folder = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "data", "inventario"))

    def __init__(self, usuario_id, items=None, capacidad=None):
        self.usuario_id = usuario_id
        self.items = items or []
        self.capacidad = capacidad if capacidad is not None else 50

    @classmethod
    def _path_for_user(cls, usuario_id):
        """
        Construye la ruta del archivo JSON correspondiente al usuario.

        Parameters
        ----------
        usuario_id : str
            ID del usuario.

        Returns
        -------
        str
            Ruta absoluta del archivo JSON del usuario.
        """
        os.makedirs(cls._folder, exist_ok=True)
        safe = str(usuario_id)
        return os.path.join(cls._folder, f"{safe}.json")

    @classmethod
    def cargar_usuario(cls, usuario_id):
        """
        Carga el inventario del usuario desde su archivo JSON.
        Si no existe, crea uno nuevo con valores por defecto.

        Parameters
        ----------
        usuario_id : str
            Identificador del usuario.

        Returns
        -------
        InventarioUsuario
            Instancia cargada o inicializada del inventario.
        """
        path = cls._path_for_user(usuario_id)
        if not os.path.exists(path):
            inv = InventarioUsuario(usuario_id)
            inv.save()
            return inv
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        capacidad = data.get("capacidad")
        if capacidad is None:
            capacidad = 50
        inv = InventarioUsuario(usuario_id, data.get("items",[]), capacidad)
        if data.get("capacidad") is None:
            inv.save()
        return inv

    def save(self):
        """
        Guarda el inventario actual en su archivo JSON.

        Returns
        -------
        None
        """
        path = self._path_for_user(self.usuario_id)
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"items": self.items, "capacidad": self.capacidad}, f, indent=4, ensure_ascii=False)

    def agregar_producto(self, producto_id: str, cantidad: int):
        """
        Agrega una cantidad de un producto al inventario del usuario.

        Registra automáticamente la operación en el historial global.

        Parameters
        ----------
        producto_id : str
            ID del producto a agregar.
        cantidad : int
            Cantidad a aumentar.

        Raises
        ------
        ValueError
            Si la cantidad es inválida o supera la capacidad.
        """
        if cantidad <= 0:
            raise ValueError("Cantidad inválida")
        usados = sum([i.get("cantidad",0) for i in self.items])
        if usados + cantidad > self.capacidad:
            raise ValueError("Capacidad excedida para el usuario")
        for it in self.items:
            if it.get("producto_id") == producto_id:
                it["cantidad"] += cantidad
                it["timestamp"] = datetime.datetime.utcnow().isoformat()
                self.save()
                h = Historial.cargar_json()
                h.agregar_operacion(self.usuario_id, "entrada", producto_id, cantidad)
                h.guardar_json()
                return
        prod = ProductoStore.find(producto_id)
        if not prod:
            raise ValueError("Producto no existe")
        item = {"producto_id": producto_id, "cantidad": cantidad, "timestamp": datetime.datetime.utcnow().isoformat()}
        self.items.append(item)
        self.save()
        h = Historial.cargar_json()
        h.agregar_operacion(self.usuario_id, "entrada", producto_id, cantidad)
        h.guardar_json()

    def retirar_producto(self, producto_id: str, cantidad: int):
        """
        Retira una cantidad específica de un producto del inventario.

        Registra automáticamente la operación en el historial global.

        Parameters
        ----------
        producto_id : str
            ID del producto a retirar.
        cantidad : int
            Cantidad a restar.

        Raises
        ------
        ValueError
            Si la cantidad es inválida o no hay suficiente cantidad.
        """
        if cantidad <= 0:
            raise ValueError("Cantidad inválida")
        for it in list(self.items):
            if it.get("producto_id") == producto_id:
                if cantidad > it.get("cantidad",0):
                    raise ValueError("No hay suficiente cantidad en inventario del usuario")
                it["cantidad"] -= cantidad
                it["timestamp"] = datetime.datetime.utcnow().isoformat()
                if it["cantidad"] == 0:
                    self.items.remove(it)
                self.save()
                h = Historial.cargar_json()
                h.agregar_operacion(self.usuario_id, "salida", producto_id, cantidad)
                h.guardar_json()
                return
        raise ValueError("Producto no encontrado en inventario del usuario")

    def set_capacidad(self, capacidad: int):
        """
        Actualiza la capacidad máxima del inventario del usuario.

        Parameters
        ----------
        capacidad : int
            Nueva capacidad entre 1 y 100.

        Raises
        ------
        ValueError
            Si la capacidad está fuera del rango válido.
        """
        if capacidad < 1 or capacidad > 100:
            raise ValueError("Capacidad inválida (debe ser entre 1 y 100)")
        self.capacidad = capacidad
        self.save()

    def espacio_disponible(self):
        """
        Calcula el espacio restante disponible en el inventario.

        Returns
        -------
        int
            Cantidad de espacio aún libre.
        """
        usados = sum([i.get("cantidad",0) for i in self.items])
        return max(0, self.capacidad - usados)

    def productos_con_detalle(self):
        """
        Retorna la lista de productos del inventario incluyendo los
        detalles del ProductoStore.

        Returns
        -------
        list of dict
            Lista de productos con información completa.
        """
        resultados = []
        for it in self.items:
            prod = ProductoStore.find(it.get("producto_id"))
            if not prod:
                continue
            p = prod.copy()
            p["cantidad"] = it.get("cantidad",0)
            resultados.append(p)
        return resultados
