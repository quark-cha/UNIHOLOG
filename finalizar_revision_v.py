"""Validate current reports/artifacts and stage public V resources locally. HL3."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import es52_idiomas
import sincronizar_resultados_v
sys.path.insert(0, str(ROOT/'Traductores_V/Pruebas_V'))
from comparar_resultados import comprobar_codigo


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    documents = sincronizar_resultados_v.sources()
    manifest = json.loads((ROOT/'CONSISTENCIA_DOCUMENTOS_ES_52.json').read_text(encoding='utf-8'))
    if len(manifest['documentos']) != len(documents):
        raise ValueError('El manifiesto editorial no incluye todos los documentos')
    for record in manifest['documentos']:
        source = ROOT/record['fuente']
        if sha(source) != record['source_sha256']:
            raise ValueError('MD cambiado despues de generar derivados: '+record['fuente'])
        for kind, info in record['derivados'].items():
            artifact = ROOT/info['ruta']
            if sha(artifact) != info['sha256']:
                raise ValueError('Derivado cambiado: '+info['ruta'])
            for folder in (('pdfs',) if kind == 'pdf' else ('pdfs', 'htmls')):
                if sha(ROOT/folder/artifact.name) != info['sha256']:
                    raise ValueError('Copia local desincronizada: '+folder+'/'+artifact.name)
    review_path = ROOT/'Traductores_V/Pruebas_V/revision_v2_v3.json'
    review = json.loads(review_path.read_text(encoding='utf-8'))
    if not review['revision_tecnica_completada'] or review['programa_sha256'] != sha(review_path.with_name('ejecutar_revision_v.py')):
        raise ValueError('Repetir la revision tecnica con el programa actual')
    report_names = ['resultados_v1.json', 'resultados_v2.json', 'resultados_v3.json',
                    'resultados_comparador_temporal.json', 'resultados_puertas_v.json',
                    'resultados_relaciones_senales.json', 'resultados_propagacion_conocidos.json',
                    'resultados_propagacion_colapso.json', 'verificacion_v2.json', 'verificacion_v3.json',
                    'resultado_asentado_v1.json', 'puente_modular_fourier_v2.json',
                    'conexion_capturada_v2.json', 'precondicion_vf.json', 'resultados_v2_compuesta.json',
                    'comparacion_v2_compuesta.json', 'auditoria_reglas_v2_v3.json',
                    'comparacion_tareas_v.json', 'resultados_tareas_conocidas_v.json']
    folder = ROOT/'Traductores_V/Pruebas_V'
    for name in report_names:
        evidence = json.loads((folder/name).read_text(encoding='utf-8'))
        comprobar_codigo(evidence)
        for filename, expected in evidence.get('evidencias_sha256', {}).items():
            if sha(folder/filename) != expected:
                raise ValueError('La evidencia ha cambiado; repetir '+name+': '+filename)
    comparison_path = folder/'comparacion_maquinas.json'
    task_report = json.loads((folder/'resultados_tareas_conocidas_v.json').read_text(encoding='utf-8'))
    for evidence in (task_report['posprocesador_clasico'],
                     json.loads((folder/'comparacion_tareas_v.json').read_text(encoding='utf-8'))['referencia']):
        if sha(ROOT.parent/evidence['archivo']) != evidence['sha256']:
            raise ValueError('El posprocesador clasico de referencia ha cambiado')
    rules = json.loads((folder/'auditoria_reglas_v2_v3.json').read_text(encoding='utf-8'))
    if not rules['correcto'] or rules['pruebas'] != 14 or rules['fallos'] or rules['errores']:
        raise ValueError('La auditoria de reglas V2/V3 debe completarse sin fallos')
    composed_comparison = json.loads((folder/'comparacion_v2_compuesta.json').read_text(encoding='utf-8'))
    reference = composed_comparison['referencia']
    if sha(ROOT.parent/reference['archivo']) != reference['sha256']:
        raise ValueError('La referencia de la comparacion V2 compuesta ha cambiado')
    comparison = json.loads(comparison_path.read_text(encoding='utf-8'))
    if comparison['comparador_codigo_sha256'] != sha(folder/'comparar_resultados.py'):
        raise ValueError('La comparacion usa otro programa')
    for row in comparison['casos']:
        result = folder/('resultados_'+row['maquina'].lower()+'.json')
        if sha(result) != row['resultado_v_sha256']:
            raise ValueError('La comparacion no usa el ultimo resultado V')
    extra_files = {'H_CNOT_EXISTENTE': 'resultados_propagacion_colapso.json',
                   'V3_REFERENCIAS_DECLARADAS_NO_VALIDADAS': 'verificacion_v3.json'}
    for row in comparison['circuitos_adicionales']:
        if sha(folder/extra_files[row['circuito']]) != row['resultado_v_sha256']:
            raise ValueError('La comparacion adicional no usa la ultima captura')
        if row['comparacion'] == 'ERROR_HERRAMIENTA_REFERENCIA_Q':
            raise ValueError('Referencia Q fallida: '+row['circuito'])
    extensions = {'.py', '.json', '.q', '.pl', '.cpp', '.hpp', '.bat', '.ps1', '.sh', '.txt', '.html', '.pdf'}
    staged = {}
    images = es52_idiomas.stage_images(documents)
    staged.update(images)
    for source in sorted((ROOT/'Traductores_V').rglob('*')):
        if not source.is_file() or source.suffix not in extensions or any(
                part in ('__pycache__', 'bck', '.git') for part in source.parts):
            continue
        relative = source.relative_to(ROOT)
        target = ROOT/'pdfs'/relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
        if sha(source) != sha(target):
            raise ValueError('Copia de recurso fallida: '+relative.as_posix())
        staged[relative.as_posix()] = sha(source)
    unicode_translations = [es52_idiomas.validate_unicode(lang) for lang in ('EN', 'FR')]
    unicode_attachments = []
    for lang in ('ES', 'EN', 'FR'):
        text_source = ROOT/(lang+'_52_presentacion_linkedin.md')
        text_target = ROOT/'pdfs'/(lang+'_52_presentacion_linkedin.unicode.txt')
        shutil.copy2(text_source, text_target)
        if sha(text_source) != sha(text_target):
            raise ValueError('La presentacion Unicode de LinkedIn no esta sincronizada')
        staged[text_target.name] = sha(text_source)
        unicode_attachments.append({'idioma': lang, 'fuente': text_source.name,
                                    'adjunto_web': text_target.relative_to(ROOT).as_posix(),
                                    'sha256': sha(text_source)})
    source = ROOT/'documentos_proyecto_ES_52.json'
    shutil.copy2(source, ROOT/'pdfs'/source.name)
    translations = [es52_idiomas.validate(lang, src) for lang in es52_idiomas.LANGUAGES for src in es52_idiomas.SOURCES]
    report = {'tipo': 'SINCRONIZACION_LOCAL_ES_52', 'fecha_utc': datetime.now(timezone.utc).isoformat(),
              'documentos_md_html_pdf': len(documents), 'traducciones': len(translations)+2+len(unicode_translations),
              'informes_codigo_vigente': len(report_names),
              'revision_tecnica': review['revision_tecnica_completada'],
              'etapa_actual': review.get('etapa_solicitada', 'V2'),
              'pasos_no_ejecutados': review.get('pasos_no_ejecutados', []),
              'resultado_asentado_v1_sha256': sha(folder/'resultado_asentado_v1.json'),
              'puente_v2_sha256': sha(folder/'puente_modular_fourier_v2.json'),
              'precondicion_vf': {'informe': 'Traductores_V/Pruebas_V/precondicion_vf.json',
                                  'sha256': sha(folder/'precondicion_vf.json'),
                                  'estado': json.loads((folder/'precondicion_vf.json').read_text(encoding='utf-8'))['estado']},
              'V2_compuesta': {'informe': 'Traductores_V/Pruebas_V/resultados_v2_compuesta.json',
                               'sha256': sha(folder/'resultados_v2_compuesta.json'),
                               'comparacion': 'Traductores_V/Pruebas_V/comparacion_v2_compuesta.json',
                               'intentos': len(composed_comparison['casos']),
                               'capturas': sum(row['estado_V'] == 'MEDIDO' for row in composed_comparison['casos']),
                               'equivalencia_Q2_verificada': False},
              'comparacion_actual': comparison['resumen'],
              'reglas_V2_V3': rules,
              'ejecucion_tareas_conocidas': task_report['resumen'],
              'simulacion_Q_en_nuevos_ensayos': task_report['simulacion_Q_ejecutada'],
              'ensayos_adicionales': comparison['circuitos_adicionales'],
              'demuestra_sin_modificar': es52_idiomas.check_demuestra(),
              'recursos_preparados': staged,
              'imagenes_md_relativas': images,
              'presentacion_linkedin': unicode_attachments[0],
              'presentaciones_linkedin': unicode_attachments,
              'traducciones_unicode': unicode_translations,
              'sincronizacion_demostrables': json.loads((ROOT/'SINCRONIZACION_DEMOSTRABLES_ES_52.json').read_text(encoding='utf-8')),
              'archivos_control_sha256': {p.name: sha(p) for p in (Path(__file__),
                  ROOT/'sincronizar_resultados_v.py', ROOT/'publica.py', source,
                  ROOT/'CONSISTENCIA_DOCUMENTOS_ES_52.json', review_path, comparison_path)},
              'publicado': False, 'git_modificado_por_esta_revision': False,
              'pendientes': ['V2: estudiar externamente sus resultados; no se acredita equivalencia Q2 por construirla',
                             'V3: ejecucion medida y protocolo de disparo comprobado; comparacion Q externa no certifica equivalencia general'],
              'alcance': 'Consistencia local y pruebas de implementacion, no certificacion global ni publicacion.'}
    (ROOT/'SINCRONIZACION_ES_52.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print('Consistencia local:', len(documents), 'documentos,', len(staged), 'recursos,',
          len(report_names), 'informes actuales; demostrables ES_52 sincronizados; no publicado')


if __name__ == '__main__':
    main()
