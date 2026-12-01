from nicegui import ui

from calculator import calculate


state = {"expression": ""}


@ui.page("/")
def calculator_page():
    ui.add_head_html(
        """
        <style>
          body { background: #0b1020; color: #edf2ff; }
          .calc-card { width: min(390px, calc(100vw - 32px)); }
          .calc-key { height: 62px; font-size: 1.25rem; font-weight: 600; }
          .calc-key .q-btn__content { width: 100%; }
        </style>
        """
    )
    with ui.column().classes("w-full min-h-screen items-center justify-center p-4"):
        with ui.card().classes("calc-card bg-[#151c30] rounded-3xl p-6 shadow-2xl"):
            ui.label("CALCULADORA").classes(
                "text-xs tracking-[0.3em] text-blue-300 font-bold mb-4"
            )
            display = ui.input(value="0").props(
                "readonly borderless input-class='text-right text-4xl font-light text-white'"
            ).classes("w-full mb-5")
            display.style(
                "background:#0d1425;border-radius:16px;padding:18px 14px;min-height:86px"
            )

            def refresh():
                display.value = state["expression"] or "0"

            def press(key):
                if key == "AC":
                    state["expression"] = ""
                elif key == "⌫":
                    state["expression"] = state["expression"][:-1]
                elif key == "=":
                    if state["expression"]:
                        state["expression"] = calculate(state["expression"])
                elif key == "±":
                    current = state["expression"]
                    if current.startswith("-"):
                        state["expression"] = current[1:]
                    elif current:
                        state["expression"] = "-" + current
                else:
                    if state["expression"] == "Error":
                        state["expression"] = ""
                    state["expression"] += key
                refresh()

            keys = [
                [("AC", "#26324b", "#ffb86b"), ("⌫", "#26324b", "#ffb86b"), ("%", "#26324b", "#ffb86b"), ("÷", "#2563eb", "white")],
                [("7", "#202a40", "white"), ("8", "#202a40", "white"), ("9", "#202a40", "white"), ("×", "#2563eb", "white")],
                [("4", "#202a40", "white"), ("5", "#202a40", "white"), ("6", "#202a40", "white"), ("−", "#2563eb", "white")],
                [("1", "#202a40", "white"), ("2", "#202a40", "white"), ("3", "#202a40", "white"), ("+", "#2563eb", "white")],
                [("±", "#202a40", "white"), ("0", "#202a40", "white"), (".", "#202a40", "white"), ("=", "#f97316", "white")],
            ]
            with ui.grid(columns=4).classes("w-full gap-3"):
                for row in keys:
                    for label, background, foreground in row:
                        value = {"÷": "/", "×": "*", "−": "-"}.get(label, label)
                        ui.button(label, on_click=lambda value=value: press(value)).classes(
                            "calc-key w-full rounded-2xl"
                        ).style(f"background:{background};color:{foreground}")
            ui.label("Diseñada para cálculos rápidos").classes(
                "text-xs text-slate-500 text-center w-full mt-5"
            )


ui.run(title="Calculadora", host="127.0.0.1", port=8080, reload=False)
