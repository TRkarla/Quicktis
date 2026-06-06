import flet as ft
# CAMBIA ESTA LÍNEA:
from backend.database import guardar_usuario_db

def LoginView(router_navigate):
    # Campos de texto tradicionales con propiedad color para máxima legibilidad
    nombre_input = ft.TextField(
        label="Nombre de Usuario", 
        prefix_icon=ft.Icons.PERSON, 
        border_radius=8,
        color=ft.Colors.BLACK
    )
    
    edad_input = ft.TextField(
        label="Edad", 
        prefix_icon=ft.Icons.CAKE, 
        keyboard_type=ft.KeyboardType.NUMBER, 
        border_radius=8,
        max_length=2,
        color=ft.Colors.BLACK
    )
    
    # Campo de contraseña (se bloquea o actualiza automáticamente según el No. de Control)
    contrasena_input = ft.TextField(
        label="Contraseña (Primeros 4 dígitos del No. de Control)",
        prefix_icon=ft.Icons.LOCK,
        border_radius=8,
        password=True,
        can_reveal_password=True, # Permite al alumno ver lo que se autogeneró pulsando el ojo
        read_only=True, # Evita que el alumno escriba algo diferente por error
        color=ft.Colors.BLACK,
        hint_text="Se generará automáticamente..."
    )
    
    # Función que detecta los cambios en tiempo real del Número de Control
    def actualizar_contrasena(e):
        valor_control = num_control_input.value if num_control_input.value else ""
        # Tomamos los primeros 4 caracteres que vaya escribiendo
        contrasena_autogenerada = valor_control[:4]
        contrasena_input.value = contrasena_autogenerada
        contrasena_input.update()

    # Campo Número de Control configurado con el evento on_change
    num_control_input = ft.TextField(
        label="Número de Control (Ver credencial)", 
        prefix_icon=ft.Icons.CARD_MEMBERSHIP, 
        keyboard_type=ft.KeyboardType.NUMBER,
        border_radius=8,
        max_length=14,
        color=ft.Colors.BLACK,
        on_change=actualizar_contrasena # Ejecuta la función cada que el alumno presiona una tecla
    )
    
    # Selectores desplegables
    semestre_dropdown = ft.Dropdown(
        label="Semestre",
        border_radius=8,
        expand=True,
        color=ft.Colors.BLACK,
        options=[
            ft.dropdown.Option("1° Semestre"),
            ft.dropdown.Option("2° Semestre"),
            ft.dropdown.Option("3° Semestre"),
            ft.dropdown.Option("4° Semestre"),
            ft.dropdown.Option("5° Semestre"),
            ft.dropdown.Option("6° Semestre"),
        ]
    )
    
    especialidad_dropdown = ft.Dropdown(
        label="Especialidad",
        border_radius=8,
        color=ft.Colors.BLACK,
        options=[
            ft.dropdown.Option("Ciencia de Datos"),
            ft.dropdown.Option("Programación"),
            ft.dropdown.Option("Mantenimiento Industrial"),
            ft.dropdown.Option("Recursos Humanos"),
            ft.dropdown.Option("Gericultura"),
            ft.dropdown.Option("Enfermería"),
            ft.dropdown.Option("Programación de la tarde"),
        ]
    )

    def registrar_usuario(e):
        # Limpiar mensajes de error previos
        nombre_input.error_text = None
        edad_input.error_text = None
        num_control_input.error_text = None
        
        # 1. Validar nombre
        if not nombre_input.value:
            nombre_input.error_text = "El nombre es obligatorio"
            nombre_input.update()
            return
            
        # 2. Validar edad (Límite estricto de 14 a 19 años)
        valor_edad = edad_input.value if edad_input.value else ""
        if not valor_edad.isdigit():
            edad_input.error_text = "Ingresa un número"
            edad_input.update()
            return
            
        edad_int = int(valor_edad)
        if edad_int < 14 or edad_int > 19:
            edad_input.error_text = "La edad para usarla debe ser de 14 a 19 años"
            edad_input.update()
            return
            
        # 3. Validar de forma estricta los 14 dígitos del número de control
        valor_control = num_control_input.value if num_control_input.value else ""
        if len(valor_control) != 14 or not valor_control.isdigit():
            num_control_input.error_text = "Deben ser exactamente 14 números"
            num_control_input.update()
            return
        
        # Guardamos la contraseña final validada
        password_final = contrasena_input.value
        
        # ========================================================
        # AQUÍ SE AGREGA LA LLAMADA DIRECTA A LA BASE DE DATOS:
        # ========================================================
        exito = guardar_usuario_db(
            num_control=valor_control,
            nombre=nombre_input.value,
            semestre=semestre_dropdown.value if semestre_dropdown.value else "",
            especialidad=especialidad_dropdown.value if especialidad_dropdown.value else "",
            edad=edad_int,
            contrasena=password_final
        )
        
        if exito:
            print(f"Registro exitoso en DB -> Nombre: {nombre_input.value}")
            if router_navigate:
                router_navigate("dashboard", nombre_usuario=nombre_input.value)
        else:
            num_control_input.error_text = "Este número de control ya está registrado"
            num_control_input.update()
        # ========================================================

    # Contenedor del Formulario
    form_registro = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text("Registro de Estudiante", size=26, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
                ft.Container(height=5), 
                nombre_input,
                ft.Row([semestre_dropdown, ft.Container(content=edad_input, width=140)], spacing=10),
                especialidad_dropdown,
                num_control_input,
                contrasena_input, 
                ft.Container(height=10),
                ft.ElevatedButton(
                    content=ft.Text("Comenzar a usar Quicktis", color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
                    bgcolor=ft.Colors.BLUE_600,
                    style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)),
                    width=float("inf"),
                    on_click=registrar_usuario
                )
            ],
            spacing=15,
        ),
        bgcolor=ft.Colors.WHITE,
        padding=30,
        border_radius=16,
        width=450,
        shadow=ft.BoxShadow(
            blur_radius=15,
            color=ft.Colors.with_opacity(0.1, ft.Colors.BLACK),
            offset=ft.Offset(0, 5)
        )
    )

    return ft.Container(
        expand=True,
        bgcolor=ft.Colors.BLUE_GREY_50,
        alignment=ft.Alignment(0, 0),
        content=form_registro
    )