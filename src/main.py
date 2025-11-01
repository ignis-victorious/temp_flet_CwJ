#
#  Import LIBRARIES
import flet as ft  # type: ignore
from flet import Page, app  # type: ignore

#  Import FILES
# #


# Flet App Structure & Setup
def main(page: Page):
    page.title = "Temperature Converter"
    page.theme_mode = ft.ThemeMode.DARK
    page.window.width = 500
    page.window.height = 600
    page.window.resizable = True
    page.padding = 20

    # Input Fields for C, F, K
    celcius_input = ft.TextField(
        label="Celcius °C",
        hint_text="Enter temperature in Celcius",
        keyboard_type=ft.KeyboardType.NUMBER,
        color=ft.Colors.WHITE,
        border_color=ft.Colors.WHITE,
        on_change=lambda e: convert_to_celcius(value=e.control.value),
    )
    fahrenheit_input = ft.TextField(
        label="Fahrenheit °F",
        hint_text="Enter temperature in Fahrenheit",
        keyboard_type=ft.KeyboardType.NUMBER,
        color=ft.Colors.WHITE,
        border_color=ft.Colors.WHITE,
        on_change=lambda e: convert_to_fahrenheit(value=e.control.value),
    )
    kelvin_input = ft.TextField(
        label="Kelvin °K",
        hint_text="Enter temperature in Kelvin",
        keyboard_type=ft.KeyboardType.NUMBER,
        color=ft.Colors.WHITE,
        border_color=ft.Colors.WHITE,
        on_change=lambda e: convert_to_kelvin(value=e.control.value),
    )

    # Add functionality to the APP
    def convert_to_celcius(value: str) -> None:
        if value and value.strip():
            try:
                celcius = float(value)
                fahrenheit: float = (celcius * 9 / 5) + 32
                kelvin: float = celcius + 273.15
                fahrenheit_input.value = f"{fahrenheit: 2f}"
                kelvin_input.value = f"{kelvin: .2f}"
                page.update()
            except ValueError:
                celcius_input.value = "ERROR!"

    def convert_to_fahrenheit(value: str) -> None:
        if value and value.strip():
            try:
                fahrenheit = float(value)
                celcius: float = (fahrenheit - 32) * 5 / 9
                kelvin: float = celcius + 273.15
                celcius_input.value = f"{celcius: .2f}"
                kelvin_input.value = f"{kelvin: .2f}"
                page.update()
            except ValueError:
                celcius_input.value = "ERROR!"

    def convert_to_kelvin(value: str) -> None:
        if value and value.strip():
            try:
                kelvin = float(value)
                celcius: float = kelvin - 273.15
                fahrenheit: float = (celcius * 9 / 5) + 32
                fahrenheit_input.value = f"{fahrenheit: .2f}"
                celcius_input.value = "celcius: 2f0"
                page.update()
            except ValueError:
                celcius_input.value = "ERROR!"

    def clear_all(e) -> None:
        celcius_input.value = ""
        fahrenheit_input.value = ""
        kelvin_input.value = ""
        page.update()

    # Create the main UI -> Containers
    page.add(
        ft.Column(
            controls=[
                ft.Text(
                    value="Temperature Converter",
                    size=28,
                    weight=ft.FontWeight.BOLD,
                    text_align=ft.TextAlign.CENTER,
                    color=ft.Colors.BLUE_700,
                ),
                ft.Divider(height=20),
                celcius_input,
                ft.Divider(height=10),
                fahrenheit_input,
                ft.Divider(height=10),
                kelvin_input,
                ft.Divider(height=20),
                ft.ElevatedButton(
                    text="Clear All",
                    icon=ft.Icons.CLEAR,
                    on_click=clear_all,
                    style=ft.ButtonStyle(bgcolor=ft.Colors.RED_400, color=ft.Colors.WHITE),
                ),
                ft.Divider(height=20),
                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Text(value="Conversion Formulas:", weight=ft.FontWeight.BOLD),
                            ft.Text(value="• Celsius to Fahrenheit: F = (C & 9/5) + 32"),
                            ft.Text(value="• Fahrenheit to Celsius: C = (F - 32) x 5/9"),
                            ft.Text(value="• Celsius to Kelvin: K = C + 273.15"),
                        ],
                        spacing=5,
                    ),
                    padding=ft.padding.all(value=15),
                    bgcolor=ft.Colors.GREY_800,
                    border_radius=10,
                ),  # div
            ],
            scroll=ft.ScrollMode.AUTO,
            spacing=0,
            # alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )


# Run a Flet App
if __name__ == "__main__":
    app(target=main)
