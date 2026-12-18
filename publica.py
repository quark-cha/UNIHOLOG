
# RESTRICCIONES DE PUBLICACIÓN Y ACUERDOS PENDIENTES
# Autor: Víctor Estrada Díaz; https://estradad.es/licencia.php
# Añadir aquí cada colaboración pendiente, sus rutas, canales y motivo.
# Una lista vacía no concede nuevas autorizaciones ni cambia licencias ajenas.
# GitHub privado VH está permitido; PRIVADO y secretos permanecen excluidos.
ACUERDOS_PUBLICACION = {'excluir_siempre': ['PRIVADO/**',
                     'correos/**',
                     'conversaciones/**',
                     'credenciales/**',
                     'secrets/**',
                     '*linkedin.md',
                     '*linkedin.pdf'],
 'restricciones': [],
 'github_privado_permitido': None,
 'solo_generacion_local': False}

#!/usr/bin/env python3



# UNIHOLOG/publica.py



import sys



from pathlib import Path







# Añadir PUBLICAR al path



publicar_path = Path(__file__).resolve().parent.parent / "PUBLICAR"



sys.path.insert(0, str(publicar_path))







# Imports desde PackPublica



from PackPublica.env import env



from PackPublica.publicar import Publicar, Libro



from PackPublica.KDP import KDP



from PackPublica.FTPClient import FTPClient



from PackPublica.ZenodoClient import ZenodoClient



from PackPublica.ZenodoPublisher import ZenodoPublisher



from PackPublica.WebPublisher import WebPublisher

from PackPublica.logging import publication_plan, detail_print as print, document_work







# ============================================================



# CONFIGURACIÓN DEL PROYECTO



# ============================================================



TEST = 2 + 4 + 8 + 16 + 32 + 64



PAGE_SIZE = "6x9"



ARCHIVO_PRUEBA = "EN_0_Einstein-VED"







ZENODO_TITLE = "The theory that will reconcile Quantum Mechanics with Einstein's Relativity"



ZENODO_PDF_DIR = "zenodo"



ZENODO_STATE_FILE = "zenodo/zenodo_state.json"



INIT_LOCAL = False







# ============================================================



# MAIN



# ============================================================



