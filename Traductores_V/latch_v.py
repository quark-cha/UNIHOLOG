"""One joint capture of an existing V circuit; no gate or Q evaluation."""

from dataclasses import dataclass
import threading


@dataclass(frozen=True)
class CapturaV:
    externos: tuple
    internos: tuple


class LatchV:
    """Bridge a circuit's preparar/capturar_conjunto methods to V's trigger.

    capturar_conjunto(t0) must return one coherent CapturaV from the actual
    circuit. The bridge serializes triggers; it cannot make sequential device
    reads simultaneous. The circuit owns synchronization with its evolution.
    """

    def __init__(self, circuito):
        if not all(callable(getattr(circuito, name, None))
                   for name in ('preparar', 'capturar_conjunto')):
            raise ValueError('El circuito debe implementar preparar y capturar_conjunto')
        self._circuito = circuito
        self._plan = None
        self._iniciada = False
        self._consumido = False
        self._captura = None
        self._t0 = None
        self._lock = threading.Lock()

    def preparar(self, plan):
        with self._lock:
            if self._iniciada:
                raise RuntimeError('Solo una preparacion por latch')
            self._iniciada = True
            if self._circuito.preparar(plan) is not None:
                raise ValueError('Preparar no debe entregar resultados')
            self._plan = plan

    def disparar(self, t0):
        with self._lock:
            if self._captura is not None:
                if t0 != self._t0:
                    raise RuntimeError('No se repite la captura en otro instante')
                return self._captura.externos
            if self._consumido or self._plan is None:
                raise RuntimeError('Se requiere una preparacion disponible')
            self._consumido = True
            self._t0 = t0
            capture = self._circuito.capturar_conjunto(t0)
            if (not isinstance(capture, CapturaV)
                    or type(capture.externos) is not tuple
                    or type(capture.internos) is not tuple
                    or len(capture.externos) != self._plan.unidades
                    or any(type(v) is not int or v not in (0, 1)
                           for v in capture.externos + capture.internos)):
                raise ValueError('Se requiere una captura binaria interna y externa conjunta')
            self._captura = capture
            return capture.externos

    def leer_captura(self):
        with self._lock:
            if self._captura is None:
                raise RuntimeError('Lectura bloqueada antes de la captura')
            return self._captura

    def auditoria(self):
        with self._lock:
            if self._captura is None:
                raise RuntimeError('No hay captura registrada')
            result = {'tipo': 'LATCH_V', 't0': self._t0,
                    'externos_q0_lsb': list(self._captura.externos),
                    'internos': list(self._captura.internos),
                    'capturas': 1,
                    'sincronizacion_circuito': 'responsabilidad_de_capturar_conjunto'}
            method = getattr(self._circuito, 'auditoria', None)
            if callable(method):
                result['circuito'] = method()
            return result
