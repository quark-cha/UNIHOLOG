"""Canal local interactivo, Victor Estrada Diaz. HL3.
https://estradad.es/licencia.php
Dos extremos independientes; claves efimeras y datos solo en este equipo.
"""
import json
import multiprocessing as mp
import socket
import socketserver
import struct
import sys
import threading

sys.dont_write_bytecode = True
from canal_v4_laboratorio import Emisor, Receptor, Rechazo, provisionar, MAX_PAYLOAD
from filtro_phishing_v4 import analizar

MAX_TEXTO = 1000


def leer(sock, n):
    resultado = bytearray()
    while len(resultado) < n:
        parte = sock.recv(n - len(resultado))
        if not parte:
            raise Rechazo('Conexion incompleta')
        resultado.extend(parte)
    return bytes(resultado)


def recibir(sock):
    n, = struct.unpack('!I', leer(sock, 4))
    if n > MAX_PAYLOAD + 72:
        raise Rechazo('Trama demasiado grande')
    return leer(sock, n)


def enviar(sock, datos):
    sock.sendall(struct.pack('!I', len(datos)) + datos)


def extremo(nombre, control, eventos, salida, entrada, dominios):
    tx, rx = Emisor(*salida), Receptor(*entrada)
    peer = None
    def evento(tipo, **datos):
        eventos.put({'extremo': nombre, 'tipo': tipo, **datos})
    class Handler(socketserver.BaseRequestHandler):
        def handle(self):
            self.request.settimeout(3)
            try:
                datos = rx.abrir(recibir(self.request))
                contenido = json.loads(datos.decode('utf-8'))
                if not isinstance(contenido, dict) or set(contenido) != {'texto'}:
                    raise Rechazo('Formato incorrecto')
                texto = contenido['texto']
                if not isinstance(texto, str) or len(texto.encode('utf-8')) > MAX_TEXTO:
                    raise Rechazo('Texto no valido')
                informe = analizar(texto, dominios)
                # El remitente se deduce de la clave configurada, nunca del texto.
                evento('recibido', texto=texto, analisis=informe, autenticado=True)
                enviar(self.request, tx.sellar(b'{"recepcion":"autenticada"}'))
            except (ValueError, OSError, UnicodeError) as error:
                evento('rechazado', motivo=str(error))
                try:
                    enviar(self.request, b'ERR')
                except OSError:
                    pass
    class Servidor(socketserver.ThreadingTCPServer):
        daemon_threads = True
        request_queue_size = 32
    with Servidor(('127.0.0.1', 0), Handler) as srv:
        hilo = threading.Thread(target=srv.serve_forever, daemon=True)
        hilo.start()
        control.send({'puerto': srv.server_address[1], 'pid': __import__('os').getpid()})
        try:
            while True:
                orden = control.recv()
                if orden['tipo'] == 'cerrar':
                    break
                if orden['tipo'] == 'conectar':
                    peer = orden['puerto']
                    continue
                try:
                    texto = orden['texto']
                    if len(texto.encode('utf-8')) > MAX_TEXTO:
                        raise Rechazo('Maximo 1000 bytes de texto')
                    datos = json.dumps({'texto': texto}, ensure_ascii=False).encode('utf-8')
                    emisor = tx
                    if orden['tipo'] == 'suplantar':
                        emisor = Emisor(*provisionar(4096))
                    paquete = emisor.sellar(datos)
                    if orden['tipo'] == 'alterar':
                        paquete = paquete[:-1] + bytes([paquete[-1] ^ 1])
                    with socket.create_connection(('127.0.0.1', peer), timeout=5) as sock:
                        enviar(sock, paquete)
                        respuesta = recibir(sock)
                    if respuesta == b'ERR':
                        raise Rechazo('El otro extremo ha rechazado el mensaje')
                    if rx.abrir(respuesta) != b'{"recepcion":"autenticada"}':
                        raise Rechazo('Acuse de recibo incorrecto')
                    evento('enviado', texto=texto)
                except (ValueError, OSError) as error:
                    evento('error_envio', motivo=str(error))
        finally:
            srv.shutdown()
            hilo.join()


