# main.py (Estructura lógica sugerida)
from login import iniciar_sesion
from biblioteca import menu_administrador, menu_usuario

if __name__ == "__main__":
    rol_usuario = iniciar_sesion()

    if rol_usuario == "administrador":
        menu_administrador()
    elif rol_usuario == "usuario":
        menu_usuario()
