"""Save current component evidence without claiming a complete V2 capture. HL3."""

import hashlib
import json
from pathlib import Path
import sys
import unittest

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT.parent))

from fourier_captura_v import conectar_captura_modular_fourier
from test_conexion_capturada_v2 import preparar


def main():
    names = ('test_entradas_intermedias_v2', 'test_fourier_captura_v',
             'test_conexion_capturada_v2')
    suite = unittest.defaultTestLoader.loadTestsFromNames(names)
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    if not result.wasSuccessful():
        return 1
    rows = []
    for n, a in ((15, 2), (21, 2)):
        _, plan = preparar(n, a)
        b, m = n.bit_length(), 2 * n.bit_length()
        capture = (1,) + (0,) * (b - 1) + (1,) + (0,) * (m - 1)
        output = conectar_captura_modular_fourier(plan, capture)
        rows.append({'n': n, 'a': a, 'captura_de_ensayo': capture,
                     'salida_modular': output.salida_modular,
                     'senales_fourier': [[[v.real, v.imag] for v in pair]
                                         for pair in output.senales_fourier],
                     'nodos_modulares': output.nodos_modulares,
                     'operaciones_fourier': output.operaciones_fourier})
    _, p2 = preparar(15, 2)
    _, p4 = preparar(15, 4)
    capture = (1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0)
    r2 = conectar_captura_modular_fourier(p2, capture)
    r4 = conectar_captura_modular_fourier(p4, capture)
    files = [Path(__file__), *(ROOT/(name+'.py') for name in names),
             *(ROOT.parent/name for name in ('fourier_captura_v.py', 'vf.py',
               'propagacion_conocidos.py', 'operaciones_senales.py', 'v_relacional.py'))]
    report = {
        'tipo': 'COMPONENTES_CONEXION_CAPTURADA_V2',
        'pruebas_superadas': result.testsRun,
        'Vf_informe_independiente': 'precondicion_vf.json',
        'casos': rows,
        'medida_real_V2': False,
        'reloj_consultado': False,
        'Q_consultado': False,
        'tabla_global_de_estados': False,
        'se_ha_cambiado_la_realizacion_principal': False,
        'diagnostico_conexion_bits_solamente': {
            'misma_captura_n15_a2_y_a4': capture,
            'trabajo_modular_diferente': r2.salida_modular[:4] != r4.salida_modular[:4],
            'senales_fourier_iguales': r2.senales_fourier == r4.senales_fourier,
            'causa': 'En esta ruta Fourier transforma los controles fijados tras el disparo; '
                     'la multiplicacion modular cambia el trabajo, no los controles.',
            'alcance': 'Limite de este componente, no refutacion de la maquina V.'},
        'estado_V2': 'INFORME_DE_COMPONENTES_NO_EVALUA_LA_EJECUCION_COMPLETA',
        'alcance': 'Pruebas de la captura inmutable compartida, de Fourier sobre bits fijados '
                   'y de su conexion de componentes. No es una ejecucion completa de V2 '
                   'ni una comparacion de equivalencia con Q2.',
        'codigo_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in files}}
    target = ROOT/'conexion_capturada_v2.json'
    target.write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(result.testsRun, 'pruebas de componentes correctas; ejecucion completa en su informe separado')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
