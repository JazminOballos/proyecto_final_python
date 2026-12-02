
import sqlite3

# Función para conectarnos a la base de datos
def conectar():
    return sqlite3.connect("inventario.db")

# Función para crear la tabla
def crear_tabla():
    conexion = conectar()
    cursor = conexion.cursor()

    # Creamos la tabla productos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL UNIQUE,
            descripcion TEXT,
            cantidad INTEGER NOT NULL CHECK(cantidad >= 0),
            precio REAL NOT NULL CHECK(precio >= 0),
            categoria TEXT
        )
    """)

    # Guardamos los cambios
    conexion.commit()

    # Cerramos la conexión
    conexion.close()