if __name__ == "__main__":
    import runpy as _runpy_cierre, sys as _sys_cierre
    from pathlib import Path as _Path_cierre
    _raiz_cierre = _Path_cierre(__file__).resolve().parent
    _cierre_modulo = _runpy_cierre.run_path(str(_raiz_cierre / 'proyecto/cierre_publicacion.py'))
    _cierre_modulo['comprobar_inicio'](_raiz_cierre, _sys_cierre.argv[1:])
    _cierre_git = _cierre_modulo['finalizar']
    try:
        import os
        os.chdir(Path(__file__).resolve().parent)




        publication_plan("UNIHOLOG", web=bool(TEST & 64), zenodo=bool(TEST & 8))

        p = Publicar(__file__)







        # Procesar documentos (TEST & 1, 2...)



        if TEST & 1:



            print(f"TEST{TEST}: Procesando documentos...")



            md_obj = p.test(ARCHIVO_PRUEBA)



            if md_obj is None:



                print("❌ Documento de prueba no encontrado.")



                sys.exit(1)



            print(f"📄 Modo prueba: {md_obj.documento.nombre}")



            md_objects = [md_obj]







        if TEST & 2:



            print(f"TEST{TEST}: Procesando documentos...")



            print("📁 Explorando todos los documentos...")



            p.FORZADO = False



        



            md_objects = p.explorar()

            # Entrada de limpia_md_para_registro.py: conservarla, no publicarla como trabajo.

            md_objects = [item for item in md_objects

                          if item.documento.md.name.casefold() != 'original.md']



        



            print(f"🔍 Encontrados {len(md_objects)} archivos .md")







        if TEST & 1 or TEST & 2:



            print(f"TEST{TEST}: Procesando documentos...")



            errores_generacion = []

            for md_obj in md_objects:



                doc = md_obj.documento



                tipo = type(doc).__name__



                #print(f"\n📄 Procesando: {doc.nombre} ({tipo})")



                try:

                    with document_work(doc.md):

                        if isinstance(doc, Libro):

                            if not md_obj.forzado and doc.trabajo_vigente(page_size=PAGE_SIZE):

                                continue

                            # Principal cambiado o ejecución incompleta: regenerar la unidad entera.

                            md_obj.forzado = True



                        html_obj = md_obj.html()



                        if html_obj is None:



                            #print("  ✅ Ya actualizado, saltando generación de derivados.")



                            continue







                        html_obj.save()



                        print("  ✅ HTML guardado en htmls/")







                        if html_obj.contenido:



                            html_obj.pdf(page_size=PAGE_SIZE).save()



                            print("  ✅ PDF guardado en pdfs/")



                            html_obj.docx().save()



                            print("  ✅ DOCX guardado en docxs/ (y ODT generado automáticamente)")



                        else:



                            print("  ⚠️ HTML vacío, no se generan formatos derivados.")







                        if isinstance(doc, Libro):



                            print("  📚 Generando artículos individuales...")



                            doc.generar_articulos_individuales(



                                output_dir="articulos",



                                abstract_lang=None,



                                page_size=PAGE_SIZE



                            )







                except Exception as e:

                    errores_generacion.append(doc.md.name)



                    print(f"  ❌ Error en la lista de documentos: {e}")



                    import traceback



                    traceback.print_exc()



            if errores_generacion:

                raise SystemExit('Publicación detenida: falló la generación de ' +

                                 ', '.join(errores_generacion) + '. Consultar logs/publicacion.log.')

            print(f"\n✅ Procesamiento de documentos completado. Total: {len(md_objects)} archivos.")







        # KDP



        if TEST & 4:



            print(f"TEST{TEST}: Procesando documentos...")



            if KDP is not None:



                print("\n📦 Publicando en KDP...")



                KDP(r"C:\Users\vedq\Desktop\publicado\KDP\ES_KDP_EINSTEINVED-Tomo2_libro.docx")



                KDP(r"C:\Users\vedq\Desktop\publicado\KDP\ES_KDP_EINSTEINVED-Tomo1_libro.docx")



            else:



                print("⚠️ KDP no disponible.")







        # ============================================================



        # ZENODO - Publicación (Fase 1 + Fase 2)



        # ============================================================



        if TEST & 8:



            print("\n🌐 Publicando en Zenodo...")



            try:



                publisher = ZenodoPublisher()



                # La biblioteca compartida admite otros proyectos; conservar



                # expresamente la identidad de esta colección ya publicada.



                publisher.title = ZENODO_TITLE



                # Conservar todos los PDF seleccionados dentro de ZIP por idioma.

                publisher.zenodo_zip = True



                publisher.description = "Complete collection of Einstein-VED framework documents"







                # Fase 1: Generar archivos de estado (lectura, sin modificar Zenodo)



                preparacion = publisher.generate_state_files(conceptrecid=17172925, pdf_dir=ZENODO_PDF_DIR)

                if not preparacion.get("success"):

                    raise RuntimeError(preparacion.get("message", "Falló la preparación de Zenodo"))







                # Fase 2: Comparar y publicar (si hay cambios)



                result = publisher.publish_from_state(init_local=INIT_LOCAL, pdf_dir=ZENODO_PDF_DIR)







                if result["success"]:



                    print(f"✅ {result['message']}")



                    if result.get("published"):



                        print(f"   Publicado en: {result['url']}")



                    else:



                        if result.get("url"):



                            print(f"   Depósito en: {result['url']}")



                else:



                    print(f"❌ {result['message']}")







                # Listar borradores para revisión manual



                drafts = publisher.list_drafts()



                if drafts:



                    print("\n📌 Borradores no publicados encontrados (revisar y eliminar manualmente):")



                    for d in drafts:



                        print(f"   - ID: {d['id']} | Estado: {d['state']} | URL: {d['url']}")







            except Exception as e:



                print(f"❌ Error: {e}")



                import traceback



                traceback.print_exc()







        # ============================================================



        # ZENODO - Verificación



        # ============================================================



        if TEST & 16:



            print(f"TEST{TEST}: Procesando documentos...")



            print("\n🔍 Verificando estado en Zenodo...")



            try:



                publisher = ZenodoPublisher()



                publisher.title = ZENODO_TITLE



                publisher.description = "Complete collection of Einstein-VED framework documents"



                info = publisher.verify()



                if info.get("error"):



                    print(f"⚠️ {info['error']}")



                else:



                    print(f"✅ Depósito {info['deposition_id']}: {info['title']}")



                    print(f"   Estado: {info['state']}")



                    lista=info.get("files", [])



                    print(f"   Archivos:{len(lista)}")



                    for f in lista:



                        size = f.get('filesize', f.get('size', 'desconocido'))    



                        #print(f"     - {f['filename']} ({size} bytes)")



            except Exception as e:



                print(f"❌ Error al verificar: {e}")



                import traceback



                traceback.print_exc()







        # ============================================================



        # VERIFICACIÓN DE TRADUCCIONES



        # ============================================================



        if TEST & 32:



            print(f"TEST{TEST}: Procesando documentos...")



            print("\n🔍 Verificando cobertura de traducciones en PDFs...")



            print("  ⚠️ Función verificar_traducciones no implementada.")











    



        if TEST & 64:

            # Preparar fichas por trabajo, desde los originales españoles y Zenodo.

            from tools.preparar_academico import generate as preparar_fichas_academicas

            academic_report = preparar_fichas_academicas(Path(__file__).resolve().parent)





            print(f"TEST{TEST}: Procesando documentos...")







            ftp = FTPClient()







            # PDFs



            wp_pdf = WebPublisher(



                ftp,



                local_dir="./pdfs",
                extensions={'.pdf'},




                remote_dir="/estradad.es/teorias/pdf/UNIHOLOG"



            )



            wp_pdf.extensions.add('.php')  # Navegación a las fichas académicas.

            wp_pdf.exclude_patterns.extend(['original.md', 'original.pdf'])

            wp_pdf.sync()



            academic_files = set(academic_report['publish_files'])

            class AcademicWebPublisher(WebPublisher):

                def _is_excluded(self, file):

                    return file.name not in academic_files or super()._is_excluded(file)



            wp_academico = AcademicWebPublisher(

                ftp,

                local_dir='./academico',

                remote_dir='/estradad.es/teorias/pdf/UNIHOLOG/academico',

                extensions={'.html', '.pdf', '.md', '.png', '.jpg', '.jpeg', '.svg', '.webp', '.gif', '.bmp'},

            )

            wp_academico.sync()









            # MDs



            wp_md = WebPublisher(



                ftp,



                local_dir="./",
                extensions={'.md'},




                remote_dir="/estradad.es/teorias/pdf/UNIHOLOG/md"



            )



            wp_md.exclude_patterns.extend(['original.md', 'original.pdf'])

            wp_md.sync()

            # Última etapa optativa: preparar la incorporación a Google Académico.
            from PackPublica.ScholarPublisher import prepare as preparar_google_academico
            preparar_google_academico(Path(__file__).resolve().parent, web_verified=True)



        



        



        print("\n✅ Proceso completado.")
    except SystemExit as _salida_publicacion:
        if _salida_publicacion.code in (None, 0):
            _cierre_git(_raiz_cierre, _sys_cierre.argv[1:])
        raise
    else:
        _cierre_git(_raiz_cierre, _sys_cierre.argv[1:])



