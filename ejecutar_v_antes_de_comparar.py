"""Execute V without importing Q; consume an optional reference only afterwards."""

import argparse
import hashlib
import importlib
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'Traductores_V'))
from ejecucion_v import ejecutar
from latch_v import LatchV
from protocolo_q3 import make_circuit
from v1 import V1
from v2 import V2
from v3 import V3


class EntradaOraculo:
    """Input truth table compiled to NOT/CNOT, never a supplied output."""

    def __init__(self, table):
        self.table = tuple(table)

    def operaciones_v(self, control=0, target=1):
        f0, f1 = self.table
        return ((('not', target),) if f0 else ()) + (
            (('cnot', control, target),) if f0 != f1 else ())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--circuito', help='Local module:function creating a fresh V circuit per case')
    parser.add_argument('--referencia', type=Path,
                        help='Prior Q observations as JSON, read only after V finishes')
    parser.add_argument('--informe', type=Path, required=True)
    args = parser.parse_args()
    if args.informe.exists():
        parser.error('El informe ya existe; usa otro destino para no perder el original')
    if args.referencia and args.informe.resolve() == args.referencia.resolve():
        parser.error('El informe no puede sustituir la referencia')
    factory = None
    if args.circuito:
        module, function = args.circuito.rsplit(':', 1)
        factory = getattr(importlib.import_module(module), function)
    spec = make_circuit(3, cycles=1)
    inputs = [{'caso': 'V1/' + name, 'maquina': 'V1', 'tabla': table}
              for name, table in [('constant_0', [0, 0]), ('constant_1', [1, 1]),
                                  ('identity', [0, 1]), ('inverter', [1, 0])]]
    inputs += [{'caso': 'V2/N15_a2', 'maquina': 'V2', 'n': 15, 'a': 2},
               {'caso': 'V3/3_unidades_1_ciclo', 'maquina': 'V3', 'protocolo': spec}]
    results = []
    for data in inputs:
        # The factory receives only the declared input, never the Q reference.
        realization = None if factory is None else LatchV(factory(json.loads(json.dumps(data))))
        kind = data['maquina']
        if kind == 'V1':
            instance = V1(realizacion=realization)
            output = ejecutar(instance, oracle=EntradaOraculo(data['tabla']))
        elif kind == 'V2':
            output = ejecutar(V2(data['n'], data['a'], realizacion=realization))
        else:
            output = ejecutar(V3(data['protocolo'], realizacion=realization))
        results.append({'entrada': data, 'ejecucion_v': output})
    # No reference is opened until ALL V executions above have finished.
    comparison = {'estado': 'SIN_REFERENCIA'}
    completed = all(row['ejecucion_v']['status'] == 'MEDIDO' for row in results)
    if args.referencia and not completed:
        comparison = {'estado': 'NO_COMPARADO_SIN_FINALIZAR_V',
                      'referencia_leida': False}
    elif args.referencia:
        reference = json.loads(args.referencia.read_text(encoding='utf-8'))
        comparisons = []
        for row in results:
            case, output = row['entrada']['caso'], row['ejecucion_v']
            ref = reference.get(case)
            if output['status'] != 'MEDIDO':
                state = 'SIN_MEDIDA_V'
            elif ref is None:
                state = 'SIN_REFERENCIA_DEL_CASO'
            elif ref.get('entrada') != row['entrada']:
                state = 'ENTRADAS_NO_COINCIDEN'
            else:
                state = 'COINCIDE_LECTURA' if output['bits_q0_lsb'] == ref.get('bits_q0_lsb') else 'DIFIERE_LECTURA'
            comparisons.append({'caso': case, 'estado': state})
        comparison = {'estado': 'COMPARACION_POSTERIOR_DE_LECTURAS',
                      'casos': comparisons,
                      'alcance': 'Una lectura coincidente o distinta no establece equivalencia '
                                 'ni refutacion de maquinas con resultados variables.'}
    files = ['v1.py', 'v2.py', 'v3.py', 'v_relacional.py',
             'operaciones_senales.py', 'protocolo_q3.py', 'latch_v.py']
    report = {'orden': ['ejecuciones_V', 'lectura_referencia', 'comparacion'],
              'circuito_conectado': args.circuito, 'resultados': results,
              'comparacion': comparison,
              'sha256': {name: hashlib.sha256((ROOT / 'Traductores_V' / name).read_bytes()).hexdigest()
                         for name in files}}
    args.informe.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    for row in results:
        print(row['entrada']['caso'], row['ejecucion_v']['status'])
    return 0 if all(row['ejecucion_v']['status'] == 'MEDIDO' for row in results) else 2


if __name__ == '__main__':
    raise SystemExit(main())
