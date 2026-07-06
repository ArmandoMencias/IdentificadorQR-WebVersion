from app import db
import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

class User(UserMixin, db.Model):
    __tablename__ = 'usuarios'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(128))

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Empleado(db.Model):
    __tablename__ = 'empleados'
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    # Nuevos campos
    area = db.Column(db.String(100))
    fecha_nacimiento = db.Column(db.Date)
    foto_ruta = db.Column(db.String(255)) 
    
    qr_uuid = db.Column(db.String(36), unique=True, nullable=False, index=True)
    activo = db.Column(db.Boolean, default=True)
    
    accesos = db.relationship('Bitacora', backref='empleado', lazy=True)

class Bitacora(db.Model):
    # (El modelo Bitacora se queda exactamente igual)
    __tablename__ = 'bitacora_accesos'
    id = db.Column(db.Integer, primary_key=True)
    empleado_id = db.Column(db.ForeignKey('empleados.id'), nullable=False)
    departamento_destino = db.Column(db.String(100), nullable=False)
    fecha_hora = db.Column(db.DateTime, default=datetime.datetime.utcnow)
    estatus = db.Column(db.String(50), nullable=False)