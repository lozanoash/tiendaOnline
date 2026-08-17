from app import app
from models import db, ProductoFisico, ProductoDigital, ProductoPerecible, Usuario

with app.app_context():
    print("Creando tablas...")
    db.drop_all()
    db.create_all()

    admin = Usuario(nombre="Admin Principal", email="admin@tienda.com", rol="admin")
    admin.set_password("admin123")

    cliente = Usuario(nombre="Cliente Demo", email="cliente@tienda.com", rol="cliente")
    cliente.set_password("cliente123")

    db.session.add_all([admin, cliente])

    p1 = ProductoFisico(
        codigo="FIS001", nombre="Audífonos Bluetooth", precio_base=25.00,
        stock=40, peso_kg=0.3, costo_envio_por_kg=2.50, imagen="default.jpg"
    )
    p2 = ProductoDigital(
        codigo="DIG001", nombre="Curso de Python Avanzado", precio_base=40.00,
        stock=999, licencia="personal", imagen="default.jpg"
    )

    db.session.add_all([p1, p2])
    db.session.commit()
    print("✔ Tablas y datos de prueba creados.")