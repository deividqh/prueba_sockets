import tkinter as tk
from pathlib import Path
from tkinter import ttk

from ui_tk.ui_tk.row_draw import Nivel_2


class FormularioCliente:
    def __init__(self, contenedor, enviar):
        # ■ CLIENTE - Widgets
        self.form = Nivel_2(contenedor, shape="7x2", padx=12, pady=8)
        frame = self.form.frame
        self.mensaje = self.form.my_entry(texto_label="Mensaje", posicion_label="n")
        self.archivo = self.form.my_file_dialog(texto_boton="Adjuntar archivo")
        self.estado = ttk.Label(frame, text="Prueba local. Solo se muestra el nombre del archivo.")
        self.btn_enviar = ttk.Button(frame, text="Enviar prueba", command=enviar)
        btn_limpiar = ttk.Button(frame, text="Limpiar", command=self.limpiar)

        # ■ MATRIZ - El mensaje y el selector ocupan las 2 columnas
        self.form.draw([
            [self.mensaje, "+"],
            [12],
            [self.archivo, "+"],
            [12],
            [self.btn_enviar, btn_limpiar],
            [12],
            [self.estado, "+"],
        ])

        self.mensaje.entry.bind("<Return>", lambda event: enviar())

    def limpiar(self):
        self.mensaje.limpiar()
        self.archivo.limpiar()
        self.estado.config(text="Prueba local. Solo se muestra el nombre del archivo.")
        self.mensaje.entry.focus_set()

    def preparar_mensaje(self):
        # ■ Para la prueba local solo muestro el nombre del archivo
        texto = self.mensaje.get_valor().strip()
        ruta = self.archivo.get_valor().strip()
        if ruta:
            archivo = Path(ruta)
            if not archivo.is_file():
                self.estado.config(text="Selecciona un archivo válido.")
                return ""
            texto = f"{texto}  [Archivo: {archivo.name}]".strip()
        if not texto:
            self.estado.config(text="Escribe un mensaje o adjunta un archivo.")
        return texto


class FormularioServidor:
    def __init__(self, contenedor):
        # ■ SERVIDOR - Recepción de mensajes de prueba
        self.form = Nivel_2(contenedor, shape="4x2", padx=12, pady=8)
        frame = self.form.frame
        self.activo = tk.BooleanVar(master=frame, value=True)
        chk_activo = ttk.Checkbutton(frame, text="Aceptar mensajes de prueba", variable=self.activo)
        self.mensajes = self.form.my_listbox(b_botones_cursor=False)
        btn_vaciar = ttk.Button(frame, text="Vaciar lista", command=self.mensajes.limpiar)
        lbl_mensajes = ttk.Label(frame, text="Mensajes recibidos (más recientes primero)")

        # ■ MATRIZ - La lista se expande al cambiar el tamaño de la ventana
        self.form.draw([
            [chk_activo, btn_vaciar],
            [12],
            [lbl_mensajes, "+"],
            [self.mensajes, "+"],
        ])

    def recibir(self, mensaje):
        self.mensajes.set_datos([mensaje, *self.mensajes.get_datos()])
