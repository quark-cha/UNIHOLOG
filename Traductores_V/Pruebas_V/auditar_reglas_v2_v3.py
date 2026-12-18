"""Run current V construction regressions and bind evidence to its code. HL3."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys
import unittest

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent


def main():
    suite = unittest.defaultTestLoader.loadTestsFromNames(['test_v2_compuesta', 'test_v3_diferida'])
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    files = [ROOT/name for name in ('auditar_reglas_v2_v3.py', 'test_v2_compuesta.py', 'test_v3_diferida.py')]
    files += [ROOT.parent/name for name in ('v2_compuesta.py', 'vf.py', 'fourier_captura_v.py',
              'v3_diferida.py', 'circuito_senales_v.py', 'comparador_temporal_v.py',
              'latch_v.py', 'v_relacional.py', 'operaciones_senales.py', 'propagacion_conocidos.py',
              'protocolo_q3.py')]
    report = {
        'tipo': 'AUDITORIA_REGLAS_CONSTRUCCION_V2_V3',
        'fecha_utc': datetime.now(timezone.utc).isoformat(),
        'pruebas': result.testsRun, 'fallos': len(result.failures), 'errores': len(result.errors),
        'correcto': result.wasSuccessful(),
        'reglas_comprobadas': [
            'Preparacion sin consultar referencias ni resolver las salidas desconocidas',
            'Calculo de senales V3 aplazado al disparo; Vf fija sus Q_vbits dentro del disparo',
            'Un reloj exterior y un t0 compartido por fuentes y propagacion',
            'Fuentes declaradas separadas no son alias del mismo objeto',
            'Relaciones compartidas conservadas sin nuevas lecturas',
            'Lectura previa bloqueada; una captura por preparacion, sin reintentos al fallar',
            'Sin importaciones de generadores aleatorios, estadistica o evaluadores Q en los nucleos auditados',
            'Sin tabla global de amplitudes en las rutas examinadas'
        ],
        'alcance': 'Regresiones del software instalado. No prueba aislamiento contra inspeccion, independencia estadistica, equivalencia Q ni latencia fisica simultanea.',
        'comparacion_Q_ejecutada': False,
        'codigo_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    }
    (ROOT/'auditoria_reglas_v2_v3.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print('Reglas V2/V3:', report['pruebas'], 'pruebas;', 'CORRECTO' if report['correcto'] else 'REVISAR')
    return 0 if result.wasSuccessful() else 1


if __name__ == '__main__':
    raise SystemExit(main())
