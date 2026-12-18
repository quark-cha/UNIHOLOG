"""Banco externo Qiskit/V4; Q no participa en la ejecucion V. Codigo HL3."""

from pathlib import Path
import hashlib
import itertools
import json
import math
import statistics
import sys
import time

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from circuito_senales_v import ConexionSenalesPendiente
from qotp_v4 import circuito_qotp
from v4 import V4, invertir_circuito

TOL = 1e-12


class ReferenciaEnsayo:
    def __init__(self, valor):
        self.r = valor
        self.llamadas = []

    def valor(self, t0):
        self.llamadas.append(t0)
        return self.r


def ejecutar_v(inicial, operaciones, r=.375):
    refs = {i: ReferenciaEnsayo(r) for i in range(len(inicial))}
    reloj = []
    maquina = V4(len(inicial), operaciones, inicial=inicial,
                 referencias=refs, reloj=lambda: reloj.append(1) or 1.0)
    maquina.execute()
    assert reloj == [] and all(not ref.llamadas for ref in refs.values())
    try:
        maquina.read()
    except RuntimeError:
        pass
    else:
        raise AssertionError('Lectura anticipada')
    bits = maquina.capture_t0()
    assert maquina.capture_t0() == bits and reloj == [1]
    assert all(ref.llamadas == [1.0] for ref in refs.values())
    audit = maquina.auditoria_realizacion()['circuito']
    assert not audit['tabla_amplitudes_conjuntas']
    assert audit['lecturas_adicionales_en_propagacion'] == 0
    return bits, audit


def complejo(pair):
    return complex(*pair)


