"""Existing inverse-Fourier wiring applied to captured binary inputs. HL3.

This component accepts a basis input only. It is not a replacement for a
joint signal connection at the modular/Fourier boundary of V2.
"""

from dataclasses import dataclass

from operaciones_senales import Bloque, fourier_inversa
from propagacion_conocidos import propagar_conocidos
from v_relacional import PreparacionV


@dataclass(frozen=True)
class ConexionCapturadaV2:
    salida_modular: tuple
    senales_fourier: tuple
    nodos_modulares: int
    operaciones_fourier: int


def conectar_captura_modular_fourier(plan, captura):
    """Component experiment on the installed V2 plan, not complete V2 readout.

All input bits are fixed in the supplied common capture. This therefore
does NOT transport pre-capture joint signal/phase relations into Fourier.
The returned pairs must not be advertised as that missing implementation.
"""
    if type(captura) is not tuple:
        raise ValueError('Se requiere una captura inmutable')
    graph, work_width, fourier = preparar_conexion_modular_fourier(plan)
    resolved = graph.resolver_captura(captura)
    return ConexionCapturadaV2(resolved.salidas,
                              transformar_captura(resolved.salidas[work_width:]),
                              len(graph.nodos), len(fourier))


def preparar_conexion_modular_fourier(plan):
    """Prepare existing relations and wiring without receiving input values."""
    if not isinstance(plan, PreparacionV):
        raise ValueError('Se requiere el plan preparado de V2')
    operations = plan.operaciones
    split = 0
    while split < len(operations) and operations[split][0] == 'h':
        split += 1
    if not split:
        raise ValueError('Faltan las entradas de control de V2')
    controls = tuple(op[1] for op in operations[:split])
    work_width = plan.unidades - split
    if (work_width < 1 or split != 2 * work_width
            or controls != tuple(range(work_width, plan.unidades))):
        raise ValueError('El cableado de controles no corresponde a V2')
    modular = operations[split:2 * split]
    if len(modular) != split or any(
            len(op) != 5 or op[0] != 'multiplicacion_modular_controlada'
            or op[1] != control or tuple(op[2]) != tuple(range(work_width))
            for op, control in zip(modular, controls)):
        raise ValueError('La cadena modular no corresponde al plan de V2')
    fourier = fourier_inversa(controls)
    expected = tuple((block.nombre, *block.puertos) if block.angulo is None
                     else (block.nombre, *block.puertos, block.angulo)
                     for block in fourier)
    if operations[2 * split:] != expected:
        raise ValueError('No se sustituye ni omite ninguna operacion Fourier del plan')
    initial = tuple(plan.inicial[:work_width]) + (None,) * split
    graph = propagar_conocidos(PreparacionV(plan.unidades, initial, modular))
    return graph, work_width, fourier


def transformar_captura(entradas):
    """Return output signal pairs, not new measured bits or probabilities.

No source callback is accepted: all inputs belong to one immutable capture.
Only two channels per port are retained, never a joint amplitude register.
"""
    validar_captura_binaria(entradas)
    return transformar_cableado_capturado(entradas, fourier_inversa(range(len(entradas))))


def validar_captura_binaria(entradas):
    if (type(entradas) is not tuple or not entradas
            or any(type(bit) is not int or bit not in (0, 1) for bit in entradas)):
        raise ValueError('Fourier recibe una captura binaria inmutable no vacia')


def transformar_cableado_capturado(entradas, bloques):
    """Evaluate already prepared wiring; inputs must be a captured bit tuple."""
    validar_captura_binaria(entradas)
    pairs = [(1 + 0j, 0j) if bit == 0 else (0j, 1 + 0j) for bit in entradas]
    for block in bloques:
        if block.nombre == 'swap':
            a, b = block.puertos
            pairs[a], pairs[b] = pairs[b], pairs[a]
        elif block.nombre == 'h':
            port, = block.puertos
            pairs[port] = block.transformar_par(*pairs[port])
        elif block.nombre == 'cp':
            a, b = block.puertos
            for fixed, other in ((a, b), (b, a)):
                s0, s1 = pairs[fixed]
                if s1 == 0 and s0 != 0:
                    break
                if s0 == 0 and s1 != 0:
                    pairs[other] = Bloque('fase', (other,), block.angulo).transformar_par(*pairs[other])
                    break
            else:
                raise RuntimeError('La conexion requiere senales conjuntas, no pares separados')
        else:
            raise RuntimeError('Operacion Fourier no implementada: ' + block.nombre)
    return tuple(pairs)
