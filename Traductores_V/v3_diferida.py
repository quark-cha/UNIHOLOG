"""V3: retain wiring until the common trigger, then propagate once. HL3."""

from copy import deepcopy
import json
import math
from pathlib import Path
import threading

from circuito_senales_v import CircuitoSenalesV
from comparador_temporal_v import ReferenciaPeriodica
from v_relacional import PreparacionV


class CircuitoV3Diferido:
    def __init__(self, *, referencias):
        self.__referencias = dict(referencias)
        if any(type(port) is not int or port < 0
               or not callable(getattr(ref, 'valor', None))
               for port, ref in self.__referencias.items()):
            raise ValueError('Se requiere una referencia declarada por puerto')
        self.__lock = threading.Lock()
        self.__plan = None
        self.__consumido = False
        self.__captura = None
        self.__auditoria = None

    def preparar(self, plan):
        with self.__lock:
            if self.__plan is not None or self.__consumido:
                raise RuntimeError('Solo una preparacion por circuito V3')
            if not isinstance(plan, PreparacionV):
                raise TypeError('V3 requiere un plan de conexiones')
            if set(self.__referencias) != set(range(plan.unidades)):
                raise ValueError('Faltan referencias declaradas para los puertos de V3')
            # This stores constants and wiring, not evaluated signal channels.
            self.__plan = plan

    def capturar_conjunto(self, t0):
        with self.__lock:
            if self.__plan is None or self.__consumido:
                raise RuntimeError('Se requiere una preparacion disponible para el disparo')
            if type(t0) not in (int, float) or not math.isfinite(t0) or t0 < 0:
                raise ValueError('El disparo exterior debe proporcionar un t0 valido')
            self.__consumido = True
            # The outer latch supplies the only timestamp. The component has
            # no clock and evaluates its wiring only inside this event.
            circuit = CircuitoSenalesV(referencias=self.__referencias)
            circuit.preparar(self.__plan)
            capture = circuit.capturar_conjunto(t0)
            audit = deepcopy(circuit.auditoria())
            audit.update({
                'tipo': 'V3_PROPAGACION_DIFERIDA_EN_DISPARO_COMUN',
                'calculo_senales_antes_del_disparo': False,
                'preparacion': 'constantes y conexiones sin evaluar canales',
                'evaluaciones_del_circuito': 1,
                'relojes_internos': 0,
                'Q_consultado': False,
                'sorteos': False,
                'estadisticas_en_ejecucion': False,
                'alcance': 'Protocolo software de acceso y propagacion; no aislamiento fisico contra inspeccion'
            })
            self.__captura, self.__auditoria = capture, audit
            return capture

    def leer_captura(self):
        with self.__lock:
            if self.__captura is None:
                raise RuntimeError('Lectura bloqueada antes de t=t0')
            return self.__captura

    def auditoria(self):
        with self.__lock:
            if self.__auditoria is None:
                raise RuntimeError('La auditoria solo esta disponible despues de t=t0')
            return deepcopy(self.__auditoria)


def crear_circuito(entrada):
    path = Path(__file__).resolve().parent/'Pruebas_V/data_v3_lectura.json'
    profile = json.loads(path.read_text(encoding='utf-8'))
    roots, eta = profile.get('radicandos'), profile.get('eta')
    units = entrada['protocolo']['qubits']
    if (profile.get('formula_omega') != '2*pi*sqrt(radicando)'
            or not isinstance(roots, list) or len(roots) < units
            or any(type(v) is not int or v < 1 for v in roots)
            or len(set(roots)) != len(roots)
            or type(eta) not in (int, float) or not math.isfinite(eta)):
        raise ValueError('Perfil determinista de lectura V3 invalido o incompleto')
    refs = {i: ReferenciaPeriodica(math.tau*math.sqrt(roots[i]), eta) for i in range(units)}
    return CircuitoV3Diferido(referencias=refs)
