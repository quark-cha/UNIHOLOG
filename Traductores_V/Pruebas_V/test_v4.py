"""Pruebas locales de la integracion H en V4; sin Q durante la ejecucion. HL3."""

import hashlib
import json
import math
from pathlib import Path
import sys
import unittest

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from circuito_senales_v import ConexionSenalesPendiente
from comparador_temporal_v import ReferenciaPeriodica
from operaciones_senales import Bloque
from v4 import V4


class FuenteContada:
    def __init__(self, valor):
        self.referencia = ReferenciaPeriodica(eta=2 * math.pi * valor)
        self.llamadas = []

    def valor(self, t0):
        self.llamadas.append(t0)
        return self.referencia.valor(t0)


class IntegracionV4(unittest.TestCase):
    capturas = []

    def ejecutar(self, inicial, operaciones, t0, **kwargs):
        relojes = []
        maquina = V4(len(inicial), operaciones, inicial=inicial,
                     reloj=lambda: relojes.append(t0) or t0, **kwargs)
        maquina.execute()
        self.assertEqual(relojes, [])
        for lector in (maquina.read, maquina.auditoria_realizacion):
            with self.assertRaises(RuntimeError):
                lector()
        salida = maquina.capture_t0()
        self.assertEqual(maquina.capture_t0(), salida)
        self.assertEqual(relojes, [t0])
        auditoria = maquina.auditoria_realizacion()
        self.assertEqual(auditoria['capturas'], 1)
        circuito = auditoria['circuito']
        self.assertEqual(circuito['t0'], t0)
        self.assertEqual(circuito['bits_salida_en_t0'], list(salida))
        self.assertFalse(circuito['tabla_amplitudes_conjuntas'])
        self.assertFalse(circuito['reejecuta_prefijo_senales_al_medir'])
        self.assertEqual(circuito['lecturas_adicionales_en_propagacion'], 0)
        self.capturas.append({'inicial': inicial, 'operaciones': operaciones,
                              'salida': salida, 'auditoria': auditoria})
        return maquina, circuito

    def test_h_sin_lectura_previa(self):
        for inicial in (0, 1):
            for t0, esperado in ((.25, 0), (.75, 1)):
                fuente = FuenteContada(0)
                maquina = V4(1, [('h', 0)], inicial=(inicial,),
                             referencia=fuente, reloj=lambda: t0)
                maquina.execute()
                self.assertEqual(fuente.llamadas, [])
                with self.assertRaises(RuntimeError):
                    maquina.read()
                self.assertEqual(maquina.capture_t0(), (esperado,))
                self.assertEqual(maquina.capture_t0(), (esperado,))
                self.assertEqual(fuente.llamadas, [t0])

    def test_h_h_restaura_entrada(self):
        for inicial in (0, 1):
            for t0 in (.125, .375, .625, .875):
                maquina, _ = self.ejecutar((inicial,), (('h', 0), ('h', 0)), t0)
                self.assertEqual(maquina.read(), (inicial,))

    def test_interferencia_fase_y_conservacion(self):
        # Contraste analitico externo de una unidad, posterior a cada captura.
        # No representa la equivalencia completa de una arquitectura Q4.
        for inicial in (0, 1):
            for fase in (0., math.pi / 4, math.pi / 2, math.pi, 3 * math.pi / 2):
                for t0 in (.125, .375, .625, .875):
                    operaciones = (('h', 0), ('fase', 0, fase), ('h', 0))
                    maquina, audit = self.ejecutar((inicial,), operaciones, t0)
                    senal = audit['senales_capturadas'][0]
                    esperado = (math.cos(fase / 2)**2 if inicial == 0
                                else math.sin(fase / 2)**2)
                    self.assertAlmostEqual(senal['w'], esperado, places=12)
                    norma = sum(sum(v*v for v in senal[k]) for k in ('s0', 's1'))
                    self.assertAlmostEqual(norma, 1., places=12)
                    self.assertEqual(maquina.read(), (0 if senal['r'] < esperado else 1,))

    def test_interferencia_y_propagacion_comparten_disparo(self):
        for t0 in (.25, .75):
            ops = (('h', 0), ('fase', 0, math.pi / 2), ('h', 0),
                   ('cnot', 0, 1), ('cnot', 1, 2), ('not', 2))
            maquina, audit = self.ejecutar((0, 0, 0), ops, t0)
            bit = maquina.read()[0]
            self.assertEqual(maquina.read(), (bit, bit, 1-bit))
            self.assertEqual(audit['nodos_relacion_resueltos'], len(audit['nodos_relacion']))

    def test_referencias_por_puerto_en_un_mismo_t0(self):
        fuentes = {0: FuenteContada(.25), 1: FuenteContada(.75)}
        maquina, _ = self.ejecutar((0, 0), (('h', 0), ('h', 1)), 0.,
                                  referencias=fuentes)
        self.assertEqual(maquina.read(), (0, 1))
        self.assertEqual([f.llamadas for f in fuentes.values()], [[0.], [0.]])

    def test_no_factoriza_acoplamiento_pendiente(self):
        maquina = V4(2, [('h', 0), ('cnot', 0, 1), ('h', 0)], inicial=(0, 0))
        with self.assertRaises(ConexionSenalesPendiente):
            maquina.execute()
        with self.assertRaises(RuntimeError):
            maquina.capture_t0()

    def test_fuentes_no_declaradas_no_se_sustituyen(self):
        maquina = V4(1, [('h', 0)], inicial=(None,))
        with self.assertRaises(ConexionSenalesPendiente):
            maquina.execute()

    def test_no_reutiliza_fuente_para_dos_entradas(self):
        fuente = FuenteContada(0)
        maquina = V4(2, [('h', 0), ('h', 1)], inicial=(0, 0),
                     referencias={0: fuente, 1: fuente}, reloj=lambda: .25)
        maquina.execute()
        with self.assertRaises(ConexionSenalesPendiente):
            maquina.capture_t0()
        self.assertEqual(fuente.llamadas, [])

    def test_disparo_real(self):
        maquina = V4(1, [('h', 0), ('h', 0)], inicial=(1,))
        maquina.execute()
        self.assertEqual(maquina.capture_t0(), (1,))
        self.assertTrue(math.isfinite(maquina.instante_medida()))

    def test_identidad_simbolica_sin_valores_asignados(self):
        import sympy as sp
        s0, s1 = sp.symbols('s0 s1')
        h = Bloque('h', (0,))
        restaurada = h.transformar_par(*h.transformar_par(s0, s1, simbolico=True), simbolico=True)
        self.assertEqual(tuple(sp.simplify(a-b) for a, b in zip(restaurada, (s0, s1))), (0, 0))


if __name__ == '__main__':
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(IntegracionV4)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    archivos = ('v4.py', 'operaciones_senales.py', 'circuito_senales_v.py',
                'comparador_temporal_v.py', 'latch_v.py', 'v_relacional.py',
                'propagacion_conocidos.py', 'Pruebas_V/test_v4.py')
    informe = {'tipo': 'INTEGRACION_LOCAL_H_V4', 'pruebas': result.testsRun,
               'correcto': result.wasSuccessful(), 'capturas': IntegracionV4.capturas,
               'cifrado_descifrado': 'QOTP probado por separado en resultados_q4_v4_qotp.json',
               'equivalencia_general_Q4_V4': 'NO_DEMOSTRADA',
               'sha256': {p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in archivos}}
    (ROOT/'Pruebas_V/resultados_integracion_h_v4.json').write_text(
        json.dumps(informe, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    sys.exit(0 if result.wasSuccessful() else 1)
