"""Deferred Fourier module sharing its outer V trigger. HL3.

Connected relations are resolved only after the common trigger, followed
by the installed Fourier wiring. Comparison with Q is an external task.
"""

from dataclasses import dataclass
import math
import threading

from fourier_captura_v import transformar_cableado_capturado, validar_captura_binaria
from operaciones_senales import fourier_inversa
from propagacion_conocidos import ConocimientoPreparado, ResultadoPropagacion


@dataclass(frozen=True)
class EntradaRelacionadaVf:
    relaciones: ConocimientoPreparado
    puertos: tuple
    captura: tuple


@dataclass(frozen=True)
class QvbitsVf:
    """Connected ports and relations, not values observed before t0."""
    relaciones: ConocimientoPreparado
    puertos: tuple
    capturar_en_t0: object


@dataclass(frozen=True)
class SalidaVf:
    t0: float
    entradas: tuple
    senales: tuple
    conexion: EntradaRelacionadaVf
    resolucion: ResultadoPropagacion


class Vf:
    """Prepare Q_vbit connections; receive the outer trigger before capture.

    The connected input is consulted once by colapsar(t0), never beforehand.
    There is no independent clock, sampler or Q reference here. Outputs are
    signal pairs, not newly measured bits.
"""

    def __init__(self, unidades):
        if type(unidades) is not int or unidades < 1:
            raise ValueError('Vf necesita un numero entero de puertos mayor que cero')
        self.__unidades = unidades
        self.__bloques = None
        self.__consumido = False
        self.__salida = None
        self.__qvbits = None
        self.__colapso_iniciado = False
        self.__lock = threading.RLock()

    def preparar(self, qvbits):
        with self.__lock:
            if self.__bloques is not None:
                raise RuntimeError('Solo una preparacion por modulo Vf')
            if (not isinstance(qvbits, QvbitsVf)
                    or not isinstance(qvbits.relaciones, ConocimientoPreparado)
                    or type(qvbits.puertos) is not tuple
                    or len(qvbits.puertos) != self.__unidades
                    or any(type(i) is not int or not 0 <= i < len(qvbits.relaciones.puertos)
                           for i in qvbits.puertos)
                    or len(set(qvbits.puertos)) != len(qvbits.puertos)
                    or not callable(qvbits.capturar_en_t0)):
                raise ValueError('Se requieren conexiones Q_vbits, relaciones y disparo de entrada')
            self.__qvbits = qvbits
            self.__bloques = fourier_inversa(range(self.__unidades))

    def colapsar(self, *, t0):
        """Receive the outer trigger, then fix the connected Q_vbits once."""
        with self.__lock:
            if self.__qvbits is None:
                raise RuntimeError('Faltan las entradas Q_vbits conectadas de Vf')
            if type(t0) not in (int, float) or not math.isfinite(t0):
                raise ValueError('Se requiere el instante del disparo exterior')
            if self.__salida is not None:
                if self.__salida.t0 != t0:
                    raise RuntimeError('No se cambia el instante de una Vf ya colapsada')
                return self.__salida
            if self.__colapso_iniciado or self.__consumido:
                raise RuntimeError('El disparo de Vf ya fue consumido')
            self.__colapso_iniciado = True
            try:
                # The source is first accessed HERE, never by preparar().
                captured = self.__qvbits.capturar_en_t0(t0)
                return self.__resolver_relaciones(EntradaRelacionadaVf(
                    self.__qvbits.relaciones, self.__qvbits.puertos, captured), t0=t0)
            except BaseException:
                self.__consumido = True
                raise

    def __resolver_captura(self, conexion, resolucion, *, t0):
        """Fix all input ports from the outer capture and resolve the module."""
        with self.__lock:
            if self.__bloques is None:
                raise RuntimeError('Vf debe prepararse antes del disparo')
            entradas = tuple(resolucion.salidas[i] for i in conexion.puertos)
            validar_captura_binaria(entradas)
            if len(entradas) != self.__unidades:
                raise ValueError('La captura debe fijar todos los puertos de Vf')
            if type(t0) not in (int, float) or not math.isfinite(t0):
                raise ValueError('Se requiere el instante finito del disparo exterior')
            if self.__salida is not None:
                if self.__salida.t0 != t0 or self.__salida.entradas != entradas:
                    raise RuntimeError('No se cambia la captura de un modulo Vf ya disparado')
                return self.__salida
            if self.__consumido:
                raise RuntimeError('El disparo de Vf ya fue consumido')
            self.__consumido = True
            signals = transformar_cableado_capturado(entradas, self.__bloques)
            self.__salida = SalidaVf(t0, entradas, signals, conexion, resolucion)
            return self.__salida

    def leer_salida(self):
        with self.__lock:
            if self.__salida is None:
                raise RuntimeError('Salida de Vf desconocida antes del disparo exterior')
            return self.__salida

    def __resolver_relaciones(self, entrada, *, t0):
        """Propagate one captured source tuple through every prepared relation.

Shared sources are node references, not separate draws or observer reads.
This defines a deterministic captured-value computation, not Q equivalence.
"""
        with self.__lock:
            if self.__bloques is None:
                raise RuntimeError('Vf debe prepararse antes del disparo')
        if (not isinstance(entrada, EntradaRelacionadaVf)
                or not isinstance(entrada.relaciones, ConocimientoPreparado)):
            raise ValueError('Vf necesita la captura y sus relaciones preparadas')
        graph, ports, captured = entrada.relaciones, entrada.puertos, entrada.captura
        validar_captura_binaria(captured)
        if (type(ports) is not tuple or len(ports) != self.__unidades
                or len(set(ports)) != len(ports)
                or any(type(i) is not int or not 0 <= i < len(graph.puertos) for i in ports)
                or len(captured) != len(graph.entradas_declaradas)
                or any(known is not None and known != bit
                       for known, bit in zip(graph.entradas_declaradas, captured))):
            raise ValueError('La captura o los puertos no corresponden a la conexion preparada')
        resolved = graph.resolver_captura(captured)
        return self.__resolver_captura(entrada, resolved, t0=t0)
