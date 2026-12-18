"""Circuito QOTP por clave declarada, conectado a V4. Codigo: HL3.

Referencia: Leung, Quantum Vernam Cipher, seccion 2.2,
https://arxiv.org/pdf/quant-ph/0012077 . No genera claves ni usa simulacion Q.
La recuperacion conserva las senales entre cifrado y descifrado, sin medir
el mensaje intermedio. No declara seguridad criptografica de la realizacion V.
"""

import math


def circuito_qotp(clave, *, descifrar=False):
    """Una pareja (a,b) de bits por unidad; cifrar X^a seguido de Z^b.

    Z reutiliza la fase pi de las fichas. La inversa aplica fase -pi y X.
    La clave es un parametro clasico, no una entrada medida por V.
    """
    pares = tuple(tuple(par) for par in clave)
    if not pares or any(len(par) != 2 or any(type(bit) is not int or bit not in (0, 1)
                                            for bit in par) for par in pares):
        raise ValueError('Se requiere una pareja (a,b) binaria por unidad')
    operaciones = []
    for puerto, (a, b) in enumerate(pares):
        if descifrar:
            if b:
                operaciones.append(('fase', puerto, -math.pi))
            if a:
                operaciones.append(('not', puerto))
        else:
            if a:
                operaciones.append(('not', puerto))
            if b:
                operaciones.append(('fase', puerto, math.pi))
    return tuple(operaciones)