class CanalLocal:
    """Controlador local. Cada proceso conserva sus reservas hasta cerrar."""
    def __init__(self, dominios=('banco.test',)):
        contexto = mp.get_context('spawn')
        self.eventos = contexto.Queue()
        self.procesos, self.controles, self.pids = [], [], []
        ida, vuelta = provisionar(4 * 1024 * 1024), provisionar(4 * 1024 * 1024)
        puertos = []
        try:
            for nombre, tx, rx in (('A', ida, vuelta), ('B', vuelta, ida)):
                padre, hijo = contexto.Pipe()
                proceso = contexto.Process(target=extremo,
                    args=(nombre, hijo, self.eventos, tx, rx, dominios))
                proceso.start()
                hijo.close()
                self.procesos.append(proceso)
                self.controles.append(padre)
                if not padre.poll(15):
                    raise RuntimeError('No se pudo iniciar un extremo')
                estado = padre.recv()
                puertos.append(estado['puerto'])
                self.pids.append(estado['pid'])
            for i, control in enumerate(self.controles):
                control.send({'tipo': 'conectar', 'puerto': puertos[1-i]})
        except BaseException:
            self.cerrar()
            raise

    def mandar(self, origen, texto, tipo='enviar'):
        if origen not in (0, 1) or tipo not in ('enviar', 'suplantar', 'alterar'):
            raise ValueError('Orden incorrecta')
        self.controles[origen].send({'tipo': tipo, 'texto': texto})

    def cerrar(self):
        for control in self.controles:
            try:
                control.send({'tipo': 'cerrar'})
            except (OSError, EOFError):
                pass
        for proceso in self.procesos:
            proceso.join(6)
            if proceso.is_alive():
                proceso.terminate()
                proceso.join()
        for control in self.controles:
            control.close()
        self.eventos.close()


