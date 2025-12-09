# Proyecto Inventario BPM
Sistema web de gestión de inventario desarrollado con **Python + Flask**, utilizando una arquitectura inspirada en **MVC** y almacenamiento mediante **archivos JSON**.  
Este proyecto forma parte del proyecto final de la materia Programación Orientada a Objetos para la gestión de inventarios y BPM.

---
## Descripción General
El sistema permite:
- Registro e inicio de sesión de usuarios.
- Gestión de productos (crear, editar, eliminar, listar).
- Control de inventario (entradas, salidas, consulta de stock).
- Historial completo de movimientos.
- Módulo Gestor para visualizar el estado general del inventario.
- Persistencia en archivos JSON.
- Interfaz web basada en plantillas Jinja2.
---

## Requisitos previos
Asegúrate de tener instalado:
- Python 3.9 o superior
- pip (gestor de paquetes de Python)
- Tener instalado Flask (esto se puede hacer con -pip install flask desde TERMINAL)

## Estructura del Proyecto
Proyecto_Inventario_BPM/
│── run.py
│── requirements.txt
│── README.md
│
└── src/
├── app/
│ ├── init.py
│ ├── controllers/
│ │ ├── __init__.py
│ │ ├── producto_controller.py
│ │ ├── inventario_controller.py
│ │ ├── historial_controller.py
│ │ ├── gestor_controller.py
| | └── usuario_controller.py  
│ ├── models/
| | ├── __init__.py
│ │ ├── usuario.py
│ │ ├── producto.py
│ │ ├── inventario.py
│ │ ├── historial.py
| | ├── historial_helpers.py 
| | └── gestor_inventario.py   
│ └── views/
│ └── templates/
└── data/
├── users.json
├── products.json
├── inventory.json
└── history.json

---

## Cómo Ejecutar el Proyecto

### **1. Clonar el repositorio**
```bash
git clone https://github.com/jariasvar-ship-it/Proyecto_Inventario_BPM.git
cd Proyecto_Inventario_BPM
```

### **2. Crear un entorno virtual**

```bash
python3 -m venv venv
```

---
### **3. Activar el entorno**

**Windows**
```bash
venv\Scripts\activate
```
**Linux / Mac**
```bash
source venv/bin/activate
```

### **4. Instalar dependencias**
```bash
pip install -r requirements.txt
```

### **5. Ejecutar la aplicación**
```bash
python run.py
```

### 6. Abrir en el navegador
http://127.0.0.1:5000/
---

## Manual de Usuario
### Usuarios
- Registro
- Inicio de sesión

### Productos
- Crear producto nuevo  
- Editar producto  
- Eliminar producto  
- Listado de productos  

### Inventario
- Registrar entrada de stock  
- Registrar salida  
- Consultar unidades existentes

### Historial
Registra:
- Fecha  
- Acción (entrada/salida)  
- Producto  
- Cantidad  
- Usuario  

### Gestor de Inventario
Muestra:
- Total de productos  
- Total de unidades  
- Últimos movimientos  
- Estado general  

---
## Tecnologías usadas
- Python 3.x  
- Flask  
- Jinja2  
- JSON  
- HTML + CSS  
- Bootstrap
---

## Autor
Proyecto académico desarrollado por **Las Tuplas**
## Integrantes de Las Tuplas:**
- Abril Robayo Nicolas
- Arias Vargas Juan Felipe
- Atuesta Rodriguez Andres Camilo
- Baez Ojeda Daniel Felipe
- Reyes Peñuela Esteban