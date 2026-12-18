"""Verify Vf's own contract before testing its use inside V2. HL3."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys
import unittest

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))


def main():
    suite = unittest.defaultTestLoader.loadTestsFromName('test_vf')
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    if not result.wasSuccessful():
        return 1
    files = [Path(__file__), ROOT/'test_vf.py',
             *(ROOT.parent/name for name in ('vf.py', 'fourier_captura_v.py',
               'operaciones_senales.py', 'propagacion_conocidos.py', 'v_relacional.py'))]
    report = {
        'tipo': 'PRECONDICION_VF', 'fecha_utc': datetime.now(timezone.utc).isoformat(),
        'estado': 'PROTOCOLO_VF_DISPARO_VERIFICADO',
        'pruebas_superadas': result.testsRun,
        'anchos_ensayados': [1, 2, 4, 8, 10, 32],
        'contrato': {
            'preparacion': 'Cableado y entradas Q_vbits conectadas; sin consultar sus valores.',
            'entrada': 'Q_vbits con relaciones; Vf fija sus entradas dentro de colapsar(t0).',
            'instante': 'El mismo t0 recibido de la maquina exterior; no hay reloj interno.',
            'transformacion': 'Resolver el grafo con la captura comun y aplicar Fourier inversa a esos valores.',
            'salida': 'Pares de senales; bloqueados antes de propagar y cacheados despues.',
            'capturas': 'Una por preparacion; no se cambia de entrada ni de instante.'},
        'V2_ejecutada': False, 'Q_consultado': False,
        'estadistica_requerida_como_precondicion': False,
        'propagacion_de_entradas_relacionadas': 'GRAFO_EVALUADO_UNA_VEZ_DESDE_CAPTURA_COMUN',
        'equivalencia_general_con_Fourier_Q_verificada': False,
        'alcance': 'Precondicion independiente de modulo para la composicion. '
                   'No incorpora resultados de V2 ni demuestra por si sola su equivalencia con Q2.',
        'codigo_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in files}}
    (ROOT/'precondicion_vf.json').write_text(
        json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print('Vf:', result.testsRun, 'pruebas propias correctas; precondicion separada de V2')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
