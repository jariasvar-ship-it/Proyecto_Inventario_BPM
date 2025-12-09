import json, os, uuid
from typing import List

class ProductoBase:
    """
    Representa un producto base.

    Parameters
    ----------
    nombre : str
        Nombre del producto.
    cantidad : int
        Cantidad disponible del producto.
    precio : float
        Precio unitario del producto.
    tipo : str
        Tipo de producto (por ejemplo, 'fisico' o 'digital').
    owner : str, optional
        ID del usuario propietario del producto.
    punto : int, optional
        Punto de reorden o valor adicional asociado al producto.
    """
    def __init__(self, nombre, cantidad, precio, tipo, owner=None, punto=None):
        self.id = str(uuid.uuid4())
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio
        self.tipo = tipo
        self.owner = owner
        self.punto = punto

    def to_dict(self):
        """
        Convierte el producto en un diccionario.

        Returns
        -------
        dict
            Representación del producto en formato diccionario.
        """
        return {
            "id": self.id,
            "nombre": self.nombre,
            "cantidad": self.cantidad,
            "precio": self.precio,
            "tipo": self.tipo,
            "owner": self.owner,
            "punto": self.punto
        }

class ProductoFisico(ProductoBase):
    """Producto de tipo físico."""
    pass

class ProductoDigital(ProductoBase):
    """Producto de tipo digital."""
    pass

class ProductoFactory:
    """
    Fábrica para crear productos según su tipo.

    Attributes
    ----------
    tipos : dict
        Mapeo de cadenas a clases de productos.
    """
    tipos = {
        "fisico": ProductoFisico,
        "digital": ProductoDigital,
    }

    def create(self, tipo, nombre, cantidad, precio, owner=None, punto=None):
        """
        Crea una instancia de producto según el tipo especificado.

        Parameters
        ----------
        tipo : str
            Tipo de producto ('fisico' o 'digital').
        nombre : str
            Nombre del producto.
        cantidad : int
            Cantidad inicial.
        precio : float
            Precio del producto.
        owner : str, optional
            ID del propietario del producto.
        punto : int, optional
            Punto de reorden o valor adicional.

        Returns
        -------
        ProductoBase
            Instancia del producto creado.
        """
        cls = self.tipos.get(tipo, ProductoFisico)
        return cls(nombre, cantidad, precio, tipo, owner, punto)

producto_factory = ProductoFactory()

class ProductoStore:
    """
    Gestión de persistencia de productos.

    Attributes
    ----------
    data_path : str
        Ruta del archivo JSON donde se guardan los productos.
    """
    data_path = os.path.join(os.path.dirname(__file__), '../../data/producto/productos.json')

    @classmethod
    def load_all(cls):
        """
        Carga todos los productos almacenados.

        Returns
        -------
        list of dict
            Lista de productos en formato diccionario.
        """
        if not os.path.exists(cls.data_path):
            return []
        with open(cls.data_path,'r',encoding='utf-8') as f:
            data=json.load(f)
        for item in data:
            if 'ID' in item and 'id' not in item:
                item['id'] = item.pop('ID')
            if 'punto_reorden' in item and 'punto' not in item:
                item['punto'] = item.get('punto_reorden')
        return data

    @classmethod
    def save(cls, lista):
        """
        Guarda la lista completa de productos.

        Parameters
        ----------
        lista : list of dict
            Lista de productos a guardar.
        """
        os.makedirs(os.path.dirname(cls.data_path), exist_ok=True)
        with open(cls.data_path,'w',encoding='utf-8') as f:
            json.dump(lista,f,indent=4,ensure_ascii=False)

    @classmethod
    def add(cls, producto):
        """
        Agrega un producto nuevo a la lista almacenada.

        Parameters
        ----------
        producto : ProductoBase or dict
            Producto a agregar.

        Raises
        ------
        ValueError
            Si el objeto proporcionado no es válido.
        """
        lista=cls.load_all()
        if hasattr(producto, 'to_dict'):
            lista.append(producto.to_dict())
        elif isinstance(producto, dict):
            lista.append(producto)
        else:
            raise ValueError('Producto inválido para agregar')
        cls.save(lista)

    @classmethod
    def find(cls, pid):
        """
        Busca un producto por ID o por nombre.

        Parameters
        ----------
        pid : str
            ID o nombre del producto.

        Returns
        -------
        dict or None
            El producto encontrado, o None si no existe.
        """
        for p in cls.load_all():
            if p.get('id')==pid or p.get('ID')==pid:
                return p
            if str(p.get('nombre'))==str(pid):
                return p
        return None

    @classmethod
    def get_all(cls):
        """
        Obtiene todos los productos registrados.

        Returns
        -------
        list of dict
            Lista de todos los productos.
        """
        return cls.load_all()