def main():
    estados = [('0', 0, ()), ('1', 1, ()),
               ('+', 0, (('h', 0),)), ('-', 1, (('h', 0),)),
               ('+i', 0, (('h', 0), ('fase', 0, math.pi/2))),
               ('-i', 0, (('h', 0), ('fase', 0, -math.pi/2)))]
    for i in range(9):
        for j in range(7):
            estados.append((f'rx{i}_rz{j}', 0,
                            (('rx', 0, math.pi*i/8), ('rz', 0, math.pi*j/3))))
    bases = {'Z': (('rx', 0, 0.),), 'X': (('h', 0),),
             'Y': (('rx', 0, math.pi/2),)}
    referencias = (0., .125, .375, .5, .625, .875)
    claves = list(itertools.product((0, 1), repeat=2))
    resultados_v = []
    recuperacion = []
    # Primero todas las ejecuciones V. Ninguna recibe respuestas Q.
    for nombre, inicial, preparacion in estados:
        for clave in claves:
            cifrado = circuito_qotp((clave,))
            descifrado = circuito_qotp((clave,), descifrar=True)
            for modo in ('cifrado', 'recuperacion'):
                cuerpo = cifrado + (descifrado if modo == 'recuperacion' else ())
                for base, analisis in bases.items():
                    ops = preparacion + cuerpo + analisis
                    for r in referencias:
                        bits, audit = ejecutar_v((inicial,), ops, r)
                        resultados_v.append({'estado': nombre, 'inicial': inicial,
                            'preparacion': preparacion, 'clave': clave, 'modo': modo,
                            'base': base, 'analisis': analisis, 'r': r, 'bit_v': bits[0],
                            'senal': audit['senales_capturadas'][0]})
            # Recuperacion operacional: descifrar y deshacer preparacion.
            ops = preparacion + cifrado + descifrado + invertir_circuito(1, preparacion) + (('rx', 0, 0.),)
            for r in referencias:
                bits, audit = ejecutar_v((inicial,), ops, r)
                recuperacion.append({'estado': nombre, 'clave': clave, 'r': r,
                    'esperado': inicial, 'bit_v': bits[0],
                    'w': audit['senales_capturadas'][0]['w']})

    # Referencia Q independiente, calculada despues de las ejecuciones V.
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import Statevector
    import qiskit

    def aplicar(circuito, ops):
        for nombre, puerto, *args in ops:
            if nombre == 'h': circuito.h(puerto)
            elif nombre == 'not': circuito.x(puerto)
            elif nombre == 'fase': circuito.p(args[0], puerto)
            elif nombre == 'rx': circuito.rx(args[0], puerto)
            elif nombre == 'rz': circuito.rz(args[0], puerto)
            else: raise AssertionError(nombre)

    cache = {}
    error_estado = error_lectura = error_norma = 0.
    fallos = []; fronteras = []; comparaciones_fuera_frontera = 0
    for row in resultados_v:
        key = (row['estado'], row['clave'], row['modo'], row['base'])
        if key not in cache:
            q = QuantumCircuit(1)
            if row['inicial']: q.x(0)
            aplicar(q, row['preparacion'])
            a, b = row['clave']
            # Q usa X/Z nativas; no se reutiliza el compilador de V.
            if a: q.x(0)
            if b: q.z(0)
            if row['modo'] == 'recuperacion':
                if b: q.z(0)
                if a: q.x(0)
            aplicar(q, row['analisis'])
            cache[key] = tuple(complex(v) for v in Statevector.from_instruction(q).data)
        expected = cache[key]
        sig = row['senal']; actual = (complejo(sig['s0']), complejo(sig['s1']))
        err = max(abs(a-b) for a,b in zip(actual, expected))
        norm = sum(abs(a)**2 for a in actual)
        wq = abs(expected[0])**2 / sum(abs(a)**2 for a in expected)
        error_estado = max(error_estado, err)
        error_lectura = max(error_lectura, abs(sig['w']-wq))
        error_norma = max(error_norma, abs(norm-1))
        row.update(error_estado=err, w_q=wq)
        assert err < TOL and abs(sig['w']-wq) < TOL
        bit_q_umbral = 0 if row['r'] < wq else 1
        if abs(row['r']-wq) <= TOL:
            fronteras.append({'estado':row['estado'], 'clave':row['clave'],
                'modo':row['modo'], 'base':row['base'], 'r':row['r'],
                'w_v':sig['w'], 'w_q':wq, 'lecturas_distintas':row['bit_v']!=bit_q_umbral})
        else:
            comparaciones_fuera_frontera += 1
            if row['bit_v'] != bit_q_umbral:
                fallos.append(row)
    assert not fallos
    errores_recuperacion = [row for row in recuperacion if row['esperado'] != row['bit_v']]

    # Registro producto de varias unidades: referencia Q conjunta externa.
    producto=[]
    for n in (2, 4, 8):
        clave=tuple(claves[i%4] for i in range(n))
        prep=tuple(op for i in range(n) for op in (('h',i),('fase',i,.31*(i+1))))
        enc=circuito_qotp(clave); dec=circuito_qotp(clave,descifrar=True)
        analisis=tuple(('h',i) for i in range(n))
        bits,audit=ejecutar_v((0,)*n,prep+enc+dec+analisis)
        q=QuantumCircuit(n); aplicar(q,prep)
        for i,(a,b) in enumerate(clave):
            if a:q.x(i)
            if b:q.z(i)
        for i,(a,b) in enumerate(clave):
            if b:q.z(i)
            if a:q.x(i)
        aplicar(q,analisis)
        sv=Statevector.from_instruction(q)
        errores=[]
        for i,sig in enumerate(audit['senales_capturadas']):
            wq=float(sv.probabilities([i])[0])
            errores.append(abs(wq-sig['w']))
        assert max(errores)<TOL
        producto.append({'unidades':n,'error_max_pesos':max(errores),'bits_v':bits})

    # Bell seguido de operaciones y analisis: ejercita el limite real.
    acoplado = V4(2, (('h',0),('cnot',0,1)) + circuito_qotp(((1,1),(0,1)))
                  + circuito_qotp(((1,1),(0,1)),descifrar=True) + (('h',0),), inicial=(0,0))
    try:
        acoplado.execute()
    except ConexionSenalesPendiente as error:
        bell={'estado':'NO_IMPLEMENTADO','diagnostico':str(error)}
    else:
        bell={'estado':'PREPARADO_NO_COMPARADO'}
    q_bell = QuantumCircuit(2)
    q_bell.h(0); q_bell.cx(0, 1)
    for i, (a, b) in enumerate(((1, 1), (0, 1))):
        if a: q_bell.x(i)
        if b: q_bell.z(i)
    for i, (a, b) in enumerate(((1, 1), (0, 1))):
        if b: q_bell.z(i)
        if a: q_bell.x(i)
    q_bell.h(0)
    bell['referencia_q_ejecutada'] = True
    bell['pesos_q_00_01_10_11'] = [float(p) for p in Statevector.from_instruction(q_bell).probabilities()]

    # Coste de circuito y tiempo local: no se compara con hardware cuantico.
    escalado=[]
    for n in (1, 16, 64, 256, 1024):
        clave=((1,1),)*n
        enc=circuito_qotp(clave); dec=circuito_qotp(clave,descifrar=True)
        ops=enc+dec+tuple(('rx',i,0.) for i in range(n))
        tiempos=[]
        for _ in range(3):
            start=time.perf_counter()
            bits,audit=ejecutar_v((0,)*n,ops)
            tiempos.append(time.perf_counter()-start)
            assert bits==(0,)*n
        escalado.append({'unidades':n,'puertas_qotp_cifrado':len(enc),
            'puertas_qotp_descifrado':len(dec),'operaciones_con_analisis':len(ops),
            'pares_senales':len(audit['senales_capturadas']),
            'mediana_segundos_v':statistics.median(tiempos)})

    paths=[ROOT/'v4.py',ROOT/'qotp_v4.py',ROOT/'operaciones_senales.py',
           ROOT/'circuito_senales_v.py',Path(__file__)]
    report={'fecha':'2026-10-23','qiskit':qiskit.__version__, 'estados_una_unidad':len(estados),
        'claves_por_unidad':len(claves),'comparaciones_una_unidad':len(resultados_v),
        'error_max_componentes':error_estado,'error_max_pesos_lectura':error_lectura,
        'error_max_norma':error_norma,'comparaciones_umbral_fuera_frontera':comparaciones_fuera_frontera,
        'fallos_fuera_frontera':len(fallos),'casos_en_frontera_numerica':len(fronteras),
        'discrepancias_en_frontera':sum(row['lecturas_distintas'] for row in fronteras),
        'recuperaciones':len(recuperacion),'errores_recuperacion':errores_recuperacion,
        'registros_producto':producto,'entrada_bell':bell,'escalado':escalado,
        'fiabilidad_fisica':'NO_MEDIDA; referencia Q ideal calculada con software',
        'lectura_q':'Se comparan pesos ideales; no se equipara un disparo determinista con una muestra Q',
        'sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
        'detalle_fronteras':fronteras}
    output=ROOT/'Pruebas_V/resultados_q4_v4_qotp.json'
    output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k not in ('detalle_fronteras','sha256')},ensure_ascii=False,indent=2))

if __name__=='__main__':main()
