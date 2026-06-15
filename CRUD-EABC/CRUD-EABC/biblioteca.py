# Importa la funcion obtener_conexion desde conexion.py
from conexion import obtener_conexion


# Funcion para mostrar los libros registrados
def mostrar_libros():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("SELECT id, nombre FROM libros")
    libros = cursor.fetchall()

    if len(libros) == 0:
        print("\n❌ No hay libros registrados.\n")
    else:
        print("\n***** CATÁLOGO DE LIBROS *****\n")

        for libro in libros:
            print(f"{libro[0]}. {libro[1]}")

        print()

    cursor.close()
    conexion.close()


# Funcion para agregar un libro
def agregar_libro():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    libro = input("📝 Ingrese el nombre del libro: ").strip()

    if libro:
        sql = "INSERT INTO libros (nombre) VALUES (%s)"
        valores = (libro,)

        cursor.execute(sql, valores)

        # Guarda los cambios en la base de datos
        conexion.commit()

        print(f"\n✅ Libro '{libro}' agregado correctamente.\n")
    else:
        print("\n❌ No puede ingresar un libro vacío.\n")

    cursor.close()
    conexion.close()


# Funcion para eliminar un libro
def eliminar_libro():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    libro = input("📝 Ingrese el nombre del libro a eliminar: ").strip()

    if not libro:
        print("\nDebe ingresar un nombre de libro.\n")
        cursor.close()
        conexion.close()
        return

    sql = "DELETE FROM libros WHERE nombre = %s"
    valores = (libro,)

    cursor.execute(sql, valores)
    conexion.commit()

    if cursor.rowcount > 0:
        print(f"\n🗑️ Libro '{libro}' eliminado correctamente ✅.\n")
    else:
        print(f"\n⚠️ El libro '{libro}' no existe ❌.\n")

    cursor.close()
    conexion.close()


# Define el menú para el administrador
def menu_administrador():
    # Inicia un bucle para mostrar el menú repetidamente
    while True:
        # Muestra el título del menú administrador
        print("===== MENÚ ADMINISTRADOR =====")
        # Muestra la opción para agregar libros
        print("1. ✨ Agregar un libro")
        # Muestra la opción para eliminar libros
        print("2. ✨ Eliminar un libro")
        # Muestra la opción para mostrar libros
        print("3. ✨ Mostrar catálogo de libros")
        # Muestra la opción para salir
        print("4. ✨ Salir")

        # Solicita al usuario una opción
        opcion = input("👀 Seleccione una opción: ")

        # Si el usuario elige la opción 1
        if opcion == "1":
            # Llama a la función agregar_libro
            agregar_libro()
        # Si el usuario elige la opción 2
        elif opcion == "2":
            # Llama a la función eliminar_libro
            eliminar_libro()
        # Si el usuario elige la opción 3
        elif opcion == "3":
            # Llama a la función mostrar_libros
            mostrar_libros()
        # Si el usuario elige la opción 4
        elif opcion == "4":
            # Muestra mensaje de despedida
            print("\n👋 Gracias por usar el sistema.")
            # Rompe el bucle y sale del menú
            break
        # Si el usuario escribe una opción incorrecta
        else:
            # Muestra mensaje de error
            print("\n❌ Opción inválida.\n")


# Define el menú para el usuario normal
def menu_usuario():
    # Inicia un bucle para mostrar el menú repetidamente
    while True:
        # Muestra el título del menú usuario
        print("===== MENÚ USUARIO =====")
        # Muestra la opción para ver libros
        print("1. ✨ Mostrar catálogo de libros")
        # Muestra la opción para salir
        print("2. ✨ Salir")

        # Solicita al usuario una opción
        opcion = input("✨ Seleccione una opción: ")

        # Si el usuario elige la opción 1
        if opcion == "1":
            # Llama a la función mostrar_libros
            mostrar_libros()
        # Si el usuario elige la opción 2
        elif opcion == "2":
            # Muestra mensaje de despedida
            print("\n👋 Gracias por usar el sistema.")
            # Rompe el bucle y sale del menú
            break
        # Si el usuario escribe una opción incorrecta
        else:
            # Muestra mensaje de error
            print("\n❌ Opción inválida.\n")
