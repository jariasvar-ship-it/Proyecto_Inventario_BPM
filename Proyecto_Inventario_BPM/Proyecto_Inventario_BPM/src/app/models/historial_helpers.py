import json
from datetime import datetime
from typing import List

class Operacion:
    """
    Representa una operación realizada en el sistema de inventario.

    Cada operación contiene información del tipo de acción,
    producto involucrado, cantidad afectada, usuario responsable
    y una descripción adicional. También se almacena la fecha y hora
    exacta en la que se registró la operación.

    Parameters
    ----------
    tipo : str
        Tipo de operación (por ejemplo: "entrada", "salida", "ajuste").
    producto : str
        Nombre o identificador del producto afectado.
    cantidad : int
        Cantidad involucrada en la operación.
    usuario : str
        Identificador del usuario que realizó la operación.
    descripcion : str
        Descripción adicional sobre la operación.
    """
    def __init__(self, tipo: str, producto: str, cantidad: int, usuario: str, descripcion: str):
        self._tipo = tipo
        self._producto = producto
        self._cantidad = cantidad
        self._usuario = usuario
        self._descripcion = descripcion
        self._fecha_hora = datetime.now()

    def obtener_tipo(self):
        """
        Obtiene el tipo de la operación.

        Returns
        -------
        str
            Tipo de operación.
        """
        return self._tipo

    def obtener_descripcion(self):
        """
        Obtiene la descripción de la operación.

        Returns
        -------
        str
            Descripción de la operación.
        """
        return self._descripcion

    def obtener_fecha_hora(self):
        """
        Retorna la fecha y hora en que se registró la operación.

        Returns
        -------
        datetime
            Fecha y hora de creación de la operación.
        """
        return self._fecha_hora

    def __str__(self):
        """
        Representación amigable de la operación.

        Returns
        -------
        str
            Cadena descriptiva de la operación.
        """
        return f"[{self._fecha_hora}] {self._tipo} - {self._producto} ({self._cantidad})"

    def to_dict(self):
        """
        Convierte la operación a un diccionario serializable en JSON.

        Returns
        -------
        dict
            Diccionario con los datos de la operación.
        """
        return {"tipo": self._tipo, "producto": self._producto, "cantidad": self._cantidad, "usuario": self._usuario, "descripcion": self._descripcion, "fecha_hora": self._fecha_hora.isoformat()}

    @classmethod
    def from_dict(cls, data):
        """
        Crea una instancia de Operacion a partir de un diccionario.

        Parameters
        ----------
        data : dict
            Diccionario con los datos de la operación.

        Returns
        -------
        Operacion
            Instancia reconstruida desde el diccionario.
        """
        obj = cls(data["tipo"], data["producto"], data["cantidad"], data["usuario"], data["descripcion"])
        obj._fecha_hora = datetime.fromisoformat(data["fecha_hora"])
        return obj

class HistorialOperaciones:
    """
    Gestiona un conjunto de operaciones y permite almacenarlas,
    buscarlas y exportarlas.

    Atributos
    ---------
    _operaciones : list of Operacion
        Lista de operaciones registradas.
    """
    def __init__(self):
        self._operaciones: List[Operacion] = []

    def agregar_operacion(self, operacion: Operacion):
        """
        Agrega una operación al historial.

        Parameters
        ----------
        operacion : Operacion
            La operación a agregar.
        """
        self._operaciones.append(operacion)

    def obtener_operaciones(self):
        """
        Retorna todas las operaciones registradas.

        Returns
        -------
        list of Operacion
            Lista de operaciones.
        """
        return self._operaciones

    def imprimir_historial(self):
        """
        Imprime en consola todas las operaciones del historial.

        Returns
        -------
        None
        """
        if not self._operaciones:
            print("Historial vacío.")
            return
        print("\n--- HISTORIAL DE OPERACIONES ---")
        for op in self._operaciones:
            print(op)

    def buscar_por_tipo(self, tipo: str):
        """
        Busca operaciones según su tipo.

        Parameters
        ----------
        tipo : str
            Tipo de operación a buscar.

        Returns
        -------
        list of Operacion
            Lista de operaciones que coinciden con el tipo.
        """
        return [op for op in self._operaciones if op.obtener_tipo() == tipo]

    def buscar_por_producto(self, nombre_producto: str):
        """
        Busca operaciones asociadas a un producto específico.

        Parameters
        ----------
        nombre_producto : str
            Nombre del producto a buscar.

        Returns
        -------
        list of Operacion
            Operaciones relacionadas con el producto.
        """
        return [op for op in self._operaciones if op._producto.lower() == nombre_producto.lower()]

    def buscar_por_usuario(self, usuario):
        """
        Busca todas las operaciones realizadas por un usuario.

        Parameters
        ----------
        usuario : str
            Identificador del usuario.

        Returns
        -------
        list of Operacion
            Operaciones realizadas por el usuario.
        """
        return [op for op in self._operaciones if op._usuario == usuario]

    def to_dict(self):
        """
        Convierte el historial a un diccionario serializable.

        Returns
        -------
        dict
            Diccionario con la lista de operaciones.
        """
        return {"operaciones": [op.to_dict() for op in self._operaciones]}

    @classmethod
    def from_dict(cls, data):
        """
        Crea un historial completo a partir de un diccionario.

        Parameters
        ----------
        data : dict
            Diccionario con las operaciones registradas.

        Returns
        -------
        HistorialOperaciones
            Instancia reconstruida del historial.
        """
        historial = cls()
        for op_data in data.get("operaciones", []):
            historial.agregar_operacion(Operacion.from_dict(op_data))
        return historial

    def guardar_json(self, ruta: str):
        """
        Guarda el historial en un archivo JSON.

        Parameters
        ----------
        ruta : str
            Ruta del archivo donde se almacenará el historial.

        Returns
        -------
        None
        """
        with open(ruta, "w", encoding="utf-8") as archivo:
            json.dump(self.to_dict(), archivo, indent=4, ensure_ascii=False)
