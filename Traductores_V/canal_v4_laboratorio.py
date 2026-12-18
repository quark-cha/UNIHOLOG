"""Ensayo local, no producto desplegable. Autor: Victor Estrada Diaz.

Codigo HL3: https://estradad.es/licencia.php
OTP binario ejecutado en V4; HMAC y gestion de claves exteriores a V4.
Claves efimeras: nunca se guardan ni se reutilizan entre ejecuciones.
No implementa el protocolo persistente V4-OTP-FILES/1.
"""
import hashlib
import hmac
import secrets
import struct
import threading

from v4 import V4

MAGIC = b'V4LAB1\r\n'
HEADER = struct.Struct('!8s16sQQ')
MAX_PAYLOAD = 2048


class Rechazo(ValueError):
    pass


def transformar_v4(datos, clave):
    """Cada bloque es una preparacion V4 distinta, con un unico disparo.

    No hay XOR de bytes como sustituto de la maquina. No hay simulador Q.
    La aleatoriedad solo pertenece al aprovisionamiento externo de claves.
    """
    if len(datos) != len(clave):
        raise ValueError('Longitudes distintas')
    salida = bytearray()
    for inicio in range(0, len(datos), 32):
        bloque = datos[inicio:inicio + 32]
        llave = clave[inicio:inicio + 32]
        bits = tuple((b >> i) & 1 for b in bloque for i in range(8))
        operaciones = tuple(('not', 8 * j + i)
                            for j, b in enumerate(llave) for i in range(8)
                            if (b >> i) & 1)
        maquina = V4(len(bits), operaciones, inicial=bits)
        maquina.execute()
        resultado = maquina.capture_t0()
        auditoria = maquina.auditoria_realizacion()
        if auditoria['capturas'] != 1:
            raise RuntimeError('Captura V4 incorrecta')
        salida.extend(sum(resultado[j + i] << i for i in range(8))
                      for j in range(0, len(resultado), 8))
    return bytes(salida)


class Emisor:
    def __init__(self, identificador, pad):
        self.identificador, self.pad = identificador, pad
        self.cursor = 0
        self.lock = threading.Lock()

    def sellar(self, datos):
        if len(datos) > MAX_PAYLOAD:
            raise Rechazo('Mensaje demasiado grande')
        with self.lock:
            offset = self.cursor
            fin = offset + 32 + len(datos)
            if fin > len(self.pad):
                raise Rechazo('Clave agotada')
            # La reserva se consume incluso si falla el circuito o el envio.
            self.cursor = fin
        cabecera = HEADER.pack(MAGIC, self.identificador, offset, len(datos))
        cifrado = transformar_v4(datos, self.pad[offset + 32:fin])
        cuerpo = cabecera + cifrado
        return cuerpo + hmac.digest(self.pad[offset:offset + 32], cuerpo, 'sha256')


class Receptor:
    def __init__(self, identificador, pad):
        self.identificador, self.pad = identificador, pad
        self.intervalos = []
        self.lock = threading.Lock()

    def abrir(self, paquete):
        if len(paquete) < HEADER.size + 32:
            raise Rechazo('Truncado')
        magic, identificador, offset, n = HEADER.unpack_from(paquete)
        fin = offset + 32 + n
        if (magic != MAGIC or identificador != self.identificador
                or n > MAX_PAYLOAD or len(paquete) != HEADER.size + n + 32
                or fin > len(self.pad)):
            raise Rechazo('Cabecera invalida')
        esperado = hmac.digest(self.pad[offset:offset + 32], paquete[:-32], 'sha256')
        if not hmac.compare_digest(esperado, paquete[-32:]):
            raise Rechazo('Autenticacion fallida')
        with self.lock:
            if any(offset < b and a < fin for a, b in self.intervalos):
                raise Rechazo('Repeticion o solapamiento')
            # Quemar antes de descifrar: fallo posterior no permite repetir.
            self.intervalos.append((offset, fin))
        return transformar_v4(paquete[HEADER.size:-32], self.pad[offset + 32:fin])


def provisionar(tamano):
    """Exterior a V: fuente criptografica del sistema operativo."""
    return secrets.token_bytes(16), secrets.token_bytes(tamano)


def resumen(datos):
    return hashlib.sha256(datos).digest()
