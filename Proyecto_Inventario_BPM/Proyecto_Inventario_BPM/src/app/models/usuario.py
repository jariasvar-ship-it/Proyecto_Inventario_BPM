import json, os, uuid
from typing import List

class Usuario:
    """
    Representa un usuario registrado en el sistema.

    Attributes
    ----------
    _folder : str
        Ruta absoluta de la carpeta donde se almacenan los datos.
    _file : str
        Nombre del archivo JSON donde se guardan los usuarios.
    _ID : str
        Identificador único del usuario.
    _nombre : str
        Nombre del usuario.
    _correo : str
        Correo electrónico del usuario.
    _contraseña : str
        Contraseña del usuario.
    """
    _folder = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "data", "Usuario"))
    _file = "usuarios.json"

    def __init__(self, ID: str, nombre: str, correo: str, contraseña: str):
        self._ID = ID
        self._nombre = nombre
        self._correo = correo
        self._contraseña = contraseña

    @property
    def ID(self):
        """str: Identificador único del usuario."""
        return self._ID

    @property
    def nombre(self):
        """str: Nombre del usuario."""
        return self._nombre

    @property
    def correo(self):
        """str: Correo electrónico del usuario."""
        return self._correo

    @property
    def contraseña(self):
        """str: Contraseña del usuario."""
        return self._contraseña

    def to_dict(self):
        """
        Convierte el usuario en un diccionario.

        Returns
        -------
        dict
            Representación del usuario en formato diccionario.
        """
        return {"ID": self._ID, "nombre": self._nombre, "correo": self._correo, "contraseña": self._contraseña}

    @classmethod
    def _db_path(cls):
        """
        Obtiene la ruta completa del archivo JSON donde se almacenan los usuarios.

        Returns
        -------
        str
            Ruta absoluta del archivo JSON.
        """
        os.makedirs(cls._folder, exist_ok=True)
        return os.path.join(cls._folder, cls._file)

    def save(self):
        """
        Guarda el usuario en la base de datos JSON.
        Si el usuario ya existe, se actualiza; de lo contrario, se agrega.
        """
        items = []
        try:
            with open(self._db_path(),"r",encoding="utf-8") as f:
                items = json.load(f)
        except FileNotFoundError:
            items=[]
        for i,d in enumerate(items):
            if d.get("ID")==self.ID:
                items[i]=self.to_dict()
                break
        else:
            items.append(self.to_dict())
        with open(self._db_path(),"w",encoding="utf-8") as f:
            json.dump(items,f,indent=4,ensure_ascii=False)

    @classmethod
    def all(cls):
        """
        Obtiene todos los usuarios registrados.

        Returns
        -------
        list of Usuario
            Lista de usuarios cargados desde la base de datos.
        """
        try:
            with open(cls._db_path(),"r",encoding="utf-8") as f:
                return [Usuario(d.get('ID'), d.get('nombre'), d.get('correo'), d.get('contraseña')) for d in json.load(f)]
        except FileNotFoundError:
            return []

    @classmethod
    def find_by_correo(cls, correo):
        """
        Busca un usuario por su correo electrónico.

        Parameters
        ----------
        correo : str
            Correo del usuario a buscar.

        Returns
        -------
        Usuario or None
            Usuario encontrado o None si no existe.
        """
        for u in cls.all():
            if u.correo == correo:
                return u
        return None

    @classmethod
    def find_by_id(cls, ID):
        """
        Busca un usuario por su ID.

        Parameters
        ----------
        ID : str
            Identificador del usuario.

        Returns
        -------
        Usuario or None
            Usuario encontrado o None si no existe.
        """
        for u in cls.all():
            if u.ID == ID:
                return u
        return None

    @classmethod
    def register(cls, ID, nombre, correo, contraseña):
        """
        Registra un nuevo usuario si el ID no está en uso.

        Parameters
        ----------
        ID : str
            Identificador único del usuario.
        nombre : str
            Nombre del usuario.
        correo : str
            Correo del usuario.
        contraseña : str
            Contraseña del usuario.

        Returns
        -------
        Usuario
            Usuario recién registrado.

        Raises
        ------
        ValueError
            Si el ID está vacío o ya existe.
        """
        if not ID:
            raise ValueError("ID debe ser proporcionado por el usuario")
        if cls.find_by_id(ID):
            raise ValueError("ID ya registrado")
        u = Usuario(ID, nombre, correo, contraseña)
        u.save()
        return u

    @classmethod
    def authenticate(cls, ID, contraseña):
        """
        Autentica un usuario verificando su ID y contraseña.

        Parameters
        ----------
        ID : str
            Identificador del usuario.
        contraseña : str
            Contraseña ingresada.

        Returns
        -------
        Usuario or None
            Usuario autenticado o None si las credenciales no coinciden.
        """
        u = cls.find_by_id(ID)
        if not u:
            return None
        if u.contraseña == contraseña:
            return u
        return None