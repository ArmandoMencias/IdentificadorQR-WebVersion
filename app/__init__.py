from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
import os

# Inicializamos la base de datos sin conectarla a la app todavía
db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = 'web.login'


@login_manager.user_loader
def load_user(user_id):
    from app.models import User
    return User.query.get(int(user_id))


def create_app():
    app = Flask(__name__)
    
    # Configuración de la ruta para SQLite (se creará en la raíz del proyecto)
    basedir = os.path.abspath(os.path.dirname(__file__))
    db_path = os.path.join(basedir, '..', 'credenciales.db')
    
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'super-secret-key' # Necesario para Flask-Login
    
    # Vinculamos la base de datos con nuestra app Flask
    db.init_app(app)
    login_manager.init_app(app)

    with app.app_context():
            from app import models
            from app import routes
            
            db.create_all()
            
            # Rutas de la API (las que ya tenías)
            app.register_blueprint(routes.bp)
            # NUEVO: Rutas de la interfaz web
            app.register_blueprint(routes.web_bp)

    return app