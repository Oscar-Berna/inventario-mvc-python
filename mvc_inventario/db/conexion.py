"""
DAO - Conexión a MariaDB
Equivalente Java: inventario/db/Conexion.java  (DriverManager.getConnection)
"""

import mysql.connector

# Ajusta estos valores con tu configuración de XAMPP / MariaDB
DB_CONFIG = {
    "host":     "localhost",
    "port":     3306,
    "user":     "root",
    "password": "",           # En XAMPP: vacío por defecto
    "database": "inventario_db",
}


def obtener_conexion():
    """
    Equivalente Java: Conexion.obtener()
    Retorna un objeto Connection o None si falla.
    """
    try:
        return mysql.connector.connect(**DB_CONFIG)
    except mysql.connector.Error as e:
        print(f"❌ Error de conexión: {e}")
        print("   Verifica: usuario, contraseña y que MariaDB esté ejecutándose.")
        return None


def cerrar_conexion(conexion):
    """
    Equivalente Java: Conexion.cerrar(conn)
    Siempre se llama en el bloque finally de cada método DAO.
    """
    if conexion and conexion.is_connected():
        conexion.close()
