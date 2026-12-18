"""V-only experiment runner. Code: HL3; project author: Victor Estrada Diaz."""

import argparse
from datetime import datetime, timezone
import hashlib
import importlib
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
from ejecucion_v import ejecutar
from latch_v import LatchV
from protocolo_q3 import validate
from v1 import V1
from v2 import V2
from v3 import V3


class EntradaOraculo:
    def __init__(self, tabla):
        if (not isinstance(tabla, list) or len(tabla) != 2
                or any(type(v) is not int or v not in (0, 1) for v in tabla)):
            raise ValueError('La tabla del oraculo debe contener dos bits')
        self._tabla = tuple(tabla)

    def operaciones_v(self, control=0, target=1):
        first, second = self._tabla
        return ((('not', target),) if first else ()) + (
            (('cnot', control, target),) if first != second else ())


def validar_datos(data, kind):
    if not isinstance(data, dict) or data.get('maquina') != kind:
        raise ValueError('El archivo no corresponde a ' + kind)
    if data.get('orden_bits') != 'q0_lsb':
        raise ValueError('Se requiere orden q0_lsb')
    cases = data.get('casos')
    if not isinstance(cases, list) or not cases:
        raise ValueError('Se requiere al menos un caso')
    identifiers = set()
    for case in cases:
        if not isinstance(case, dict):
            raise ValueError('Cada caso debe ser un objeto')
        identifier = case.get('id')
        if not isinstance(identifier, str) or not identifier or identifier in identifiers:
            raise ValueError('Cada caso necesita un id unico')
        identifiers.add(identifier)
        fields = {'id', 'tabla'} if kind == 'V1' else {'id', 'n', 'a'} if kind == 'V2' else {'id', 'protocolo'}
        if set(case) != fields:
            raise ValueError('Campos inesperados en la entrada de ' + kind)
        if kind == 'V1':
            EntradaOraculo(case['tabla'])
        elif kind == 'V2':
            V2(case['n'], case['a'])
        else:
            validate(case['protocolo'])
    return cases


def run(data, kind, factory=None):
    cases = validar_datos(data, kind)
    rows = []
    for case in cases:
        circuit_input = json.loads(json.dumps(case))
        try:
            # Only declared input crosses this boundary; Q has no role here.
            realization = None if factory is None else LatchV(factory(circuit_input))
            if kind == 'V1':
                instance = V1(realizacion=realization)
                report = ejecutar(instance, oracle=EntradaOraculo(case['tabla']))
            elif kind == 'V2':
                instance = V2(case['n'], case['a'], realizacion=realization)
                report = ejecutar(instance)
            else:
                instance = V3(case['protocolo'], realizacion=realization)
                report = ejecutar(instance)
            if report['status'] == 'MEDIDO' and kind == 'V2':
                report['valor_control'] = instance.valor_control()
        except Exception as error:
            report = {'status': 'ERROR_EJECUCION', 'tipo': type(error).__name__,
                      'motivo': str(error), 'bits_q0_lsb': None, 't0': None}
        rows.append({'id': case['id'], 'entrada': case, 'ejecucion_v': report})
    completed = sum(row['ejecucion_v']['status'] == 'MEDIDO' for row in rows)
    return {'formato': 'ES52_PRUEBA_V_1', 'maquina': kind,
            'fecha_utc': datetime.now(timezone.utc).isoformat(),
            'orden_bits': 'q0_lsb', 'casos': rows,
            'resumen': {'casos': len(rows), 'medidas': completed,
                        'pendientes': sum(r['ejecucion_v']['status'] not in ('MEDIDO', 'ERROR_EJECUCION') for r in rows),
                        'errores': sum(r['ejecucion_v']['status'] == 'ERROR_EJECUCION' for r in rows)},
            'comparacion_q': 'SEPARADA_Y_POSTERIOR',
            'sin_lecturas_previas_de_fase': True}


def ejecutar_archivo(kind):
    parser = argparse.ArgumentParser(description='Una preparacion y una medida por caso de ' + kind)
    parser.add_argument('--datos', type=Path, default=ROOT / ('data_' + kind.lower() + '.json'))
    parser.add_argument('--salida', type=Path, default=ROOT / ('resultados_' + kind.lower() + '.json'))
    parser.add_argument('--circuito', default='circuito_senales_v:crear_circuito',
                        help='Modulo:funcion que construye el circuito V con su entrada')
    args = parser.parse_args()
    if args.salida.resolve() == args.datos.resolve():
        parser.error('El resultado no puede sustituir los datos originales')
    if args.salida.exists():
        previous = json.loads(args.salida.read_text(encoding='utf-8'))
        if previous.get('formato') != 'ES52_PRUEBA_V_1' or previous.get('maquina') != kind:
            parser.error('El destino contiene otro documento; no se modifica')
    factory = None
    if args.circuito:
        module, method = args.circuito.rsplit(':', 1)
        factory = getattr(importlib.import_module(module), method)
    source = args.datos.read_bytes()
    try:
        report = run(json.loads(source.decode('utf-8')), kind, factory)
    except (ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
    report['datos_sha256'] = hashlib.sha256(source).hexdigest()
    report['circuito'] = args.circuito
    modules = ['v1.py', 'v2.py', 'v3.py', 'v_relacional.py', 'operaciones_senales.py',
               'ejecucion_v.py', 'protocolo_q3.py', 'latch_v.py', 'circuito_logico_v.py',
               'propagacion_conocidos.py', 'comparador_temporal_v.py', 'circuito_senales_v.py']
    report['codigo_sha256'] = {name: hashlib.sha256((ROOT.parent / name).read_bytes()).hexdigest()
                               for name in modules}
    report['codigo_sha256']['pruebas_v.py'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    args.salida.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    for row in report['casos']:
        print(kind, row['id'], row['ejecucion_v']['status'])
    print('Informe:', args.salida)
    return 0 if report['resumen']['medidas'] == report['resumen']['casos'] else 2
