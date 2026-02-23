import flet as ft

def main(page: ft.Page):
    page.title = "Flet - estilos"
    page.window.min_width = 900
    page.window.min_height = 600
    # prueba descomentando la siguiente línea:
    # page.window.maximized = True

    # ── Estilos personalizados para cada texto ──────────────────────────

    # Texto 1 – "Arriba": estilo llamativo con fondo verde lima y texto oscuro
    estilo_texto1 = ft.TextStyle(
        bgcolor="#a8e063",        # verde lima
        color="#1a1a2e",          # azul muy oscuro (casi negro)
        weight=ft.FontWeight.BOLD,
        font_family="Verdana",
        size=32,
    )

    # Texto 2 – "Medio": estilo elegante con fondo naranja y texto blanco
    estilo_texto2 = ft.TextStyle(
        bgcolor="#f7971e",        # naranja cálido
        color="#ffffff",          # blanco
        weight=ft.FontWeight.W_600,
        font_family="Georgia",
        size=28,
        italic=True,
    )

    # Texto 3 – "Abajo": estilo moderno con fondo morado y texto amarillo
    estilo_texto3 = ft.TextStyle(
        bgcolor="#6a3093",        # morado profundo
        color="#ffe259",          # amarillo dorado
        weight=ft.FontWeight.BOLD,
        font_family="Courier New",
        size=30,
        decoration=ft.TextDecoration.UNDERLINE,
    )

    # ── Componentes ─────────────────────────────────────────────────────
    texto1 = ft.Text("Arriba", style=estilo_texto1)
    texto2 = ft.Text("Medio",  style=estilo_texto2)
    texto3 = ft.Text("Abajo",  style=estilo_texto3)

    page.add(texto1, texto2, texto3)


ft.app(target=main)