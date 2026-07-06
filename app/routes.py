import os
import uuid
from datetime import datetime
from werkzeug.utils import secure_filename
from flask import Blueprint, request, jsonify, render_template, redirect, url_for, current_app, send_file, flash
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from app.models import Empleado, Bitacora, User
from app.utils import generar_qr_base64, generar_gafete_imagen

bp = Blueprint('api', __name__, url_prefix='/api/v1')
web_bp = Blueprint('web', __name__)

LECTORES_AUTORIZADOS = {
    "token_seguridad_sistemas": "Site de Servidores",
    "token_seguridad_rh": "Recursos Humanos"
}

@bp.route('/acceso/<qr_uuid>', methods=['GET'])
def registrar_acceso(qr_uuid):
    token = request.headers.get('Authorization')
    if not token or token not in LECTORES_AUTORIZADOS:
        return jsonify({"error": "Lector no autorizado"}), 401
        
    departamento_actual = LECTORES_AUTORIZADOS[token]
    empleado = Empleado.query.filter_by(qr_uuid=qr_uuid).first()
    
    if not empleado:
        return jsonify({"error": "Credencial no encontrada"}), 404
        
    if not empleado.activo:
        registro_fallido = Bitacora(
            empleado_id=empleado.id,
            departamento_destino=departamento_actual,
            estatus="Denegado - Credencial Inactiva"
        )
        db.session.add(registro_fallido)
        db.session.commit()
        return jsonify({"error": "Acceso denegado. Credencial inactiva."}), 403
        
    registro_exitoso = Bitacora(
        empleado_id=empleado.id,
        departamento_destino=departamento_actual,
        estatus="Permitido"
    )
    db.session.add(registro_exitoso)
    db.session.commit()
    
    return jsonify({
        "mensaje": "Acceso concedido",
        "empleado": empleado.nombre,
        "area": empleado.area,
        "foto": url_for('static', filename=empleado.foto_ruta) if empleado.foto_ruta else None,
        "departamento": departamento_actual,
        "hora": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }), 200

@web_bp.route('/')
def index():
    return redirect(url_for('web.scanner'))

@web_bp.route('/admin', methods=['GET', 'POST'])
@login_required
def admin():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        area = request.form.get('area')
        fecha_nac_str = request.form.get('fecha_nacimiento')
        
        fecha_nac = None
        if fecha_nac_str:
            fecha_nac = datetime.strptime(fecha_nac_str, '%Y-%m-%d').date()
            
        foto = request.files.get('foto')
        foto_path = None
        
        if foto and foto.filename:
            nombre_seguro = secure_filename(foto.filename)
            nuevo_nombre = f"{uuid.uuid4().hex}_{nombre_seguro}"
            
            carpeta_destino = os.path.join(current_app.root_path, 'static', 'uploads')
            os.makedirs(carpeta_destino, exist_ok=True)
            
            foto.save(os.path.join(carpeta_destino, nuevo_nombre))
            foto_path = f"uploads/{nuevo_nombre}"
        
        nuevo_empleado = Empleado(
            nombre=nombre,
            area=area,
            fecha_nacimiento=fecha_nac,
            foto_ruta=foto_path,
            qr_uuid=str(uuid.uuid4())
        )
        db.session.add(nuevo_empleado)
        db.session.commit()
        return redirect(url_for('web.admin'))
        
    empleados = Empleado.query.all()
    for emp in empleados:
        emp.qr_img = generar_qr_base64(emp.qr_uuid)
    return render_template('index.html', empleados=empleados)

@web_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('web.admin'))
    if request.method == 'POST':
        user = User.query.filter_by(username=request.form['username']).first()
        if user is None or not user.check_password(request.form['password']):
            flash('Usuario o contraseña incorrectos', 'danger')
            return redirect(url_for('web.login'))
        login_user(user)
        return redirect(url_for('web.admin'))
    return render_template('login.html')

@web_bp.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('web.login'))


@web_bp.route('/descargar-gafete/<int:id_empleado>')
@login_required
def descargar_gafete(id_empleado):
    # Buscar al empleado en la base de datos
    empleado = Empleado.query.get_or_404(id_empleado)
    
    # Reconstruir la ruta absoluta donde se guardó la foto en el servidor
    foto_absoluta = None
    if empleado.foto_ruta:
        foto_absoluta = os.path.join(current_app.root_path, 'static', empleado.foto_ruta)
        
    # Mandar a dibujar la imagen
    buffer_imagen = generar_gafete_imagen(
        empleado.nombre, 
        empleado.area, 
        foto_absoluta, 
        empleado.qr_uuid
    )
    
    # Enviar el archivo generado al navegador del usuario
    nombre_archivo = f"credencial_{empleado.nombre.replace(' ', '_')}.png"
    
    return send_file(
        buffer_imagen, 
        mimetype='image/png', 
        as_attachment=True, 
        download_name=nombre_archivo
    )

@web_bp.route('/bitacora')
@login_required
def ver_bitacora():
    # Traemos todos los registros ordenados del más nuevo al más viejo
    registros = Bitacora.query.order_by(Bitacora.fecha_hora.desc()).all()
    return render_template('bitacora.html', registros=registros)

@web_bp.route('/leer')
def scanner():
    return render_template('scanner.html')