"""Compose the installed V2 modular relations and locate the Fourier boundary. HL3.

This is a wiring/component test, not another V machine or a completed run.
Unknown source ports remain identifiers; test tuples are not machine readouts.
"""

import hashlib
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
from propagacion_conocidos import propagar_conocidos
from v_relacional import PreparacionV, V2Relacional


def dependencies(graph):
    result = []
    for name, *args in graph.nodos:
        if name == 'constante':
            sources = frozenset()
        elif name == 'entrada_desconocida':
            sources = frozenset((args[0],))
        elif name in ('not', 'bit'):
            sources = result[args[0]]
        elif name == 'modular_controlada':
            sources = result[args[0]].union(*(result[index] for index in args[1]))
        else:
            sources = result[args[0]] | result[args[1]]
        result.append(sources)
    return result


def main():
    data = json.loads((ROOT/'data_v2.json').read_text(encoding='utf-8'))
    rows = []
    for case in data['casos']:
        n, a = case['n'], case['a']
        b, m = n.bit_length(), 2*n.bit_length()
        machine = V2Relacional(n, a)
        machine.execute()
        plan = machine.preparacion()
        assert plan.operaciones[:m] == tuple(('h', i) for i in range(b, b+m))
        modular = plan.operaciones[m:2*m]
        assert all(op[0] == 'multiplicacion_modular_controlada' for op in modular)
        swaps = []
        stop = 2*m
        while stop < len(plan.operaciones) and plan.operaciones[stop][0] == 'swap':
            swaps.append(plan.operaciones[stop])
            stop += 1
        initial = (1,) + (0,)*(b-1) + (None,)*m
        graph = propagar_conocidos(PreparacionV(plan.unidades, initial, modular+tuple(swaps)))
        assert machine.estado_observado() == ('@',)*plan.unidades
        deps = dependencies(graph)
        work_sources = frozenset().union(*(deps[graph.puertos[i]] for i in range(b)))
        known_zero, free_h, free_cp, pending = set(), [], [], None
        for index in range(stop, len(plan.operaciones)):
            operation = plan.operaciones[index]
            name, *ports = operation
            if name == 'h' and not deps[graph.puertos[ports[0]]] & work_sources:
                # This source is still an untouched factor H|0>; H again fixes 0.
                assert ports[0] not in known_zero
                known_zero.add(ports[0])
                free_h.append({'indice': index, 'operacion': operation, 'salida_fijada': 0})
            elif name == 'cp' and (ports[0] in known_zero or ports[1] in known_zero):
                free_cp.append({'indice': index, 'operacion': operation})
            else:
                pending = {'indice': index, 'operacion': operation,
                           'fuentes_del_puerto': sorted(deps[graph.puertos[ports[0]]]),
                           'fuentes_compartidas_con_trabajo': sorted(work_sources)}
                break
        assert pending is not None and pending['operacion'][0] == 'h'
        # Polynomially many fixed component-test tuples, no enumeration of 2**m.
        exponents = sorted({0, 1, 3, (1 << m)-1, *(1 << i for i in range(m))})
        for exponent in exponents:
            captured = (1,) + (0,)*(b-1) + tuple((exponent >> i) & 1 for i in range(m))
            resolved = graph.resolver_captura(captured).salidas
            assert sum(resolved[i] << i for i in range(b)) == pow(a, exponent, n)
            assert resolved[b:] == tuple(reversed(captured[b:]))
        assert len(graph.nodos) <= 2+m+m*(b+1)
        rows.append({'id': case['id'], 'unidades': plan.unidades,
                     'entradas_declaradas_tras_H': initial,
                     'conexiones_modulares': modular, 'swaps_antes_de_Fourier': swaps,
                     'nodos_preparados': graph.nodos, 'puertos_preparados': graph.puertos,
                     'numero_nodos': len(graph.nodos),
                     'fuentes_que_influyen_en_trabajo': sorted(work_sources),
                     'ensayos_de_componentes_fijados': len(exponents),
                     'H_libres_con_salida_cero_deducida': free_h,
                     'CP_sin_efecto_por_puerto_cero': free_cp,
                     'primera_H_sobre_senales_relacionadas': pending,
                     'estado': 'COMPOSICION_RELACIONAL_VERIFICADA_FOURIER_CONJUNTA_PENDIENTE',
                     'captura_de_V2_completa': False})
    files = [Path(__file__), ROOT/'data_v2.json', ROOT.parent/'v_relacional.py',
             ROOT.parent/'propagacion_conocidos.py', ROOT.parent/'operaciones_senales.py']
    report = {'tipo': 'PUENTE_RELACIONAL_MODULAR_FOURIER_V2', 'casos': rows,
              'tabla_global_de_estados': False, 'Q_consultado': False,
              'lecturas_de_maquina_preparada': 0,
              'alcance': 'Composicion de las relaciones existentes, sin medir el control. '
                         'Las deducciones H-H y CP con puerto cero son algebraicas. '
                         'No se afirma ejecutada la Fourier conjunta pendiente ni se altera V2.',
              'codigo_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in files}}
    (ROOT/'puente_modular_fourier_v2.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    for row in rows:
        print(row['id'], ':', row['numero_nodos'], 'nodos,',
              len(row['H_libres_con_salida_cero_deducida']), 'H libres; primera H conjunta:',
              row['primera_H_sobre_senales_relacionadas']['indice'])


if __name__ == '__main__':
    main()
