import qrcode
import io
import os
import base64
from PIL import Image, ImageDraw, ImageFont

def generar_qr_base64(datos: str) -> str:
    # Configuramos el tamaño y nivel de corrección de errores del QR
    qr = qrcode.QRCode(version=1, box_size=8, border=4)
    qr.add_data(datos)
    qr.make(fit=True)
    
    # Creamos la imagen
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Guardamos la imagen en memoria virtual (buffer) en lugar del disco duro
    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    
    # Codificamos la imagen en Base64 para incrustarla directo en el HTML
    img_str = base64.b64encode(buffer.getvalue()).decode('utf-8')
    
    return f"data:image/png;base64,{img_str}"

def generar_gafete_imagen(nombre: str, area: str, foto_ruta_completa: str, qr_uuid: str) -> io.BytesIO:
    # 1. Crear el lienzo en formato vertical (450 de ancho x 800 de alto)
    img = Image.new('RGB', (450, 800), color='white')
    draw = ImageDraw.Draw(img)
    
    # 2. Dibujar el encabezado superior (más alto para verse estético en vertical)
    draw.rectangle([0, 0, 450, 90], fill=(33, 37, 41))
    
    # 3. Configurar tipos de letra
    try:
        try:
            font_titulo = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
            font_texto = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
            font_bold = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
        except:
            font_titulo = ImageFont.truetype("arialbd.ttf", 26)
            font_texto = ImageFont.truetype("arial.ttf", 20)
            font_bold = ImageFont.truetype("arialbd.ttf", 24)
    except IOError:
        font_titulo = ImageFont.load_default()
        font_texto = ImageFont.load_default()
        font_bold = ImageFont.load_default()

    # 4. Título en el encabezado (Aproximación de centrado)
    draw.text((60, 30), "CREDENCIAL DE ACCESO", fill="white", font=font_titulo)
    
    # 5. Fotografía del empleado (Centrada en la parte superior)
    if foto_ruta_completa and os.path.exists(foto_ruta_completa):
        foto = Image.open(foto_ruta_completa)
        foto = foto.resize((200, 200)) 
        # (450 - 200) / 2 = 125 (Coordenada X exacta para centrar)
        img.paste(foto, (125, 120))
        
    # 6. Textos descriptivos (Alineados a la izquierda, debajo de la foto)
    draw.text((50, 350), "Nombre:", fill=(100, 100, 100), font=font_texto)
    draw.text((50, 380), nombre, fill="black", font=font_bold)
    
    draw.text((50, 450), "Departamento / Área:", fill=(100, 100, 100), font=font_texto)
    draw.text((50, 480), area, fill="black", font=font_bold)
    
    # 7. Código QR dinámico (Centrado en la parte inferior)
    qr = qrcode.QRCode(version=1, box_size=8, border=2)
    qr.add_data(qr_uuid)
    qr.make(fit=True)
    qr_img = qr.make_image(fill_color="black", back_color="white")
    qr_img = qr_img.resize((220, 220))
    # (450 - 220) / 2 = 115 (Coordenada X exacta para centrar)
    img.paste(qr_img, (115, 550))
    
    # 8. Guardar y retornar
    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)
    
    return buffer