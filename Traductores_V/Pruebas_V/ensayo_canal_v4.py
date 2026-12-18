"""Dos procesos V4 por TCP exclusivamente local. Victor Estrada Diaz, HL3.
https://estradad.es/licencia.php
Datos sinteticos y claves efimeras. No acepta destinos ni claves externas.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
import multiprocessing as mp
from pathlib import Path
import socket
import socketserver
import struct
import sys
import threading
import time

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from canal_v4_laboratorio import (Emisor, Receptor, Rechazo, HEADER,
                                  MAX_PAYLOAD, provisionar, resumen,
                                  transformar_v4)

LIMITE = HEADER.size + MAX_PAYLOAD + 32


def leer(sock, n):
    resultado = bytearray()
    while len(resultado) < n:
        parte = sock.recv(n - len(resultado))
        if not parte:
            raise Rechazo('Conexion truncada')
        resultado.extend(parte)
    return bytes(resultado)


def recibir(sock):
    n, = struct.unpack('!I', leer(sock, 4))
    if n > LIMITE:
        raise Rechazo('Trama demasiado grande')
    return leer(sock, n)


def enviar(sock, datos):
    sock.sendall(struct.pack('!I', len(datos)) + datos)


def servidor(control, ida, vuelta):
    rx, tx = Receptor(*ida), Emisor(*vuelta)
    class Handler(socketserver.BaseRequestHandler):
        def handle(self):
            self.request.settimeout(2)
            try:
                datos = rx.abrir(recibir(self.request))
                enviar(self.request, tx.sellar(resumen(datos)))
            except (Rechazo, OSError):
                try:
                    enviar(self.request, b'ERR')
                except OSError:
                    pass
    class Servidor(socketserver.ThreadingTCPServer):
        daemon_threads = True
        request_queue_size = 64
    with Servidor(('127.0.0.1', 0), Handler) as srv:
        hilo = threading.Thread(target=srv.serve_forever, daemon=True)
        hilo.start()
        control.send((srv.server_address[1], __import__('os').getpid()))
        control.recv()
        srv.shutdown()
        hilo.join()


def ejecutar(mensajes=1000, trabajadores=8, exhaustivo=False):
    if not 1 <= mensajes <= 10000 or not 1 <= trabajadores <= 32:
        raise ValueError('Limites: 1..10000 mensajes, 1..32 trabajadores')
    inicio = time.perf_counter()
    ida = provisionar((mensajes + 100) * 600)
    vuelta = provisionar((mensajes + 100) * 80)
    tx, rx = Emisor(*ida), Receptor(*vuelta)
    contexto = mp.get_context('spawn')
    padre, hijo = contexto.Pipe()
    proceso = contexto.Process(target=servidor, args=(hijo, ida, vuelta))
    proceso.start()
    if not padre.poll(30):
        proceso.terminate()
        proceso.join()
        raise RuntimeError('El receptor no arranco')
    puerto, pid = padre.recv()
    rechazados = 0
    def intercambio(paquete):
        with socket.create_connection(('127.0.0.1', puerto), timeout=20) as sock:
            enviar(sock, paquete)
            respuesta = recibir(sock)
        if respuesta == b'ERR':
            raise Rechazo('Rechazado por receptor')
        return rx.abrir(respuesta)
    def probar(datos):
        paquete = tx.sellar(datos)
        assert intercambio(paquete) == resumen(datos)
        return paquete
    def rechazo(paquete):
        nonlocal rechazados
        try:
            intercambio(paquete)
        except Rechazo:
            rechazados += 1
        else:
            raise AssertionError('Aceptado un ataque')
    try:
        for datos in (b'', 'Mensaje sintetico: comunicacion V4, \u00f1.'.encode(),
                      bytes(range(256)), bytes(range(256)) * 8):
            probar(datos)
        paquete = probar(b'ataques sinteticos')
        rechazo(paquete)  # repeticion
        nuevo = tx.sellar(b'mensaje que debe llegar despues de los ataques')
        for indice in range(len(nuevo)):
            alterado = bytearray(nuevo)
            alterado[indice] ^= 1
            rechazo(bytes(alterado))
        rechazo(nuevo[:-1])
        rechazo(nuevo + b'x')
        rechazo(Emisor(*provisionar(100)).sellar(b'clave ajena'))
        rechazo(Emisor(*vuelta).sellar(b'direccion incorrecta'))
        # Un rechazo no consume ni expone el mensaje autentico.
        assert intercambio(nuevo) == resumen(b'mensaje que debe llegar despues de los ataques')
        a, b = tx.sellar(b'primero'), tx.sellar(b'segundo')
        assert intercambio(b) == resumen(b'segundo')
        assert intercambio(a) == resumen(b'primero')
        # Solapamiento correctamente autenticado construido por el banco de ensayo.
        forjado = Emisor(*ida)
        forjado.cursor = HEADER.unpack_from(paquete)[2] + 1
        rechazo(forjado.sellar(b'solapamiento'))
        # Limites locales antes de salir por la red.
        for emisor, datos in ((tx, bytes(MAX_PAYLOAD + 1)),
                              (Emisor(*provisionar(32)), b'x')):
            try:
                emisor.sellar(datos)
            except Rechazo:
                rechazados += 1
            else:
                raise AssertionError('Fallo de limites')
        t = time.perf_counter()
        def carga(i):
            datos = i.to_bytes(8, 'big') + bytes(range(256))
            p = probar(datos)
            return HEADER.unpack_from(p)[2], len(datos)
        with ThreadPoolExecutor(max_workers=trabajadores) as grupo:
            resultados = list(grupo.map(carga, range(mensajes)))
        duracion = time.perf_counter() - t
        offsets = [a for a, _ in resultados]
        assert len(set(offsets)) == mensajes
        ordenados = sorted(offsets)
        assert all(b >= a + 296 for a, b in zip(ordenados, ordenados[1:]))
        casos = 0
        if exhaustivo:
            # Referencia XOR externa y posterior; la salida procede siempre de V4.
            for m in range(256):
                datos = bytes([m]) * 256
                claves = bytes(range(256))
                obtenido = transformar_v4(datos, claves)
                assert obtenido == bytes(m ^ k for k in range(256))
                casos += 256
        return {'autor': 'Victor Estrada Diaz',
                'licencia': 'https://estradad.es/licencia.php',
                'fecha_utc': datetime.now(timezone.utc).isoformat(),
                'estado': 'PRUEBAS_SUPERADAS', 'transporte': 'TCP 127.0.0.1',
                'procesos_extremos': [__import__('os').getpid(), pid],
                'maquina': 'V4 real, NOT por bit, bloques de 32 bytes',
                'mensajes_estres_ida_y_respuesta': mensajes,
                'trabajadores': trabajadores, 'bytes_utiles_ida': sum(n for _, n in resultados),
                'segundos_estres': round(duracion, 3),
                'mensajes_por_segundo': round(mensajes / duracion, 2),
                'rechazos_comprobados': rechazados,
                'pares_byte_clave_verificados_en_v4': casos,
                'segundos_totales': round(time.perf_counter() - inicio, 3),
                'limites': ['Ensayo local; no certificacion criptografica',
                            'Estado en memoria y claves nuevas por ejecucion',
                            'No usar como servicio ni con mensajes reales',
                            'No prueba resistencia a denegacion de servicio ni host comprometido',
                            'Tamanos, offsets y trafico visibles; sin secreto hacia adelante',
                            'No implementa persistencia ni recuperacion tras caida']}
    finally:
        if proceso.is_alive():
            padre.send('fin')
            proceso.join(10)
        if proceso.is_alive():
            proceso.terminate()
            proceso.join()
        padre.close()
        hijo.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mensajes', type=int, default=1000)
    parser.add_argument('--trabajadores', type=int, default=8)
    parser.add_argument('--exhaustivo', action='store_true')
    args = parser.parse_args()
    reporte = ejecutar(args.mensajes, args.trabajadores, args.exhaustivo)
    destino = Path(__file__).with_name('resultado_canal_v4_local.json')
    destino.write_text(json.dumps(reporte, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(reporte, ensure_ascii=True, indent=2))
