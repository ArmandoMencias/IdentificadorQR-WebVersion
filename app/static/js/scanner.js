// Configuración de la librería de escaneo
const html5QrCode = new Html5Qrcode("reader");
const qrScannerConfig = { fps: 10, qrbox: { width: 250, height: 250 } };

// Elementos del DOM para resultados
const resultContainer = document.getElementById('result-container');
const employeePhoto = document.getElementById('employee-photo');
const statusText = document.getElementById('status-text');
const employeeName = document.getElementById('employee-name');
const deptText = document.getElementById('dept-text');

let temporizadorReinicio;

function startScanning() {
    clearTimeout(temporizadorReinicio);
    
    resultContainer.style.display = 'none';
    resultContainer.className = 'result-box shadow-sm';
    
    html5QrCode.start(
        { facingMode: "environment" }, 
        qrScannerConfig, 
        onScanSuccess
    ).catch((err) => {
        console.error("Error iniciando cámara: ", err);
        alert("Error al acceder a la cámara. Asegúrate de dar permisos o usar HTTPS.");
    });
}

function onScanSuccess(decodedText, decodedResult) {
    html5QrCode.stop().then(() => {
        validarAccesoBackend(decodedText, 'token_seguridad_sistemas');
    });
}

function validarAccesoBackend(uuid, tokenLector) {
    resultContainer.style.display = 'block';
    statusText.innerText = "Validando...";
    employeeName.innerText = "";
    deptText.innerText = "Por favor espere.";

    fetch(`/api/v1/acceso/${uuid}`, {
        method: 'GET',
        headers: {
            'Authorization': tokenLector
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            mostrarResultado(false, "ACCESO DENEGADO", "QR No Válido o Inactivo", "Registro guardado en bitácora");
        } else {
            mostrarResultado(
                true, 
                "ACCESO CONCEDIDO", 
                data.empleado, 
                `Área: ${data.area} | Ingresando a: ${data.departamento} (${data.hora})`,
                data.foto
            );
        }
    })
    .catch(error => {
        console.error('Error de red:', error);
        mostrarResultado(false, "ERROR DE RED", "Error de servidor", "Verifique conexión");
    });
}

function mostrarResultado(exito, titulo, subTitulo, detalle, fotoUrl = null) {
    resultContainer.className = `result-box shadow-sm ${exito ? 'concedido' : 'denegado'}`;
    statusText.innerText = titulo;
    employeeName.innerText = subTitulo;
    deptText.innerText = detalle;
    
    if (exito && fotoUrl) {
        employeePhoto.src = fotoUrl;
        employeePhoto.style.display = 'block';
    } else {
        employeePhoto.style.display = 'none';
    }
    
    const btnSiguiente = document.querySelector('button');
    let segundos = 5;
    btnSiguiente.innerText = `Reiniciando cámara en ${segundos}s...`;
    
    const intervalo = setInterval(() => {
        segundos--;
        if(segundos > 0) {
            btnSiguiente.innerText = `Reiniciando cámara en ${segundos}s...`;
        } else {
            clearInterval(intervalo);
        }
    }, 1000);

    temporizadorReinicio = setTimeout(() => {
        clearInterval(intervalo);
        startScanning();
        btnSiguiente.innerText = "Escanear Siguiente";
    }, 5000);
}

// Arrancar el escáner cuando el archivo JS termine de cargar
document.addEventListener("DOMContentLoaded", () => {
    startScanning();
});