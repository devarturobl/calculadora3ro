Calculadora NiceGUI
===================

Aplicación web de calculadora hecha con Python y NiceGUI.

Iniciar en Windows (PowerShell):
  .venv\Scripts\activate
  python main.py

Iniciar desde bash:
  ./.venv/Scripts/python.exe main.py

Luego abre http://127.0.0.1:8080 en el navegador.

Operaciones soportadas: suma, resta, multiplicación, división, módulo,
paréntesis, signo y decimales. Para instalar dependencias en otro entorno:
  python -m pip install -r requirements.txt

Pruebas:
  ./.venv/Scripts/python.exe -m unittest discover -s tests -v
