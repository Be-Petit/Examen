import sqlite3
import hashlib
from flask import Flask, request

app = Flask(__name__)

# Función para crear el hash de la contraseña
def hashear_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Configuración inicial de la base de datos
def inicializar_bd():
    conexion = sqlite3.connect('usuarios.db')
    cursor = conexion.cursor()
    
    # Crear tabla si no existe
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            password_hash TEXT NOT NULL
        )
    ''')
    
    # Limpiar tabla para evitar duplicados en cada ejecución (opcional)
    cursor.execute('DELETE FROM usuarios')
    
    # Usuarios a ingresar (Nombres de los integrantes)
    usuarios = [
        ("Giordano Carreño", "Hola123"),
        ("Benjamín Petit", "Hola456")
    ]
    
    # Insertar usuarios con la contraseña hasheada
    for usuario in usuarios:
        hash_pw = hashear_password(usuario[1])
        cursor.execute('INSERT INTO usuarios (nombre, password_hash) VALUES (?, ?)', (usuario[0], hash_pw))
    
    conexion.commit()
    conexion.close()
    print("Base de datos inicializada y usuarios cargados con hash.")

# Ruta para la validación web
@app.route('/')
def index():
    return "<h1>Sitio Web DEVASC - DRY7122</h1><p>Servidor corriendo en el puerto 7500.</p>"

if __name__ == '__main__':
    # Inicializamos la base de datos antes de correr la app web
    inicializar_bd()
    # Levantamos el servidor en el puerto 7500
    app.run(host='0.0.0.0', port=7500)