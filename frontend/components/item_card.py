import flet as ft

def ItemCard(title: str, description: str, category: str, is_available: bool, on_click_borrow=None):
    category_colors = {
        "Matemáticas": ft.Colors.BLUE_ACCENT,
        "Libros": ft.Colors.PURPLE_ACCENT,
        "Útiles": ft.Colors.GREEN_ACCENT,
    }
    badge_color = category_colors.get(category, ft.Colors.ORANGE_ACCENT)

    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Container(
                    content=ft.Text(category.upper(), size=10, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                    bgcolor=badge_color,
                    padding=ft.Padding(left=8, top=4, right=8, bottom=4),
                    border_radius=5,
                ),
                ft.Text(title, size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_GREY_900),
                ft.Text(description, size=14, color=ft.Colors.BLUE_GREY_500, max_lines=2, overflow=ft.TextOverflow.ELLIPSIS),
                
                ft.Divider(height=1, color=ft.Colors.BLUE_GREY_100),
                
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Row([
                            # CORRECCIÓN AQUÍ: Quitamos 'name=' y pasamos ft.Icons.CIRCLE directo
                            ft.Icon(
                                ft.Icons.CIRCLE, 
                                color=ft.Colors.GREEN if is_available else ft.Colors.RED, 
                                size=12
                            ),
                            ft.Text(
                                "Disponible" if is_available else "Prestado", 
                                size=12, 
                                weight=ft.FontWeight.W_500
                            )
                        ]),
                        # CORRECCIÓN: El texto "Pedir" va directo sin 'text='
                        ft.ElevatedButton(
                            "Pedir",
                            style=ft.ButtonStyle(
                                bgcolor=ft.Colors.BLUE_600,
                                color=ft.Colors.WHITE,
                                shape=ft.RoundedRectangleBorder(radius=8),
                            ),
                            disabled=not is_available,
                            on_click=on_click_borrow
                        )
                    ]
                )
            ],
            spacing=10,
        ),
        width=250,
        padding=15,
        bgcolor=ft.Colors.WHITE,
        border_radius=12,
        shadow=ft.BoxShadow(
            blur_radius=10,
            color=ft.Colors.with_opacity(0.05, ft.Colors.BLACK),
            offset=ft.Offset(0, 4)
        )
    )