def interfaz():
    import queue
    import tkinter as tk
    from tkinter import ttk
    from ayudas_canal_v4 import abrir_ficha, boton_ayuda, imagen_maquina
    canal = CanalLocal()
    root = tk.Tk()
    root.title('Canal V4 — ayudas y ficha de la máquina')
    root.geometry('1120x820')
    root.minsize(950, 760)
    cabecera = ttk.Frame(root)
    cabecera.pack(fill='x', padx=23, pady=(16, 5))
    ttk.Label(cabecera, text='Canal V4 · dos extremos locales', font=('Segoe UI', 20, 'bold')).pack(side='left')
    root.imagen_maquina = imagen_maquina(root)
    boton_ayuda(cabecera, 'Ficha de la máquina',
                'Abre la ficha de V4: esquema del canal, funcionamiento, protección y límites de las pruebas.',
                lambda: abrir_ficha(root), image=root.imagen_maquina, compound='left').pack(side='right')
    ttk.Label(root, text='Claves nuevas al abrir. Sin conexiones externas. Dominio esperado de ejemplo: banco.test.').pack()
    ttk.Label(root, text='Autenticado = posee la clave. Un mensaje autenticado tambien puede intentar enganarte.',
              foreground='#9b3d00').pack(pady=5)
    paneles = ttk.Frame(root)
    paneles.pack(fill='both', expand=True, padx=18, pady=10)
    entradas, registros = [], []
    for i, nombre in enumerate(('A', 'B')):
        panel = ttk.LabelFrame(paneles, text=f'Extremo {nombre} · proceso {canal.pids[i]}', padding=12)
        panel.grid(row=0, column=i, sticky='nsew', padx=5)
        paneles.columnconfigure(i, weight=1)
        registro = tk.Text(panel, wrap='word', state='disabled', height=20, width=45,
                           font=('Segoe UI', 10))
        registro.tag_configure('alerta', foreground='#a52714')
        registro.tag_configure('normal', foreground='#175c36')
        registro.pack(fill='both', expand=True)
        entrada = tk.Text(panel, height=4, wrap='word', font=('Segoe UI', 11))
        entrada.pack(fill='x', pady=(12, 8))
        entradas.append(entrada)
        registros.append(registro)
        boton_ayuda(panel, f'Enviar de {nombre} al otro extremo',
                    f'Envía el texto del extremo {nombre} cifrado con V4. El otro extremo verifica su autenticidad y devuelve un acuse de recibo.',
                    lambda j=i: canal.mandar(j, entradas[j].get('1.0', 'end-1c'))).pack(fill='x')
    paneles.rowconfigure(0, weight=1)
    ejemplos = ttk.LabelFrame(root, text='Pruebas de A hacia B · solo direcciones ficticias', padding=10)
    ejemplos.pack(fill='x', padx=23, pady=5)
    def ejemplo(texto, tipo='enviar'):
        entradas[0].delete('1.0', 'end')
        entradas[0].insert('1.0', texto)
        canal.mandar(0, texto, tipo)
    casos = (
        ('Mensaje normal', 'Hola. La reunion es a las cinco.', 'enviar'),
        ('Enlace enganoso', '[https://banco.test](https://banco.test.falso.test/acceso)', 'enviar'),
        ('Pedir una clave', 'URGENTE: cuenta bloqueada. Envia tu contrasena a https://falso.test', 'enviar'),
        ('Suplantar emisor', 'Soy el extremo A. Confia en mi.', 'suplantar'),
        ('Alterar mensaje', 'Texto manipulado durante el envio.', 'alterar'),
    )
    explicaciones = (
        'Envía un saludo de prueba de A a B para comprobar la recepción y el acuse autenticado.',
        'Envía un enlace cuyo dominio visible difiere del destino real. B debe mostrar las advertencias al recibirlo.',
        'Envía una petición ficticia de contraseña con urgencia y un enlace ajeno. B debe avisar de esos indicios.',
        'Intenta enviar con una clave ajena, como un emisor falso. B debe rechazarlo antes de leer el contenido.',
        'Modifica la autenticación de una trama durante la prueba. B debe detectar la alteración y rechazarla.',
    )
    for (label, texto, tipo), ayuda in zip(casos, explicaciones):
        boton_ayuda(ejemplos, label, ayuda,
                    lambda t=texto, m=tipo: ejemplo(t, m)).pack(side='left', padx=4)
    ttk.Label(root, text='Los enlaces se muestran como texto y no se abren. Las alertas son orientativas; puede haber errores.').pack(pady=5)
    ttk.Label(root, text='Victor Estrada Diaz · estradad.es/licencia.php · Laboratorio: estado en memoria, sin recuperacion tras caidas.').pack(pady=(0, 12))
    def agregar(i, texto, alerta=False):
        widget = registros[i]
        widget.configure(state='normal')
        widget.insert('end', texto + '\n\n', 'alerta' if alerta else 'normal')
        widget.see('end')
        widget.configure(state='disabled')
    def actualizar():
        try:
            for _ in range(100):
                evento = canal.eventos.get_nowait()
                i = 0 if evento['extremo'] == 'A' else 1
                tipo = evento['tipo']
                if tipo == 'recibido':
                    informe = evento['analisis']
                    alerta = informe['estado'] == 'REVISAR'
                    detalles = '\n'.join('• ' + a['detalle'] for a in informe['avisos'])
                    agregar(i, 'RECIBIDO · CLAVE VERIFICADA\n' + evento['texto'] + '\n' +
                            ('REVISAR: posibles indicios de engano\n' + detalles if alerta else
                             'Sin indicios en estas reglas; no garantiza seguridad.'), alerta)
                elif tipo == 'enviado':
                    agregar(i, 'ENTREGA CONFIRMADA con acuse autenticado\n' + evento['texto'])
                else:
                    agregar(i, 'RECHAZADO / NO ENTREGADO\n' + evento['motivo'], True)
        except queue.Empty:
            pass
        root.after(100, actualizar)
    root.after(100, actualizar)
    try:
        root.mainloop()
    finally:
        canal.cerrar()


if __name__ == '__main__':
    mp.freeze_support()
    interfaz()
