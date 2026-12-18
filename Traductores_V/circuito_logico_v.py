"""Executable conventional logic from the ES_52 plates. Code: HL3.

This is the Boolean gate component, not a complete V1/V2/V3 realization.
Unknown sources and signal gates are not replaced with chosen bits.
"""

import math
import threading

from latch_v import CapturaV
from propagacion_conocidos import propagar_conocidos, PuertaSinReglaDePropagacion
from v_relacional import ReglaVPendiente


class OperacionVPendiente(ReglaVPendiente):
    estado = 'OPERACION_V_PENDIENTE'


class CircuitoLogicoV:
    def __init__(self):
        self.__lock = threading.Lock()
        self.__iniciado = False
        self.__externos = None
        self.__internos = None
        self.__captura = None
        self.__t0 = None
        self.__conocimiento = None

    def preparar(self, plan):
        return self.prepara_coherencia(plan)

    def prepara_coherencia(self, plan):
        with self.__lock:
            if self.__iniciado:
                raise RuntimeError('Solo una preparacion por circuito')
            self.__iniciado = True
            try:
                self.__conocimiento = propagar_conocidos(plan)
            except PuertaSinReglaDePropagacion as error:
                raise OperacionVPendiente(
                    f'{error}: falta conectar el bloque de senales; no se sustituye por una regla binaria') from error
            if (len(plan.inicial) != plan.unidades
                    or any(type(v) is not int or v not in (0, 1) for v in plan.inicial)):
                raise OperacionVPendiente(
                    'Falta conectar las fuentes de las entradas no fijadas; no se asignan bits')
            # Validate the entire wiring before evolving any signal.
            for operation in plan.operaciones:
                name, *ports = operation
                arity = (1 if name == 'not' else 3 if name in ('ccx', 'toffoli', 'or_xor')
                         else 2 if name in ('cnot', 'xor', 'and', 'or', 'swap') else None)
                if arity is None:
                    raise OperacionVPendiente(
                        f'{name}: su bloque de senales aun no esta conectado en este componente logico; '
                        'no se sustituye por una puerta binaria ni por un sorteo')
                if (len(ports) != arity or len(set(ports)) != arity
                        or any(type(i) is not int or not 0 <= i < plan.unidades for i in ports)):
                    raise ValueError('Puertos invalidos')
            values = list(plan.inicial)
            internal = list(plan.inicial)
            for name, *ports in plan.operaciones:
                if name == 'not':
                    target = ports[0]
                    values[target] = 1 - values[target]
                    internal.append(values[target])
                elif name == 'swap':
                    a, b = ports
                    values[a], values[b] = values[b], values[a]
                    internal.extend((values[a], values[b]))
                elif name in ('ccx', 'toffoli', 'or_xor'):
                    a, b, target = ports
                    intermediate = (values[a] | values[b] if name == 'or_xor'
                                    else values[a] & values[b])
                    values[target] ^= intermediate
                    internal.extend((intermediate, values[target]))
                else:
                    a, target = ports
                    if name in ('cnot', 'xor'):
                        values[target] ^= values[a]
                    elif name == 'and':
                        values[target] &= values[a]
                    else:
                        values[target] |= values[a]
                    internal.append(values[target])
            # These are the circuit signals, not observations returned to a caller.
            self.__externos = tuple(values)
            self.__internos = tuple(internal)

    def capturar_conjunto(self, t0):
        return self.colapsa_o_lee(t0)

    def conocimiento_deducido(self):
        """Only input-derived constants and connections, not circuit readout."""
        with self.__lock:
            if self.__conocimiento is None:
                raise RuntimeError('No hay propagacion de conocimiento preparada')
            return self.__conocimiento

    def colapsa_o_lee(self, ahora):
        if type(ahora) not in (int, float) or not math.isfinite(ahora) or ahora < 0:
            raise ValueError('El instante de captura debe ser finito y no negativo')
        with self.__lock:
            if self.__externos is None:
                raise RuntimeError('El circuito no ha terminado su preparacion')
            if self.__captura is not None:
                if ahora != self.__t0:
                    raise RuntimeError('No se repite la medida de la misma preparacion')
                return self.__captura
            self.__t0 = ahora
            self.__captura = CapturaV(self.__externos, self.__internos)
            return self.__captura

    def leer_captura(self):
        with self.__lock:
            if self.__captura is None:
                raise RuntimeError('Lectura bloqueada antes de t=t0')
            return self.__captura


def crear_circuito(entrada):
    # Inputs are handled by the existing machine's plan, not a predicted answer.
    return CircuitoLogicoV()
