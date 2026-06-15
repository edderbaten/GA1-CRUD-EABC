# Importa la funcion obtener_conexion del archivo conexion.py
from conexion import obtener_conexion


# define una funcion llamada iniciar_sesion
def iniciar_sesion():
    # crea una conexion a la base de datos
    conexion = obtener_conexion()

    # crea un cursor para ejecutar consultas SQL
    cursor = conexion.cursor()

    print("*****Inicio de sesion *****")
    # Inicia un bucle que se repita hasta que el usuario
    # ingrese un usuario y contraseña validos
    while True:
        usuario = input("📝 Ingrese su usuario: ")
        contrasena = input("🔒 Ingrese su contraseña: ")

        # Consulta SQL para verificar si el usuario y contraseña
        # existen en la tabla "usuarios"
        sql = "SELECT rol FROM usuarios WHERE usuario = %s AND contraseña = %s"

        # Guarda los valores que se envian a la consulta de SQL
        valores = (usuario, contrasena)

        # Ejecuta la consulta SQL
        cursor.execute(sql, valores)

        # Obtiene el resultado de la consulta
        resultado = cursor.fetchone()

        if resultado:
            # Guarda el rol encontrado en la variable rol
            rol = resultado[0]
            print(f"😎 Bienvenido {usuario}")

            # Muestra el rol del usuario
            print(f"\n Rol: {rol}\n")

            # cierra el cursor
            cursor.close()
            # cierra la conexion con la base de datos
            conexion.close()

            return rol
        else:
            print("\n❌ Usuario o contraseña incorrectos. Intente nuevamente\n")
