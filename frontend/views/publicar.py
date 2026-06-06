import flet as ft

def PublicarView(regresar_a_inicio):
    # Campos de texto y selección con bordes azul marino #18314F
    txt_nombre = ft.TextField(
        label="Nombre del Objeto (Ej. Calculadora Casio)", 
        border_color="#18314F", 
        width=450
    )
    
    drop_tipo_accion = ft.Dropdown(
        label="¿Qué deseas hacer?",
        border_color="#18314F",
        width=450,
        options=[
            ft.dropdown.Option("Ofrecer (Prestar mi objeto a alguien)"),
            ft.dropdown.Option("Solicitar (Necesito que me presten esto)")
        ]
    )
    
    drop_categoria = ft.Dropdown(
        label="Categoría del material",
        border_color="#18314F",
        width=450,
        options=[
            ft.dropdown.Option("Útiles"),
            ft.dropdown.Option("Libros"),
            ft.dropdown.Option("Electrónicos"),
            ft.dropdown.Option("Otros")
        ]
    )
    
    txt_descripcion = ft.TextField(
        label="Breve descripción (Estado del objeto o para qué materia lo necesitas)", 
        border_color="#18314F", 
        multiline=True, 
        min_lines=3, 
        max_lines=4, 
        width=450
    )

    # Contenedor principal de la vista
    return ft.Container(
        expand=True,
        alignment=ft.alignment.center, # CORREGIDO: Todo en minúsculas y sin ()
        content=ft.Column([
            # Cabecera con botón de regreso
            ft.Row([
                ft.IconButton(
                    icon=ft.Icons.ARROW_BACK, 
                    icon_color="#18314F", 
                    on_click=lambda _: regresar_a_inicio()
                ),
                ft.Text("Nueva Publicación", size=24, weight=ft.FontWeight.BOLD, color="#18314F")
            ], alignment=ft.MainAxisAlignment.START, width=450),
            
            ft.Container(height=10),
            
            # Formulario
            txt_nombre,
            drop_tipo_accion,
            drop_categoria,
            txt_descripcion,
            
            ft.Container(height=15),
            
            # Botón para publicar
            ft.ElevatedButton(
                "Publicar en la Escuela",
                style=ft.ButtonStyle(
                    bgcolor="#18314F",
                    color=ft.Colors.WHITE,
                    padding=18,
                    shape=ft.RoundedRectangleBorder(radius=10)
                ),
                width=450,
                on_click=lambda _: regresar_a_inicio()
            )
        ], 
        alignment=ft.MainAxisAlignment.CENTER, 
        horizontal_alignment=ft.CrossAxisAlignment.CENTER, 
        spacing=15
        )
    )