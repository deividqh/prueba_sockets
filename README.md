# prueba_sockets

Prototipo de chat local en Python y Tkinter. La aplicación reúne **Cliente** y **Servidor** en dos pestañas de una misma ventana. Los formularios se dibujan con matrices de widgets de `ui_tk`.

El envío de prueba pasa el mensaje directamente entre las pestañas. Si adjuntas un archivo, el servidor muestra su nombre. La conexión TCP y la transferencia del contenido del archivo están pendientes.

## Instalación en Windows

Necesitas Python 3.13 con Tkinter. La aplicación se ha probado con Python 3.13.1 y Tk 8.6.15. Ejecuta los comandos de PowerShell desde la raíz del proyecto, donde están `dvdSockets/` y `requirements.txt`.

### 1. Preparar ui_tk

La aplicación importa `ui_tk` desde una copia local. Si ya tienes `ui_tk/ui_tk/row_draw.py`, pasa al siguiente paso. Para una instalación nueva, clona la librería con Git.

```powershell
git clone https://github.com/deividqh/ui_tk.git ui_tk
```

La carpeta exterior conserva el repositorio de la librería y la interior contiene el paquete Python. Git ignora `ui_tk/` en este proyecto, así que cada instalación necesita su propia copia.

### 2. Crear el entorno y arrancar

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe dvdSockets/main.py
```

El archivo de dependencias instala NumPy, pandas y Matplotlib, que `ui_tk` carga al importar `Nivel_2`. Para comprobar que Python tiene Tkinter, ejecuta `py -3.13 -m tkinter`. Debería abrirse una ventana de prueba.

## Probar el chat

1. En **Cliente**, escribe un mensaje, selecciona un archivo con **Adjuntar archivo** o haz ambas cosas.
2. Pulsa **Enviar prueba** o presiona **Intro** en el campo del mensaje. La aplicación abre **Servidor** y coloca el nuevo mensaje al principio de la lista.
3. Desmarca **Aceptar mensajes de prueba** y vuelve a intentar un envío. El cliente conserva el borrador hasta que vuelvas a activar la recepción y lo envíes.
4. Pulsa **Vaciar lista** para borrar los mensajes recibidos. El historial se guarda en memoria y se pierde al cerrar la aplicación.

## Estructura del proyecto

| Archivo | Función |
| --- | --- |
| [dvdSockets/main.py](dvdSockets/main.py) | Crea la ventana, las pestañas y el envío de prueba. |
| [dvdSockets/formularios.py](dvdSockets/formularios.py) | Define los controles y las matrices de Cliente y Servidor. |
| [over_main_FormClient.py](over_main_FormClient.py) y [over_main_FormServer.py](over_main_FormServer.py) | Abren la misma aplicación en la pestaña indicada. |
| [clienteChat.py](dvdSockets/clienteChat.py) y [servidorChat.py](dvdSockets/servidorChat.py) | Contienen los prototipos de comunicación TCP por consola. |
| [infoSocket.py](dvdSockets/infoSocket.py) | Reúne las utilidades de direcciones IP y puertos. |
