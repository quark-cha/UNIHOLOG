"""Ayudas y ficha de la interfaz local. Victor Estrada Diaz, HL3.
https://estradad.es/licencia.php
"""
import tkinter as tk
from tkinter import ttk


class AyudaBoton:
    """Recuadro sobre el boton, tambien accesible al recibir foco con Tab."""
    def __init__(self, boton, texto):
        self.boton, self.texto = boton, texto
        self.pendiente = None
        self.ventana = None
        boton.bind('<Enter>', self.programar, add='+')
        boton.bind('<FocusIn>', self.programar, add='+')
        for evento in ('<Leave>', '<FocusOut>', '<ButtonPress>', '<Escape>', '<Destroy>'):
            boton.bind(evento, self.ocultar, add='+')

    def programar(self, _evento=None):
        self.ocultar()
        self.pendiente = self.boton.after(450, self.mostrar)

    def mostrar(self):
        self.pendiente = None
        if not self.boton.winfo_exists():
            return
        ventana = self.ventana = tk.Toplevel(self.boton)
        ventana.overrideredirect(True)
        ventana.attributes('-topmost', True)
        tk.Label(ventana, text=self.texto, wraplength=340, justify='left',
                 background='#fff8d8', foreground='#252525', relief='solid',
                 borderwidth=1, padx=12, pady=9, font=('Segoe UI', 10)).pack()
        ventana.update_idletasks()
        ancho, alto = ventana.winfo_reqwidth(), ventana.winfo_reqheight()
        x = self.boton.winfo_rootx() + (self.boton.winfo_width() - ancho) // 2
        y = self.boton.winfo_rooty() - alto - 8
        x = max(0, min(x, self.boton.winfo_screenwidth() - ancho))
        if y < 0:
            y = self.boton.winfo_rooty() + self.boton.winfo_height() + 8
        ventana.geometry(f'+{x}+{y}')

    def ocultar(self, _evento=None):
        if self.pendiente is not None:
            self.boton.after_cancel(self.pendiente)
            self.pendiente = None
        if self.ventana is not None:
            self.ventana.destroy()
            self.ventana = None


def boton_ayuda(parent, texto, ayuda, command, **kwargs):
    boton = ttk.Button(parent, text=texto, command=command, **kwargs)
    boton.ayuda_contextual = AyudaBoton(boton, ayuda)
    return boton


def imagen_maquina(parent):
    """Icono esquematico dibujado localmente, no fotografia de hardware."""
    imagen = tk.PhotoImage(master=parent, width=32, height=32)
    imagen.put('#173b56', to=(7, 7, 25, 25))
    imagen.put('#e9f5ff', to=(10, 10, 22, 22))
    for pos in (10, 15, 20):
        for rect in ((pos, 3, pos+2, 7), (pos, 25, pos+2, 29),
                     (3, pos, 7, pos+2), (25, pos, 29, pos+2)):
            imagen.put('#173b56', to=rect)
    imagen.put('#278354', to=(13, 13, 19, 19))
    return imagen


def abrir_ficha(root):
    anterior = getattr(root, '_ficha_v4', None)
    if anterior is not None and anterior.winfo_exists():
        anterior.deiconify()
        anterior.lift()
        return
    ficha = root._ficha_v4 = tk.Toplevel(root)
    ficha.title('Ficha de la máquina V4 · canal local')
    ficha.geometry('780x650')
    ficha.minsize(740, 630)
    ficha.transient(root)
    ttk.Label(ficha, text='Máquina V4 · ficha del canal',
              font=('Segoe UI', 18, 'bold')).pack(padx=20, pady=(20, 6), anchor='w')
    ttk.Label(ficha, text='Autor: Víctor Estrada Díaz · Implementación convencional en Python').pack(padx=20, anchor='w')
    dibujo = tk.Canvas(ficha, width=730, height=180, bg='#f4f7fa', highlightthickness=0)
    dibujo.pack(padx=20, pady=18, fill='x')
    for x, nombre in ((25, 'Extremo A'), (480, 'Extremo B')):
        dibujo.create_rectangle(x, 22, x+215, 150, fill='white', outline='#173b56', width=2)
        dibujo.create_text(x+107, 45, text=nombre, font=('Segoe UI', 13, 'bold'), fill='#173b56')
        dibujo.create_text(x+107, 92, text='Preparar circuito V4\nUn disparo por bloque\nCifrar / descifrar',
                            font=('Segoe UI', 11), fill='#252525')
    dibujo.create_line(250, 72, 470, 72, arrow='both', width=2, fill='#278354')
    dibujo.create_text(360, 103, text='TCP local · 127.0.0.1\nClaves + autenticación',
                        font=('Segoe UI', 10), fill='#173b56')
    contenido = (
        ('Qué ejecuta V4', 'Operaciones NOT por bit, en bloques de hasta 32 bytes. Cada bloque tiene su propia preparación y un único disparo.'),
        ('Protección del canal', 'Claves de un solo uso y HMAC-SHA256. La gestión de claves y la autenticación son componentes exteriores a V4.'),
        ('Avisos de phishing', 'Reglas locales tras autenticar y descifrar. Revisan enlaces engañosos y menciones de secretos o urgencia. Pueden equivocarse.'),
        ('Sesión de laboratorio', 'Dos procesos en este equipo. Claves nuevas al abrir; estado e historial en memoria. Máximo 1000 bytes de texto y 4 MiB de clave por sentido.'),
        ('Alcance comprobado', 'Comunicación local y casos preparados. No certifica seguridad general ni una ventaja criptográfica exclusiva de V4.'),
    )
    for titulo, texto in contenido:
        bloque = ttk.Frame(ficha)
        bloque.pack(fill='x', padx=20, pady=5)
        ttk.Label(bloque, text=titulo, width=23, font=('Segoe UI', 10, 'bold')).pack(side='left', anchor='n')
        ttk.Label(bloque, text=texto, wraplength=500, justify='left').pack(side='left', fill='x', expand=True)
    ttk.Label(ficha, text='Esquema de software · Código HL3 · Textos CC BY-NC-SA 4.0\nestradad.es/licencia.php',
              justify='left').pack(padx=20, pady=12, anchor='w')
    boton_ayuda(ficha, 'Cerrar ficha', 'Cierra esta ficha y vuelve al canal.', ficha.destroy).pack(pady=(0, 16))
    ficha.bind('<Escape>', lambda _e: ficha.destroy())
