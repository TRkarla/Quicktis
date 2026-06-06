import flet as ft
# 1. IMPORTAMOS TU NUEVA PANTALLA DESDE PUBLICAR.PY
from frontend.views.publicar import PublicarView

def DashboardView(router_navigate, nombre_usuario="Estudiante"):
    
    contenido_dinamico = ft.Container(expand=True)

    # 2. PANTALLA PRINCIPAL (INICIO)
    def obtener_pantalla_inicio():
        # Tarjetas de ejemplo estilo image_7f2178.png
        tarjeta_reglas = ft.Container(
            width=260,
            bgcolor=ft.Colors.WHITE,
            border_radius=15,
            padding=20,
            shadow=ft.BoxShadow(blur_radius=5, color=ft.Colors.BLACK12),
            content=ft.Column([
                ft.Container(
                    content=ft.Text("ÚTILES", size=10, color="#00E676", weight=ft.FontWeight.BOLD),
                    bgcolor=ft.Colors.GREEN_50,
                    padding=ft.Padding(left=8, top=4, right=8, bottom=4),
                    border_radius=5
                ),
                ft.Text("Juego de Reglas", size=20, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK),
                ft.Text("Regla, escuadra y transportador.\nCasi nuevo.", size=14, color=ft.Colors.BLUE_GREY_400),
                ft.Divider(color=ft.Colors.BLUE_GREY_50),
                ft.Row([
                    ft.Row([
                        ft.Container(width=10, height=10, bgcolor=ft.Colors.RED, shape=ft.BoxShape.CIRCLE),
                        ft.Text("Prestado", size=12, color=ft.Colors.BLUE_GREY_200)
                    ], spacing=5),
                    ft.ElevatedButton(
                        "Pedir", 
                        style=ft.ButtonStyle(bgcolor="#18314F", color=ft.Colors.WHITE, shape=ft.RoundedRectangleBorder(radius=8))
                    )
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
            ], spacing=8)
        )

        tarjeta_diccionario = ft.Container(
            width=260,
            bgcolor=ft.Colors.WHITE,
            border_radius=15,
            padding=20,
            shadow=ft.BoxShadow(blur_radius=5, color=ft.Colors.BLACK12),
            content=ft.Column([
                ft.Container(
                    content=ft.Text("LIBROS", size=10, color="#E040FB", weight=ft.FontWeight.BOLD),
                    bgcolor=ft.Colors.PURPLE_50,
                    padding=ft.Padding(left=8, top=4, right=8, bottom=4),
                    border_radius=5
                ),
                ft.Text("Diccionario Larousse", size=20, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK),
                ft.Text("Inglés-Español para la clase de\nidiomas.", size=14, color=ft.Colors.BLUE_GREY_400),
                ft.Divider(color=ft.Colors.BLUE_GREY_50),
                ft.Row([
                    ft.Row([
                        ft.Container(width=10, height=10, bgcolor=ft.Colors.GREEN, shape=ft.BoxShape.CIRCLE),
                        ft.Text("Disponible", size=12, color=ft.Colors.BLUE_GREY_200)
                    ], spacing=5),
                    ft.ElevatedButton(
                        "Pedir", 
                        style=ft.ButtonStyle(bgcolor="#18314F", color=ft.Colors.WHITE, shape=ft.RoundedRectangleBorder(radius=8))
                    )
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
            ], spacing=8)
        )

        return ft.Stack([
            ft.Column(
                controls=[
                    ft.Text(f"¡Hola, {nombre_usuario}! 👋", size=28, weight=ft.FontWeight.BOLD, color="#18314F"),
                    ft.Text("¿Qué necesitas pedir prestado hoy?", size=16, color="#18314F"),
                    ft.Container(height=20),
                    ft.Text("Objetos disponibles en tu escuela", size=20, weight=ft.FontWeight.BOLD, color="#18314F"),
                    ft.Container(height=10),
                    ft.Row([tarjeta_reglas, tarjeta_diccionario], spacing=15, scroll=ft.ScrollMode.AUTO)
                ],
                scroll=ft.ScrollMode.AUTO,
                expand=True
            ),
            # BOTÓN FLOTANTE QUE LLAMA A LA PANTALLA IMPORTADA
            ft.Container(
                content=ft.FloatingActionButton(
                    icon=ft.Icons.ADD,
                    bgcolor="#18314F",
                    content=ft.Text("Ofrecer / Solicitar", color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
                    width=160,
                    on_click=lambda _: ir_a_pantalla_formulario()
                ),
                bottom=20,
                right=20
            )
        ], expand=True)

    # Funciones para alternar el cuerpo dinámico
    def ir_a_pantalla_formulario():
        # Llamamos al componente externo importado pasándole la función para regresar
        contenido_dinamico.content = PublicarView(regresar_a_inicio=regresar_a_inicio)
        contenido_dinamico.update()

    def regresar_a_inicio():
        contenido_dinamico.content = obtener_pantalla_inicio()
        contenido_dinamico.update()

    # Pantallas de soporte
    def obtener_pantalla_chat():
        return ft.Container(
            alignment=ft.alignment.Center(),
            content=ft.Column([
                ft.Icon(ft.Icons.CHAT_BUBBLE_OUTLINE, size=60, color="#18314F"),
                ft.Text("Bandeja de Mensajes", size=22, weight=ft.FontWeight.BOLD, color="#18314F"),
                ft.Text("Próximamente podrás coordinar tus préstamos.", color="#18314F")
            ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER)
        )

    def obtener_pantalla_perfil():
        return ft.Container(
            alignment=ft.alignment.Center(),
            content=ft.Column([
                ft.Icon(ft.Icons.ACCOUNT_CIRCLE, size=80, color="#18314F"),
                ft.Text(nombre_usuario, size=24, weight=ft.FontWeight.BOLD, color="#18314F"),
                ft.Text("Estudiante del CETIS 146", size=16, color="#18314F"),
                ft.Container(height=20),
                ft.ElevatedButton(
                    "Cerrar Sesión", 
                    icon=ft.Icons.LOGOUT, 
                    on_click=lambda _: router_navigate("login"),
                    style=ft.ButtonStyle(color=ft.Colors.WHITE, bgcolor=ft.Colors.RED_600)
                )
            ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER)
        )

    def cambiar_pestana(e):
        index = e.control.selected_index
        if index == 0:
            contenido_dinamico.content = obtener_pantalla_inicio()
        elif index == 1:
            contenido_dinamico.content = obtener_pantalla_chat()
        elif index == 2:
            contenido_dinamico.content = obtener_pantalla_perfil()
        contenido_dinamico.update()

    contenido_dinamico.content = obtener_pantalla_inicio()

    # Barra Inferior institucional #18314F
    barra_navegacion = ft.NavigationBar(
        selected_index=0,
        bgcolor="#18314F", 
        indicator_color=ft.Colors.BLUE_GREY_100, 
        label_behavior=ft.NavigationBarLabelBehavior.ALWAYS_HIDE,
        on_change=cambiar_pestana,
        destinations=[
            ft.NavigationBarDestination(icon=ft.Icons.HOME_OUTLINED, selected_icon=ft.Icons.HOME, label="Inicio"),
            ft.NavigationBarDestination(icon=ft.Icons.CHAT_BUBBLE_OUTLINE, selected_icon=ft.Icons.CHAT_BUBBLE, label="Chat"),
            ft.NavigationBarDestination(icon=ft.Icons.PERSON_OUTLINED, selected_icon=ft.Icons.PERSON, label="Perfil"),
        ],
    )

    return ft.Container(
        expand=True,
        bgcolor=ft.Colors.BLUE_GREY_50,
        padding=ft.Padding(left=20, top=20, right=20, bottom=0),
        content=ft.Column(
            controls=[
                contenido_dinamico, 
                barra_navegacion     
            ],
            expand=True
        )
    )