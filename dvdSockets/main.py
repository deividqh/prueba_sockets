import sys
import tkinter as tk
from pathlib import Path

# ■ Al ejecutar dvdSockets/main.py directamente, añado la raíz de sockets
if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from ui_tk.ui_tk.pestanas_dicc import Pestanas_by_Step
from dvdSockets.formularios import FormularioCliente, FormularioServidor


class Chat:
    def __init__(self, ventana, inicio="cliente"):
        # ■ PESTAÑAS - Navegación libre entre Cliente y Servidor
        ventana.title("Chat local - Prueba de formularios")
        titulos = {"cliente": "Cliente", "servidor": "Servidor"}
        self.tabs = Pestanas_by_Step(ventana, titulos, mode_step=False)
        self.tabs.pack(fill="both", expand=True, padx=10, pady=10)

        self.cliente = FormularioCliente(self.tabs.get_p("cliente"), self.enviar)
        self.servidor = FormularioServidor(self.tabs.get_p("servidor"))
        self.tabs.notebook.select(self.tabs.get_p(inicio))

    def enviar(self):
        # ■ PRUEBA LOCAL - Paso el mensaje de una pestaña a la otra
        if not self.servidor.activo.get():
            self.cliente.estado.config(text="Activa la recepción en la pestaña Servidor.")
            return

        mensaje = self.cliente.preparar_mensaje()
        if mensaje:
            self.servidor.recibir(mensaje)
            self.cliente.limpiar()
            self.tabs.notebook.select(self.tabs.get_p("servidor"))


def main(inicio="cliente"):
    ventana = tk.Tk()
    Chat(ventana, inicio)
    ventana.mainloop()


if __name__ == "__main__":
    main()
