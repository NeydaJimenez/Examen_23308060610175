import flet as ft

def main(page: ft.Page):
    page.title = "Registro de Participantes"
    page.padding = 20
    page.scroll = ft.ScrollMode.AUTO

    nombre = ft.TextField(label="Nombre Completo")
    correo = ft.TextField(label="Correo Electronico")

    taller = ft.Dropdown(
        label="Taller de interes",
        options=[
            ft.dropdown.Option("Python Para Principiantes"),
            ft.dropdown.Option("Flet Intermedio"),
            ft.dropdown.Option("Analisis de Datos con Pandas"),
        ],
    )

    pago = ft.RadioGroup(
        value="Pago Completo",
        content=ft.Column(
            [
                ft.Radio(value="Pago Completo", label="Pago Completo"),
                ft.Radio(value="Pago por Cuotas", label="Pago por Cuotas"),
            ]
        ),
    )

    requiere = ft.Checkbox(label="Requiere Computadora Portatil", value=False)

    nivel_t = ft.Text("Nivel 1")

    def cambiar(e):
        nivel_t.value = f"Nivel {int(e.control.value)}"
        page.update()

    nivel_slider = ft.Slider(
        min=1,
        max=5,
        divisions=4,
        value=1,
        label="{value}",
        on_change=cambiar,
    )

    resumen = ft.Text("", size=16, color=ft.Colors.BLUE_900)

    def mostrar(e):
        portatil = "SI" if requiere.value else "NO"

        resumen.value = f"""
            -Ficha del Participante-
            1.Nombre: {nombre.value}
            2.Email: {correo.value}
            3.Taller: {taller.value}
            4.Pago: {pago.value}
            5.Requiere Portatil: {portatil}
            6.Nivel de Experiencia: {int(nivel_slider.value)}
            -Gracias por su Registro-"""
        page.update()

    boton = ft.ElevatedButton(
        "Mostrar Ficha del Participante",
        bgcolor=ft.Colors.GREY_600,
        color=ft.Colors.WHITE,
        on_click=mostrar,
    )

    titulo = ft.Text(
        "Registro de Participantes",
        size=30,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER,
    )

    page.add(
        ft.Column(
            [
                ft.Row([titulo], alignment=ft.MainAxisAlignment.CENTER),
                nombre,
                correo,
                taller,
                ft.Text("Modalidad de Pago"),
                pago,
                requiere,
                nivel_t,
                nivel_slider,
                ft.Row([boton], alignment=ft.MainAxisAlignment.CENTER),
                resumen,
            ],
            spacing=15,
        )
    )

ft.app(target=main)