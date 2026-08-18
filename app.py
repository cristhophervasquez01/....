import os
import tkinter as tk
from dotenv import load_dotenv

# Cargar las variables de entorno
load_dotenv()

# Obtener usuario y contraseña desde el archivo .env
USUARIO = os.getenv("APP_USER")
PASSWORD = os.getenv("APP_PASSWORD")


#  Capturar credenciales
def capturar_credenciales():
    usuario = entrada_usuario.get()
    contrasena = entrada_password.get()
    return usuario, contrasena


# Función 2: Validar credenciales
def validar_credenciales():
    usuario, contrasena = capturar_credenciales()

    if usuario == USUARIO and contrasena == PASSWORD:
        mostrar_mensaje(True)
    else:
        mostrar_mensaje(False)


# Función 3: Mostrar mensaje
def mostrar_mensaje(correcto):
    if correcto:
        etiqueta_resultado.config(
            text="Acceso correcto",
            fg="green"
        )
    else:
        etiqueta_resultado.config(
            text="Usuario o contraseña incorrectos",
            fg="red"
        )
    return

# Ventana 

ventana = tk.Tk()
ventana.title("Inicio de Sesión")
ventana.geometry("350x250")
ventana.resizable(True, False)

titulo = tk.Label(
    ventana,
    text="Validación de Credenciales",
    font=("Arial", 14, "bold")
)
titulo.pack(pady=10)

tk.Label(ventana, text="Usuario").pack()

entrada_usuario = tk.Entry(ventana, width=30)
entrada_usuario.pack(pady=5)

tk.Label(ventana, text="Contraseña").pack()

entrada_password = tk.Entry(ventana, width=30, show="*")
entrada_password.pack(pady=5)

boton = tk.Button(
    ventana,
    text="Iniciar sesión",
    command=validar_credenciales,
    width=18
)
boton.pack(pady=15)

etiqueta_resultado = tk.Label(
    ventana,
    text="",
    font=("Arial", 11, "bold")
)
etiqueta_resultado.pack()

ventana.mainloop()