"""Executable deterministic two-channel blocks plus the accepted comparator. HL3.

The current component handles product connections exactly where possible.
It stops on unimplemented joint couplings; it never replaces them with a
product approximation, amplitude table, reference-Q answer or random bit.
"""

import cmath
import math
import threading

from comparador_temporal_v import ReferenciaPeriodica, comparar_senales
from latch_v import CapturaV
from operaciones_senales import Bloque
from propagacion_conocidos import propagar_conocidos
from v_relacional import ReglaVPendiente, PreparacionV


class ConexionSenalesPendiente(ReglaVPendiente):
    estado = 'CONEXION_SENALES_PENDIENTE'

    def __init__(self, message, *, indice=None, operacion=None):
        super().__init__(message)
        self.diagnostico = {'indice_operacion_base_0': indice,
                            'operacion': operacion,
                            'lectura_interna_previa_requerida': False,
                            'alcance': 'conexion pendiente del componente instalado'}


def _basis(pair):
    a, b = pair
    if b == 0 and a != 0:
        return 0
    if a == 0 and b != 0:
        return 1
    return None


class CircuitoSenalesV:
    def __init__(self, *, referencia=None, referencias=None):
        self.__referencia = ReferenciaPeriodica() if referencia is None else referencia
        self.__referencias = None if referencias is None else dict(referencias)
        if self.__referencias is not None and any(
                type(port) is not int or port < 0 or not callable(getattr(ref, 'valor', None))
                for port, ref in self.__referencias.items()):
            raise ValueError('Se requiere una referencia invocable por puerto declarado')
        self.__lock = threading.Lock()
        self.__iniciado = False
        self.__pares = None
        self.__captura = None
        self.__auditoria = None
        self.__consumido = False
        self.__relaciones = None
        self.__operaciones_finales = ()
        self.__fases_finales = ()

    def preparar(self, plan):
        return self.prepara_coherencia(plan)

    def prepara_coherencia(self, plan):
        with self.__lock:
            if self.__iniciado:
                raise RuntimeError('Solo una preparacion por circuito')
            self.__iniciado = True
            if (len(plan.inicial) != plan.unidades
                    or any(type(v) is not int or v not in (0, 1) for v in plan.inicial)):
                raise ConexionSenalesPendiente('Faltan las fuentes de entradas no fijadas')
            pairs = [(1 + 0j, 0j) if v == 0 else (0j, 1 + 0j) for v in plan.inicial]
            if self.__referencias is not None and any(port >= plan.unidades for port in self.__referencias):
                raise ValueError('Referencia declarada fuera del circuito')
            # Retain terminal diagonal phases as branch relations, not a joint table.
            # A later H/RX forbids this rule: the suffix ends at that operation.
            diagonal_start = len(plan.operaciones)
            while diagonal_start and plan.operaciones[diagonal_start-1][0] in ('fase', 'rz', 'cz', 'cp'):
                diagonal_start -= 1
            # Only final binary relations can resolve from the common capture.
            # Nothing is moved across H or another intervening signal block.
            binary = {'not', 'cnot', 'xor', 'and', 'or', 'swap', 'ccx', 'toffoli',
                      'or_xor', 'multiplicacion_modular_controlada'}
            split = diagonal_start
            while split and plan.operaciones[split - 1][0] in binary:
                split -= 1
            for operation_index, operation in enumerate(plan.operaciones[:split]):
                name, *ports = operation
                if name in ('h', 'fase', 'rx', 'rz'):
                    index = ports[0]
                    angle = None if name == 'h' else ports[1]
                    pairs[index] = Bloque(name, (index,), angle).transformar_par(*pairs[index])
                elif name == 'not':
                    index = ports[0]
                    pairs[index] = tuple(reversed(pairs[index]))
                elif name == 'swap':
                    a, b = ports
                    pairs[a], pairs[b] = pairs[b], pairs[a]
                elif name == 'cnot':
                    control, target = ports
                    basis = _basis(pairs[control])
                    if basis is not None:
                        if basis:
                            pairs[target] = tuple(reversed(pairs[target]))
                    else:
                        a, b = pairs[target]
                        if a != 0 and b in (a, -a):
                            eigenvalue = 1 if b == a else -1
                            u, v = pairs[control]
                            pairs[control] = (u, eigenvalue * v)
                        else:
                            raise ConexionSenalesPendiente(
                                'CNOT: falta la conexion conjunta para estas senales; no se factoriza su salida')
                elif name in ('cz', 'cp'):
                    control, target = ports[:2]
                    angle = ports[2] if name == 'cp' else None
                    gate = 'fase'
                    if name == 'cz':
                        angle = math.pi
                    basis, other = _basis(pairs[control]), target
                    if basis is None:
                        basis, other = _basis(pairs[target]), control
                    if basis is None:
                        raise ConexionSenalesPendiente(
                            f'{name}: falta la conexion conjunta entre unidades; no se sustituyen por dos fases independientes')
                    if basis:
                        pairs[other] = Bloque(gate, (other,), angle).transformar_par(*pairs[other])
                elif name == 'multiplicacion_modular_controlada':
                    control, work, multiplier, modulus = ports
                    control_value = _basis(pairs[control])
                    if control_value == 0 or multiplier == 1:
                        continue
                    work_values = [_basis(pairs[i]) for i in work]
                    if any(v is None for v in work_values):
                        raise ConexionSenalesPendiente(
                            'Bloque modular: falta la conexion conjunta de trabajo',
                            indice=operation_index, operacion=operation)
                    word = sum(v << bit for bit, v in enumerate(work_values))
                    target_word = multiplier * word % modulus if word < modulus else word
                    if target_word == word:
                        continue
                    if control_value is None:
                        raise ConexionSenalesPendiente(
                            'Bloque modular: falta acoplar el control no leido al registro de trabajo',
                            indice=operation_index, operacion=operation)
                    for bit, index in enumerate(work):
                        if ((word ^ target_word) >> bit) & 1:
                            pairs[index] = tuple(reversed(pairs[index]))
                else:
                    raise ConexionSenalesPendiente(f'{name}: bloque todavia no conectado')
            tail = tuple(plan.operaciones[split:diagonal_start])
            self.__relaciones = propagar_conocidos(
                PreparacionV(plan.unidades, tuple(_basis(pair) for pair in pairs), tail))
            self.__operaciones_finales = tail
            self.__fases_finales = tuple(plan.operaciones[diagonal_start:])
            self.__pares = tuple(pairs)

    def capturar_conjunto(self, t0):
        return self.colapsa_o_lee(t0)

    def colapsa_o_lee(self, ahora):
        with self.__lock:
            if self.__consumido or self.__pares is None:
                raise RuntimeError('No hay una preparacion disponible para capturar')
            self.__consumido = True
            # Multiple unresolved readouts need separately justified references.
            unknown = [i for i, pair in enumerate(self.__pares) if _basis(pair) is None]
            if len(unknown) > 1:
                if self.__referencias is None or any(i not in self.__referencias for i in unknown):
                    raise ConexionSenalesPendiente(
                        'Falta conectar referencias de lectura separadas para las fuentes no fijadas: '
                        + ', '.join(map(str, unknown)))
                if len({id(self.__referencias[i]) for i in unknown}) != len(unknown):
                    raise ConexionSenalesPendiente(
                        'No se reutiliza una misma referencia como si fueran fuentes independientes')
            references = [self.__referencias.get(i, self.__referencia)
                          if self.__referencias is not None else self.__referencia
                          for i in range(len(self.__pares))]
            # One consultation per reference at the same t0; no source is read twice.
            captured_references = {}
            for ref in references:
                if id(ref) not in captured_references:
                    captured_references[id(ref)] = ref.valor(ahora)
            bits, signals = [], []
            for pair, ref in zip(self.__pares, references):
                r = captured_references[id(ref)]
                bit, w = comparar_senales(*pair, r)
                bits.append(bit)
                signals.append({'s0': [pair[0].real, pair[0].imag],
                                's1': [pair[1].real, pair[1].imag], 'w': w, 'r': r,
                                'omega_referencia': getattr(ref, 'omega', None),
                                'eta_referencia': getattr(ref, 'eta', None)})
            # No source is consulted again: all nodes use the same captured bits.
            resolved = self.__relaciones.resolver_captura(tuple(bits))
            phases, phase_product = [], 1+0j
            for operation in self.__fases_finales:
                name, *ports = operation
                if name == 'cz':
                    factor = -1 if resolved.salidas[ports[0]] and resolved.salidas[ports[1]] else 1
                elif name == 'cp':
                    factor = cmath.exp(1j*ports[2]*resolved.salidas[ports[0]]*resolved.salidas[ports[1]])
                else:
                    value = resolved.salidas[ports[0]]
                    factor = cmath.exp(1j*ports[1]*(value-.5 if name == 'rz' else value))
                phases.append({'operacion': operation, 'factor_rama_capturada': [factor.real, factor.imag]})
                phase_product *= factor
            self.__captura = CapturaV(resolved.salidas, tuple(bits) + resolved.salidas)
            self.__auditoria = {'tipo': 'SENALES_Y_COMPARADOR_12_2', 't0': ahora,
                                'senales_capturadas': signals,
                                'ubicacion_senales': 'FUENTES_DE_LAS_RELACIONES_FINALES',
                                'bits_fuente_en_t0': list(bits),
                                'bits_salida_en_t0': list(resolved.salidas),
                                'relaciones_finales': list(self.__operaciones_finales),
                                'fases_diagonales_finales': phases,
                                'fase_rama_capturada': [phase_product.real, phase_product.imag],
                                'alcance_fase': 'relacion de fase terminal; no se transporta a traves de H/RX',
                                'nodos_relacion': self.__relaciones.nodos,
                                'puertos_salida_relacion': self.__relaciones.puertos,
                                'nodos_relacion_resueltos': len(resolved.valores_nodos),
                                'valores_nodos_relacion': list(resolved.valores_nodos),
                                'omega': getattr(self.__referencia, 'omega', None),
                                'eta': getattr(self.__referencia, 'eta', None),
                                'referencia': ('REFERENCIAS_POR_PUERTO_DECLARADAS' if self.__referencias is not None
                                               else 'PERIODICA_DETERMINISTA_CONFIGURADA'),
                                'referencias_consultadas': len(captured_references),
                                'uniformidad_independencia_verificadas': False,
                                'tabla_amplitudes_conjuntas': False,
                                'reejecuta_prefijo_senales_al_medir': False,
                                'resuelve_relaciones_al_colapsar': True,
                                'lecturas_adicionales_en_propagacion': 0,
                                'coste_resolucion': 'fuentes y nodos preparados mas su aritmetica; no se declara constante'}
            return self.__captura

    def leer_captura(self):
        with self.__lock:
            if self.__captura is None:
                raise RuntimeError('Lectura bloqueada antes de t=t0')
            return self.__captura

    def auditoria(self):
        with self.__lock:
            if self.__auditoria is None:
                raise RuntimeError('La auditoria solo esta disponible despues de t=t0')
            return self.__auditoria


def crear_circuito(entrada):
    return CircuitoSenalesV()
