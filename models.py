from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class Usuario(db.Model):
    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    rol = db.Column(db.String(20), nullable=False, default="cliente")

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Producto(db.Model):
    __tablename__ = "productos"

    id = db.Column(db.Integer, primary_key=True)
    codigo = db.Column(db.String(20), unique=True, nullable=False)
    nombre = db.Column(db.String(150), nullable=False)
    precio_base = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0)
    activo = db.Column(db.Boolean, default=True)
    imagen = db.Column(db.String(255), nullable=True, default="default.jpg")  # Mejora A

    peso_kg = db.Column(db.Float, nullable=True)
    costo_envio_por_kg = db.Column(db.Float, nullable=True)
    licencia = db.Column(db.String(20), nullable=True)
    dias_para_vencer = db.Column(db.Integer, nullable=True)

    tipo = db.Column(db.String(30))

    __mapper_args__ = {
        "polymorphic_identity": "producto",
        "polymorphic_on": tipo,
    }

    def precio_final(self):
        return self.precio_base

class ProductoFisico(Producto):
    __mapper_args__ = {"polymorphic_identity": "fisico"}

    def precio_final(self):
        envio = (self.peso_kg or 0) * (self.costo_envio_por_kg or 0)
        return self.precio_base + envio

class ProductoDigital(Producto):
    __mapper_args__ = {"polymorphic_identity": "digital"}

    MULTIPLICADORES = {"personal": 1.0, "comercial": 2.5, "educativa": 0.6}

    def precio_final(self):
        multiplicador = self.MULTIPLICADORES.get(self.licencia, 1.0)
        return self.precio_base * multiplicador

class ProductoPerecible(Producto):
    __mapper_args__ = {"polymorphic_identity": "perecible"}

    def precio_final(self):
        if self.dias_para_vencer is not None:
            if self.dias_para_vencer <= 3:
                return self.precio_base * 0.50
            elif self.dias_para_vencer <= 7:
                return self.precio_base * 0.80
        return self.precio_base