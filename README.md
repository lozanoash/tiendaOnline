#  Proyecto Tienda Online (Flask + PostgreSQL)

Aplicación web de comercio electrónico desarrollada con **Flask** y **PostgreSQL**, implementando **Programación Orientada a Objetos (POO)** con herencia, polimorfismo, autenticación basada en roles (`admin` y `cliente`), carrito de compras y gestión de imágenes.

##  Tecnologías Utilizadas
* **Lenguaje:** Python 3.x
* **Framework Web:** Flask
* **ORM:** SQLAlchemy (Flask-SQLAlchemy)
* **Base de Datos:** PostgreSQL
* **Frontend:** HTML5, CSS3, Bootstrap 5

## 👥 Credenciales de Prueba

Para probar el control de acceso y funcionalidades según el rol:

| Rol | Correo Electrónico | Contraseña |
| :--- | :--- | :--- |
| **Administrador** | `admin@tienda.com` | `admin123` |
| **Cliente** | `cliente@tienda.com` | `cliente123` |

---

##  Instrucciones de Instalación y Ejecución

1. **Clonar el repositorio:**
   ```bash
   git clone <URL_DE_TU_REPOSITORIO>
   cd tienda_online

Crear y activar el entorno virtual:

Bash
python -m venv venv
# En Windows:
venv\Scripts\activate
# En Mac/Linux:
source venv/bin/activate
Instalar dependencias:

Bash
pip install flask flask-sqlalchemy psycopg2-binary werkzeug
Configurar la base de datos PostgreSQL:
Asegúrate de tener PostgreSQL corriendo y crea la base de datos tiendaOnline. Configura tus credenciales en config.py o .env.

Ejecutar la aplicación:

Bash
python app.py
Abre tu navegador en http://127.0.0.1:5000.

# Capturas

### Catálogo de Productos
![Catálogo de Productos](assets/catalogo.JPG)

### Detalle del Producto
![Detalle de Producto](assets/evidencia.JPG)

### Carrito de Compras
![Carrito de Compras](assets/carrito.PNG)

### Header / Navegación
![Header](assets/header.JPG)

### Nuevos Productos
![Nuevos Productos](assets/nuevos_productos.JPG)