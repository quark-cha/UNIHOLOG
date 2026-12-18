"""Catálogo de series: Víctor Estrada Díaz; https://estradad.es/licencia.php."""
import json
from html import unescape
from urllib.parse import parse_qs, urlsplit
import re
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CatalogSubdocumentsTests(unittest.TestCase):
    def setUp(self):
        self.php = shutil.which('php') or r'C:/xampp/php/php.exe'
        if not Path(self.php).is_file():
            self.skipTest('PHP unavailable')
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)
        shutil.copy2(ROOT/'web-base/index.php', self.folder/'index.php')
        shutil.copy2(ROOT/'web-base/documentos_principales.csv', self.folder/'documentos_principales.csv')
        shutil.copy2(ROOT/'catalogo.cat', self.folder/'catalogo.cat')
        self.sources = sorted(ROOT.glob('ES_53*.md'))
        self.assertEqual(len(self.sources), 10)
        for source in self.sources:
            (self.folder/source.with_suffix('.pdf').name).write_bytes(b'PDF fixture')
        for lang in ('ES', 'EN', 'FR'):
            for suffix in ('Maquina_V_UNIHOLOG', 'Relaciones_medida_y_Bell'):
                (self.folder/f'{lang}_52_{suffix}.pdf').write_bytes(b'PDF fixture')
        (self.folder/'ES_54_Ansible.pdf').write_bytes(b'PDF fixture')
        en = self.sources[1].with_suffix('.pdf').name.replace('ES_', 'EN_', 1)
        (self.folder/en).write_bytes(b'PDF fixture')

    def run_php(self, expression, language="es", others=False):
        code = '$_SERVER["SCRIPT_NAME"]="/teorias/pdf/UNIHOLOG/index.php"; $_GET["otros"]=' + json.dumps('1' if others else '0') + '; $_GET["idioma"]=' + json.dumps(language) + '; ob_start(); require $argv[1]; $html=ob_get_clean(); ' + expression
        result = subprocess.run([self.php, '-r', code, str(self.folder/'index.php')],
                                capture_output=True, encoding='utf-8', timeout=20)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, '')
        return result.stdout

    def test_every_subdocument_has_its_own_card_and_pdf(self):
        data = json.loads(self.run_php('echo json_encode(["docs"=>$docs,"html"=>$html]);'))
        docs = data['docs']
        for source in self.sources:
            number = source.name.split('_')[2]
            key = '53_'+number
            with self.subTest(key=key):
                self.assertEqual(docs[key]['files']['es']['pdf'], source.with_suffix('.pdf').name)
                self.assertIn('href="'+source.with_suffix('.pdf').name+'"', data['html'])
        self.assertEqual(sum(k.startswith('53_') for k in docs), 10)
        self.assertIn('en', docs['53_01']['files'])
        self.assertNotIn('53', docs)

    def test_series_order_and_existing_main_document_are_preserved(self):
        data = json.loads(self.run_php('echo json_encode(["keys"=>array_keys($docs),"main"=>$docs[52]["files"]]);'))
        self.assertEqual([str(k) for k in data['keys']],
                         ['52']+['53_'+str(i).zfill(2) for i in range(10)]+['54'])
        for language in ('es','en','fr'):
            self.assertEqual(data['main'][language]['pdf'], language.upper()+'_52_Maquina_V_UNIHOLOG.pdf')

    def test_one_series_card_lists_all_ten_documents(self):
        data = json.loads(self.run_php('echo json_encode(["cards"=>$catalog_cards,"html"=>$html]);'))
        self.assertEqual(len(data['cards']), 3)
        group = data['cards']['53']
        self.assertEqual(group['main']['id'], '53_00')
        self.assertEqual([d['id'] for d in group['children']], ['53_'+str(i).zfill(2) for i in range(10)])
        self.assertEqual(data['html'].count('<article class="card">'), 3)
        self.assertEqual(data['html'].count('<details class="series-documents">'), 2)
        self.assertIn('Ver documentos (10)', data['html'])
        self.assertIn('53 - Conversión energética de la materia y propulsión por apertura resonante del confinamiento', data['html'])
        self.assertNotIn('53 - Serie de documentos', data['html'])

    def test_dropdown_uses_language_fallback_for_each_document(self):
        html = self.run_php('echo $html;', language='fr')
        en = self.sources[1].with_suffix('.pdf').name.replace('ES_', 'EN_', 1)
        self.assertIn('href="'+en+'"', html)
        self.assertIn('href="'+self.sources[0].with_suffix('.pdf').name+'"', html)
        self.assertIn('Voir les documents (10)', html)

    def test_first_available_document_opens_if_readme_is_missing(self):
        (self.folder/self.sources[0].with_suffix('.pdf').name).unlink()
        data = json.loads(self.run_php('echo json_encode(["cards"=>$catalog_cards,"html"=>$html]);'))
        self.assertEqual(data['cards']['53']['main']['id'], '53_01')
        self.assertEqual(len(data['cards']['53']['children']), 9)
        self.assertIn('Ver documentos (9)', data['html'])

    def test_riemann_card_opens_authors_final_revision(self):
        for name in ('ES_46_RV6.pdf', 'ES_46_HR_revision_2.pdf', 'ES_46_Revision4_completa_y_rigurosa.pdf'):
            (self.folder/name).write_bytes(b'PDF fixture')
        data = json.loads(self.run_php('echo json_encode(["docs"=>$docs,"html"=>$html]);'))
        self.assertEqual(data['docs']['46']['files']['es']['pdf'], 'ES_46_RV6.pdf')
        self.assertIn('href="ES_46_RV6.pdf"', data['html'])
        self.assertIn('Demostración de la Hipótesis de Riemann — versión final del autor, revisión 6', data['html'])

    def test_shared_number_keeps_every_article_with_main_first(self):
        names = ('ES_46_RV6.pdf', 'ES_46_HR_revision_2.pdf', 'ES_46_Revision4_completa_y_rigurosa.pdf')
        for name in names:
            (self.folder/name).write_bytes(b'PDF fixture')
        data = json.loads(self.run_php('echo json_encode(["cards"=>$catalog_cards,"html"=>$html]);'))
        card = data['cards']['46']
        self.assertEqual(card['main']['files']['es']['pdf'], 'ES_46_RV6.pdf')
        self.assertEqual(card['children'][0]['files']['es']['pdf'], 'ES_46_RV6.pdf')
        self.assertEqual({d['files']['es']['pdf'] for d in card['children']}, set(names))
        for name in names:
            self.assertIn('href="'+name+'"', data['html'])
        self.assertIn('Hr Revision 2', data['html'])
        self.assertIn('Revision4 Completa Y Rigurosa', data['html'])

    def test_repeated_subdocument_number_does_not_hide_either_article(self):
        extra = 'ES_53_01_Anexo.pdf'
        (self.folder/extra).write_bytes(b'PDF fixture')
        data = json.loads(self.run_php('echo json_encode(["cards"=>$catalog_cards,"html"=>$html]);'))
        self.assertEqual(len(data['cards']['53']['children']), 11)
        self.assertIn('href="'+extra+'"', data['html'])
        self.assertIn('href="'+self.sources[1].with_suffix('.pdf').name+'"', data['html'])

    def test_same_number_translations_stay_with_the_correct_article(self):
        data = json.loads(self.run_php('echo json_encode($catalog_cards[52]["children"]);'))
        self.assertEqual(len(data), 2)
        for doc in data:
            slug = doc['slug']
            self.assertEqual(set(doc['files']), {'es','en','fr'})
            for lang in ('es','en','fr'):
                self.assertEqual(doc['files'][lang]['pdf'], lang.upper()+'_52_'+slug+'.pdf')

    def test_web_list_reads_proof_title_and_shared_project_from_markdown(self):
        md_dir = self.folder/'md'
        md_dir.mkdir()
        languages = ('ES','EN','FR','IT','PT','DE','AR','JP','RU','CH')
        for lang in languages:
            name = lang+'_46_RV6'
            (self.folder/(name+'.pdf')).write_bytes(b'PDF fixture')
            shutil.copy2(ROOT/(name+'.md'), md_dir/(name+'.md'))
        (self.folder/'ES_46_fundamentos_y_precondiciones.pdf').write_bytes(b'old PDF fixture')
        # A stale catalogue label must not conceal the current manuscript title.
        catalog = self.folder/'catalogo.cat'
        text = catalog.read_text(encoding='utf-8')
        lines = text.splitlines()
        lines = ['46;'+';'.join(['Fundamentos y precondiciones']*10) if line.startswith('46;') else line for line in lines]
        catalog.write_text('\n'.join(lines)+'\n', encoding='utf-8')
        for lang in languages:
            with self.subTest(language=lang):
                html = self.run_php('echo $html;', language=lang.lower())
                source = (ROOT/(lang+'_46_RV6.md')).read_text(encoding='utf-8')
                title = re.sub(r'^# '+lang+r'_46_00:\s*', '', source.splitlines()[0])
                self.assertIn('<h2>46 - '+title+'</h2>', html)
                self.assertIn('class="verification-project"', html)
                self.assertIn('href="https://estradad.es/teorias/pdf/DEMUESTRA/proyectos/ES_46_RV6/"', html)
                self.assertNotIn('/proyectos/'+lang+'_46_RV6/', html) if lang!='ES' else None
                self.assertIn('href="ES_46_fundamentos_y_precondiciones.pdf"', html)
                self.assertIn('href="'+lang+'_46_RV6.pdf"', html)

    def test_speaker_opens_work_viewer_and_pdf_links_stay_direct(self):
        md_dir = self.folder/'md'
        md_dir.mkdir()
        for source in self.sources[:2]:
            (md_dir/source.name).write_text('# '+source.stem, encoding='utf-8')
        html = self.run_php('echo $html;')
        links = re.findall(r'<a class="reader-button" href="([^"]+)"', html)
        self.assertEqual(len(links), 3)  # Main, its list entry, and the second document.
        paths = set()
        for href in links:
            url = urlsplit(unescape(href))
            self.assertEqual(url.path, '/ver_trabajo.php')
            query = parse_qs(url.query)
            paths.add(query['trabajo'][0])
            self.assertEqual(query['idioma'], ['es'])
        self.assertEqual(paths, {'/teorias/pdf/UNIHOLOG/'+p.with_suffix('.pdf').name for p in self.sources[:2]})
        self.assertIn('title="Ver PDF con audiolectura"', html)
        for source in self.sources:
            self.assertIn('href="'+source.with_suffix('.pdf').name+'"', html)

    def test_work_viewer_url_preserves_accents_spaces_and_language(self):
        data = json.loads(self.run_php('echo json_encode([reader_url_for_pdf("ES_46_área y fase.pdf"),open_url_for_pdf($dir,"ES_46_área y fase.pdf")]);', language='fr'))
        url = urlsplit(data[0])
        self.assertEqual(url.path, '/ver_trabajo.php')
        self.assertEqual(parse_qs(url.query), {'trabajo':['/teorias/pdf/UNIHOLOG/ES_46_área y fase.pdf'],'idioma':['fr']})
        self.assertEqual(data[1], 'ES_46_%C3%A1rea%20y%20fase.pdf')

    def test_other_pdf_speaker_uses_the_same_viewer(self):
        md_dir = self.folder/'md'
        md_dir.mkdir()
        (self.folder/'Anexo.pdf').write_bytes(b'PDF fixture')
        (md_dir/'Anexo.md').write_text('# Anexo', encoding='utf-8')
        html = self.run_php('echo $html;', others=True)
        self.assertIn('href="Anexo.pdf"', html)
        links = re.findall(r'<a class="reader-button" href="([^"]+)"', html)
        self.assertEqual(len(links), 1)
        self.assertEqual(parse_qs(urlsplit(unescape(links[0])).query)['trabajo'], ['/teorias/pdf/UNIHOLOG/Anexo.pdf'])

    def test_group_keeps_markdown_title_when_catalog_metadata_is_missing(self):
        (self.folder/'catalogo.cat').unlink()
        md_dir=self.folder/'md'
        md_dir.mkdir()
        source=self.sources[0]
        shutil.copy2(source,md_dir/source.name)
        html=self.run_php('echo $html;')
        self.assertIn('<h2>53 - Conversión energética de la materia y propulsión por apertura resonante del confinamiento</h2>',html)
        self.assertNotIn('<h2>53 - Serie de documentos</h2>',html)

    def test_markdown_00_selects_main_without_selection_csv(self):
        (self.folder/'documentos_principales.csv').unlink()
        md_dir=self.folder/'md'
        md_dir.mkdir()
        shutil.copy2(ROOT/'ES_52_Maquina_V_UNIHOLOG.md',md_dir/'ES_52_Maquina_V_UNIHOLOG.md')
        (self.folder/'ES_52_presentacion_linkedin.pdf').write_bytes(b'PDF fixture')
        (md_dir/'ES_52_presentacion_linkedin.md').write_text('# -ES_52: Presentación de las máquinas V para LinkedIn\n',encoding='utf-8')
        data=json.loads(self.run_php('echo json_encode(["cards"=>$catalog_cards,"html"=>$html]);'))
        card=data['cards']['52']
        self.assertEqual(card['main']['files']['es']['pdf'],'ES_52_Maquina_V_UNIHOLOG.pdf')
        self.assertEqual(card['children'][0]['entry_id'],'52_00')
        self.assertIn('52 - Máquina V — Podemos construir máquinas cuánticas con electrónica convencional',data['html'])
        self.assertIn('Presentación de las máquinas V para LinkedIn',data['html'])
        self.assertIn('Complementos',data['html'])

    def test_subgroups_use_header_numbers_and_keep_every_companion(self):
        md_dir=self.folder/'md'
        md_dir.mkdir()
        (self.folder/'documentos_principales.csv').unlink()
        fixtures={
            'ES_52_presentacion_linkedin':'# -ES_52: Presentación de las máquinas V para LinkedIn',
            'ES_52_Modelo':'# ES_52_00: Máquina V: documento principal',
            'ES_52_Diseno':'# ES_52_02: Diseño de circuitos',
            'ES_52_Diseno_ejemplos':'# ES_52_02: Ejemplos de circuitos',
            'ES_52_Fundamentos':'# ES_52_01: Fundamentos de la máquina V'}
        for name,header in fixtures.items():
            (self.folder/(name+'.pdf')).write_bytes(b'PDF fixture')
            (md_dir/(name+'.md')).write_text(header+'\n',encoding='utf-8')
        data=json.loads(self.run_php('echo json_encode(["cards"=>$catalog_cards,"html"=>$html]);'))
        card=data['cards']['52']
        self.assertEqual(card['main']['files']['es']['pdf'],'ES_52_Modelo.pdf')
        numbered=[d['entry_id'] for d in card['children'] if d['subarticle'] is not None]
        self.assertEqual(numbered,['52_00','52_01','52_02','52_02'])
        self.assertEqual([section['type'] for section in card['sections']],['document','document','subgroup','complements'])
        for name in fixtures:self.assertIn('href="'+name+'.pdf"',data['html'])

    def test_auxiliary_without_identifying_header_stays_in_filename_group(self):
        md_dir = self.folder/'md'
        md_dir.mkdir()
        names = ('ES_52_Auxiliar_sin_cabecera', 'ES_52_03_Anexo_sin_cabecera')
        for name in names:
            (self.folder/(name+'.pdf')).write_bytes(b'PDF fixture')
            (md_dir/(name+'.md')).write_text('Texto auxiliar sin cabecera identificadora.\n', encoding='utf-8')
        data = json.loads(self.run_php('echo json_encode(["cards"=>$catalog_cards,"html"=>$html]);'))
        children = {d['files']['es']['pdf']:d for d in data['cards']['52']['children'] if 'es' in d['files']}
        self.assertIsNone(children[names[0]+'.pdf']['subarticle'])
        self.assertEqual(children[names[1]+'.pdf']['subarticle'], '03')
        for name in names:
            self.assertIn('href="'+name+'.pdf"', data['html'])

    def test_compound_id_parsing_and_titles(self):
        data = json.loads(self.run_php('echo json_encode([parse_project_file("ES_53_01_Fundamentos.pdf"), parse_project_file("53_02_Rho.pdf"), clean_title_from_filename("ES_53_01_Fundamentos.pdf")]);'))
        self.assertEqual(data[0]['id'], '53_01')
        self.assertEqual(data[0]['slug'], 'Fundamentos')
        self.assertEqual(data[1]['id'], '53_02')
        self.assertEqual(data[2], 'Fundamentos')


if __name__ == '__main__':
    unittest.main()
