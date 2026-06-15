import mysql.connector


def obtener_conexion():
    # crea la conexion a la base de datos
    conexion = mysql.connector.connect(
        # indica que mysql esta instalado en la misma computadora "localhost"
        host="localhost",
        user="root",
        password="123456789",
        database="biblioteca_db",
    )
    return conexion
