"""Propagate declared Boolean knowledge without reading unknown signals. HL3.

None means unknown to this analysis, not a third physical state. Nodes
describe connections and identities; they contain no sampled unknown bits.
"""

from dataclasses import dataclass
import math


class PuertaSinReglaDePropagacion(ValueError):
    pass


@dataclass(frozen=True)
class ResultadoPropagacion:
    salidas: tuple
    valores_nodos: tuple


@dataclass(frozen=True)
class ConocimientoPreparado:
    nodos: tuple
    puertos: tuple
    entradas_declaradas: tuple

    @property
    def salidas_conocidas(self):
        return tuple(self.nodos[index][1] if self.nodos[index][0] == 'constante'
                     else None for index in self.puertos)

    def resolver_captura(self, entradas):
        """Resolve dependencies from ONE immutable capture, with no new read."""
        if type(entradas) is not tuple:
            raise ValueError('La propagacion recibe una captura inmutable, no una fuente que pueda volver a leerse')
        inputs = entradas
        if (len(inputs) != len(self.entradas_declaradas)
                or any(type(v) is not int or v not in (0, 1) for v in inputs)):
            raise ValueError('Se requiere una captura binaria por entrada')
        if any(known is not None and known != bit
               for known, bit in zip(self.entradas_declaradas, inputs)):
            raise ValueError('La captura contradice una entrada expresamente fijada')
        values = []
        for name, *args in self.nodos:
            if name == 'constante':
                value = args[0]
            elif name == 'entrada_desconocida':
                value = inputs[args[0]]
            elif name == 'not':
                value = 1 - values[args[0]]
            elif name == 'xor':
                value = values[args[0]] ^ values[args[1]]
            elif name == 'and':
                value = values[args[0]] & values[args[1]]
            elif name == 'or':
                value = values[args[0]] | values[args[1]]
            elif name == 'modular_controlada':
                control, work, multiplier, modulus = args
                word = sum(values[index] << i for i, index in enumerate(work))
                value = multiplier * word % modulus if values[control] and word < modulus else word
            elif name == 'bit':
                value = (values[args[0]] >> args[1]) & 1
            else:
                raise ValueError('Relacion no implementada: ' + name)
            values.append(value)
        return ResultadoPropagacion(tuple(values[i] for i in self.puertos), tuple(values))


class _Relaciones:
    def __init__(self):
        self.nodes = [('constante', 0), ('constante', 1)]
        self.cache = {node: i for i, node in enumerate(self.nodes)}

    def node(self, operation, *arguments):
        key = (operation, *arguments)
        if key not in self.cache:
            self.cache[key] = len(self.nodes)
            self.nodes.append(key)
        return self.cache[key]

    def inverse(self, a):
        if a in (0, 1):
            return 1 - a
        node = self.nodes[a]
        return node[1] if node[0] == 'not' else self.node('not', a)

    def binary(self, operation, a, b):
        a, b = sorted((a, b))
        complement = (self.nodes[a] == ('not', b) or self.nodes[b] == ('not', a))
        if operation == 'xor':
            if a == b:
                return 0
            if complement:
                return 1
            if a == 0:
                return b
            if a == 1:
                return self.inverse(b)
        elif operation == 'and':
            if a == 0 or complement:
                return 0
            if a == 1 or a == b:
                return b
        elif operation == 'or':
            if a == 1 or b == 1 or complement:
                return 1
            if a == 0 or a == b:
                return b
        return self.node(operation, a, b)


def propagar_conocidos(plan):
    """Return sound deductions and residual connections, never a readout.

    This pass covers the declared Boolean gates only. It explicitly stops
    on signal gates instead of treating them as Boolean unknowns.
    """
    if type(plan.unidades) is not int or plan.unidades < 1:
        raise ValueError('Numero de unidades invalido')
    if (len(plan.inicial) != plan.unidades
            or any(v is not None and (type(v) is not int or v not in (0, 1))
                   for v in plan.inicial)):
        raise ValueError('Cada entrada debe estar fijada en 0, 1 o declarada desconocida con None')
    graph = _Relaciones()
    ports = [v if v is not None else graph.node('entrada_desconocida', i)
             for i, v in enumerate(plan.inicial)]
    for operation in plan.operaciones:
        name, *indexes = operation
        if name == 'multiplicacion_modular_controlada':
            if len(indexes) != 4:
                raise ValueError('Relacion modular invalida')
            control, work, multiplier, modulus = indexes
            if not isinstance(work, (tuple, list)):
                raise ValueError('Los puertos de trabajo deben formar una secuencia')
            work = tuple(work)
            if (type(control) is not int or not 0 <= control < plan.unidades
                    or not work or any(type(i) is not int or not 0 <= i < plan.unidades for i in work)
                    or control in work or len(set(work)) != len(work)
                    or type(modulus) is not int or not 2 <= modulus <= 1 << len(work)
                    or type(multiplier) is not int or not 1 <= multiplier < modulus
                    or math.gcd(multiplier, modulus) != 1):
                raise ValueError('Puertos o parametros modulares invalidos')
            if ports[control] == 0 or multiplier == 1:
                continue
            word_nodes = tuple(ports[i] for i in work)
            if ports[control] == 1 and all(i in (0, 1) for i in word_nodes):
                word = sum(v << i for i, v in enumerate(word_nodes))
                value = multiplier * word % modulus if word < modulus else word
                for i, port in enumerate(work):
                    ports[port] = (value >> i) & 1
            else:
                group = graph.node('modular_controlada', ports[control], word_nodes, multiplier, modulus)
                for i, port in enumerate(work):
                    ports[port] = graph.node('bit', group, i)
            continue
        arity = (1 if name == 'not' else 3 if name in ('ccx', 'toffoli', 'or_xor')
                 else 2 if name in ('cnot', 'xor', 'and', 'or', 'swap') else None)
        if arity is None:
            raise PuertaSinReglaDePropagacion(name)
        if (len(indexes) != arity
                or any(type(i) is not int or not 0 <= i < plan.unidades for i in indexes)
                or len(set(indexes)) != arity):
            raise ValueError('Puertos invalidos')
        if name == 'not':
            target = indexes[0]
            ports[target] = graph.inverse(ports[target])
        elif name == 'swap':
            a, b = indexes
            ports[a], ports[b] = ports[b], ports[a]
        elif arity == 3:
            a, b, target = indexes
            middle = graph.binary('or' if name == 'or_xor' else 'and', ports[a], ports[b])
            ports[target] = graph.binary('xor', ports[target], middle)
        else:
            a, target = indexes
            ports[target] = graph.binary('xor' if name == 'cnot' else name, ports[a], ports[target])
    return ConocimientoPreparado(tuple(graph.nodes), tuple(ports), tuple(plan.inicial))
