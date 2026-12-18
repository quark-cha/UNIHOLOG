"""Prueba integral del canal y reglas de phishing. Victor Estrada Diaz, HL3.
https://estradad.es/licencia.php. Solo mensajes ficticios y TCP local.
"""
from datetime import datetime, timezone
import json
from pathlib import Path
import queue
import sys
import time

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from canal_v4_interactivo import CanalLocal
from filtro_phishing_v4 import analizar
from test_phishing_v4 import CASOS


def esperar(canal, tipos, timeout=15):
    recibidos = []
    pendientes = list(tipos)
    fin = time.monotonic() + timeout
    while pendientes:
        restante = fin - time.monotonic()
        if restante <= 0:
            raise AssertionError(('Faltan eventos', pendientes, recibidos))
        evento = canal.eventos.get(timeout=restante)
        recibidos.append(evento)
        if evento['tipo'] not in pendientes:
            raise AssertionError(('Evento inesperado', evento))
        pendientes.remove(evento['tipo'])
    return recibidos


def ejecutar():
    canal = CanalLocal()
    reporte = {'autor': 'Victor Estrada Diaz',
               'licencia': 'https://estradad.es/licencia.php',
               'procesos_extremos': canal.pids,
               'transporte': 'TCP 127.0.0.1', 'casos': []}
    try:
        for i, (nombre, texto, esperados) in enumerate(CASOS):
            origen = i % 2
            canal.mandar(origen, texto)
            eventos = esperar(canal, ['recibido', 'enviado'])
            entrega = next(e for e in eventos if e['tipo'] == 'recibido')
            assert entrega['extremo'] == ('B' if origen == 0 else 'A')
            assert entrega['autenticado'] and entrega['texto'] == texto
            codigos = {a['codigo'] for a in entrega['analisis']['avisos']}
            assert esperados <= codigos
            assert entrega['analisis']['estado'] == ('REVISAR' if esperados else 'SIN_INDICIOS')
            reporte['casos'].append({'caso': nombre, 'clave_verificada': True,
                                      'resultado': entrega['analisis']['estado'],
                                      'avisos': sorted(codigos)})
        for tipo in ('suplantar', 'alterar'):
            for origen in (0, 1):
                canal.mandar(origen, 'Mensaje falso de prueba', tipo)
                esperar(canal, ['rechazado', 'error_envio'])
        # Carga de la implementacion interactiva, con trafico en ambos sentidos.
        t = time.perf_counter()
        for i in range(100):
            canal.mandar(i % 2, f'Mensaje sintetico bidireccional numero {i}')
        eventos = esperar(canal, ['recibido'] * 100 + ['enviado'] * 100, timeout=60)
        textos = [e['texto'] for e in eventos if e['tipo'] == 'recibido']
        assert len(set(textos)) == 100
        reporte.update(estado='PRUEBAS_SUPERADAS',
                       fecha_local=datetime.now().astimezone().isoformat(),
                       casos_phishing=len(CASOS),
                       mensajes_autenticados_con_aviso=sum(bool(c) for _, _, c in CASOS),
                       ataques_de_transporte_rechazados=4,
                       mensajes_estres_bidireccional=100,
                       segundos_estres=round(time.perf_counter() - t, 3),
                       limitaciones=['Deteccion heuristica externa a V4, no clasificador universal',
                                     'Puede producir falsos positivos y omitir enganos',
                                     'Autenticacion por posesion de clave, no identidad personal',
                                     'Claves y estado efimeros; laboratorio local'])
        return reporte
    finally:
        canal.cerrar()


if __name__ == '__main__':
    informe = ejecutar()
    destino = Path(__file__).with_name('resultado_canal_interactivo.json')
    destino.write_text(json.dumps(informe, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in informe.items() if k != 'casos'}, ensure_ascii=True, indent=2))
