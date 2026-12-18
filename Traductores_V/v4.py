"""Base local de V4 con H e interferencia existentes. Codigo: HL3.

Integra el componente de senales y su disparo conjunto. El llamante declara
el circuito: este modulo no elige un protocolo criptografico ni certifica
equivalencia general con Q4. Conserva los limites de CircuitoSenalesV.
"""

from circuito_senales_v import CircuitoSenalesV
from latch_v import LatchV
from v_relacional import MaquinaRelacional, MaquinaVTemporal


def invertir_circuito(unidades, operaciones):
    """Compila la inversa antes de ejecutar, sin leer entradas ni salidas.

    Solo admite operaciones reversibles. La inversa se aplica a las senales
    antes de medir: no recupera informacion de fase perdida en una captura.
    """
    compilador = MaquinaRelacional(unidades, operaciones)
    compilador.execute()
    inversa = []
    for operacion in reversed(compilador.operaciones_preparadas()):
        nombre, *args = operacion
        if nombre in ('h', 'not', 'xor', 'cnot', 'swap', 'ccx', 'toffoli', 'cz'):
            inversa.append(operacion)
        elif nombre in ('fase', 'rx', 'rz', 'cp'):
            inversa.append((nombre, *args[:-1], -args[-1]))
        elif nombre == 'multiplicacion_modular_controlada':
            control, trabajo, multiplicador, modulo = args
            inversa.append((nombre, control, trabajo,
                            pow(multiplicador, -1, modulo), modulo))
        else:
            raise ValueError(f'{nombre}: no tiene inversa reversible declarada')
    return tuple(inversa)


class V4(MaquinaVTemporal):
    """Preparar conexiones, disparar una vez en t0 y propagar la captura.

    H y fase se conectan mediante Bloque.transformar_par, sin tabla conjunta.
    Las referencias son fuentes deterministas declaradas del comparador.
    No se consultan durante execute(). El reloj inyectable sirve a ensayos;
    por defecto se registra el instante real mediante el controlador vigente.
    """

    def __init__(self, unidades, operaciones, *, inicial, referencia=None,
                 referencias=None, reloj=None):
        circuito = CircuitoSenalesV(referencia=referencia,
                                    referencias=referencias)
        super().__init__(unidades, operaciones, inicial=inicial,
                         realizacion=LatchV(circuito), reloj=reloj)
