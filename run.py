from app import create_app, db
from app.models import User
import click

app = create_app()

@app.cli.command("create-admin")
@click.argument("username")
@click.argument("password")
def create_admin(username, password):
    """Crea un nuevo usuario administrador."""
    if User.query.filter_by(username=username).first():
        print(f"El usuario {username} ya existe.")
        return
    
    new_admin = User(username=username)
    new_admin.set_password(password)
    
    db.session.add(new_admin)
    db.session.commit()
    
    print(f"Usuario administrador {username} creado exitosamente.")


if __name__ == '__main__':
    # debug=True reinicia el servidor automáticamente si haces cambios
    app.run(debug=True, port=5000)