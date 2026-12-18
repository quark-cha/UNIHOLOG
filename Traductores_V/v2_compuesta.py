"""V2 composition: one captured input, modular relations, Vf, readout. HL3.

The installed V2 plan is retained. Vf receives connected Q_vbits and their
relations, not bits fixed by its predecessor. Its common trigger resolves
the relation graph, Fourier wiring and readout. No Q result conditions the
execution; equivalence is neither assumed nor certified by this module.
"""

import json
import math
from pathlib import Path
import threading

from comparador_temporal_v import ReferenciaPeriodica, comparar_senales
from fourier_captura_v import preparar_conexion_modular_fourier
from latch_v import CapturaV
from operaciones_senales import Bloque
from vf import QvbitsVf, Vf


def referencias_de_perfil(n, profile):
    """Build the expressly configured references without consulting their values."""
    if type(n) is not int or n < 3:
        raise ValueError('N debe ser un entero mayor que dos')
    roots = profile.get('radicandos')
    eta = profile.get('eta')
    if (profile.get('formula_omega') != '2*pi*sqrt(radicando)'
            or not isinstance(roots, list)
            or any(type(v) is not int or v < 1 for v in roots)
            or len(set(roots)) != len(roots)
            or type(eta) not in (int, float) or not math.isfinite(eta)):
        raise ValueError('Perfil de referencias deterministas invalido')
    b, m = n.bit_length(), 2 * n.bit_length()
    if len(roots) < m:
        raise ValueError('Faltan referencias declaradas para los puertos de V2')
    return {b+i: ReferenciaPeriodica(math.tau * math.sqrt(roots[i]), eta) for i in range(m)}


def crear_circuito(entrada):
    profile_path = Path(__file__).resolve().parent/'Pruebas_V/data_v2_compuesta.json'
    if not profile_path.is_file():
        raise FileNotFoundError('Falta el perfil de lectura de V2: ' + str(profile_path))
    profile = json.loads(profile_path.read_text(encoding='utf-8'))
    return CircuitoV2Compuesto(referencias=referencias_de_perfil(entrada['n'], profile))


class CircuitoV2Compuesto:
    def __init__(self, *, referencias):
        self.__referencias = dict(referencias)
        if any(type(port) is not int or port < 0
               or not callable(getattr(ref, 'valor', None))
               for port, ref in self.__referencias.items()):
            raise ValueError('Se requiere una referencia declarada por puerto de entrada')
        self.__iniciado = False
        self.__consumido = False
        self.__graph = None
        self.__vf = None
        self.__captura = None
        self.__auditoria = None
        self.__lock = threading.Lock()

    def preparar(self, plan):
        with self.__lock:
            if self.__iniciado:
                raise RuntimeError('Solo una preparacion por circuito V2 compuesto')
            self.__iniciado = True
            graph, width, fourier = preparar_conexion_modular_fourier(plan)
            controls = tuple(range(width, plan.unidades))
            if set(self.__referencias) != set(controls):
                raise ValueError('El perfil debe declarar exactamente una referencia por control')
            if len({id(self.__referencias[i]) for i in controls}) != len(controls):
                raise ValueError('No se declara una misma referencia como fuentes separadas')
            if plan.inicial != (1,) + (0,) * (plan.unidades - 1):
                raise ValueError('La preparacion no corresponde a la entrada instalada de V2')
            self.__graph, self.__width = graph, width
            self.__controles, self.__fourier = controls, fourier
            self.__inicial = plan.inicial
            module = Vf(len(controls))
            module.preparar(QvbitsVf(graph, controls, self.__capturar_entradas_en_vf))
            self.__vf = module

    def __capturar_entradas_en_vf(self, t0):
        """Called only by Vf upon its outer trigger, not by its predecessor."""
        references = tuple(self.__referencias[i].valor(t0) for i in self.__controles)
        source_pair = Bloque('h', (0,)).transformar_par(1 + 0j, 0j)
        inputs = tuple(comparar_senales(*source_pair, r)[0] for r in references)
        self.__referencias_capturadas = references
        self.__entradas_capturadas = self.__inicial[:self.__width] + inputs
        return self.__entradas_capturadas

    def capturar_conjunto(self, t0):
        with self.__lock:
            if self.__graph is None or self.__consumido:
                raise RuntimeError('Se requiere una preparacion disponible para el disparo')
            self.__consumido = True
            # Only the common trigger crosses this boundary; Vf fixes its own
            # connected Q_vbits, rather than receiving pre-collapsed input bits.
            fourier = self.__vf.colapsar(t0=t0)
            capture = fourier.conexion.captura
            references = self.__referencias_capturadas
            modular = fourier.resolucion
            output = tuple(comparar_senales(*pair, r)[0]
                           for pair, r in zip(fourier.senales, references))
            external = modular.salidas[:self.__width] + output
            self.__captura = CapturaV(external, capture + modular.salidas + external)
            self.__auditoria = {
                'tipo': 'V2_COMPUESTA_MODULAR_VF_SALIDA', 't0': t0,
                't0_Vf': fourier.t0, 'bits_fuente': capture,
                'bits_modulares': modular.salidas, 'bits_salida': external,
                'referencias_capturadas': references,
                'perfil_referencias': [{'puerto': i,
                    'omega': getattr(self.__referencias[i], 'omega', None),
                    'eta': getattr(self.__referencias[i], 'eta', None)}
                    for i in self.__controles],
                'senales_salida_Vf': [[[v.real, v.imag] for v in pair]
                                      for pair in fourier.senales],
                'consultas_referencias': len(references),
                'lecturas_adicionales_durante_propagacion': 0,
                'reloj_propio_en_modulos': False,
                'nodos_modulares': len(self.__graph.nodos),
                'relaciones_preparadas': self.__graph.nodos,
                'puertos_relacionales': self.__graph.puertos,
                'valores_nodos_en_t0': modular.valores_nodos,
                'evaluaciones_del_grafo': 1,
                'operaciones_fourier': len(self.__fourier),
                'tabla_global_amplitudes': False, 'Q_consultado': False,
                'estadisticas_en_ejecucion': False,
                'distribuciones_en_ejecucion': False,
                'muestreo_aleatorio': False,
                'dominio_Vf': 'Q_vbits conectados; valores fijados dentro de Vf en t0',
                'equivalencia_Q2_verificada': False,
                'alcance': 'Propagacion determinista de valores condicionados por una captura comun, '
                           'seguida del cableado Fourier instalado y comparador declarado. '
                           'No afirma equivalencia con Q2 ni evolucion cuantica conjunta.'}
            return self.__captura

    def auditoria(self):
        with self.__lock:
            if self.__auditoria is None:
                raise RuntimeError('Auditoria bloqueada antes del disparo')
            # Do not expose mutable aliases to the stored execution evidence.
            from copy import deepcopy
            return deepcopy(self.__auditoria)
