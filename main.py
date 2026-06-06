import flet as ft
from frontend.views.login import LoginView 
from frontend.views.dashboard import DashboardView
from backend.database import inicializar_bd

def main(page: ft.Page):
    inicializar_bd() 
    
    page.title = "Quicktis - CETIS 146"
    page.window_width = 950
    page.window_height = 700
    page.window_resizable = True
    
    # CAMBIAMOS EL COLOR DEL TEMA GLOBAL AQUÍ:
    page.theme = ft.Theme(color_scheme_seed="#18314F")
    page.update()

    def navegar(destino, **kwargs):
        page.controls.clear()
        if destino == "dashboard":
            nombre = kwargs.get("nombre_usuario", "Estudiante")
            page.add(DashboardView(router_navigate=navegar, nombre_usuario=nombre))
        elif destino == "login":
            page.add(LoginView(router_navigate=navegar))
        page.update()

    pantalla_inicial = LoginView(router_navigate=navegar)
    page.add(pantalla_inicial)

if __name__ == "__main__":
    ft.run(main)