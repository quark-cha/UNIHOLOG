"""Referencia publicada de UNIHOLOG. Víctor Estrada Díaz; estradad.es/licencia.php."""
import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch
import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from preparar_academico import refresh_reference, generate


class ReferenciaPublicadaTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / 'zenodo').mkdir()
        (self.root / 'zenodo/zenodo_remoto.json').write_text(
            json.dumps({'record_id':24381006}), encoding='utf-8')
        self.config = {'zenodo':{'id':'23712438','concept_doi':'10.5281/zenodo.17172925'}}
        self.payload = ('INTERNAL_FILE: ES/ES_53_00_README.pdf\n'
                        'SHA256: ' + 'a'*64 + '\n').encode()
        self.url = 'https://zenodo.org/api/records/24381006/files/MANIFEST_HASHES.txt/content'
        self.record = {
            'id':24381006, 'doi':'10.5281/zenodo.24381006', 'created':'2026-11-19T22:01:54Z',
            'metadata':{'publication_date':'2026-11-19'},
            'files':[{'key':'MANIFEST_HASHES.txt',
                      'checksum':'md5:'+hashlib.md5(self.payload).hexdigest(),
                      'links':{'self':self.url}}],
        }

    def responses(self):
        record = Mock()
        record.json.return_value = self.record
        manifest = Mock(content=self.payload)
        return record, manifest

    def test_uses_published_record_and_public_manifest(self):
        with patch('requests.get', side_effect=self.responses()) as get:
            refresh_reference(self.root, self.config)
        self.assertEqual(get.call_args_list[0].args[0], 'https://zenodo.org/api/records/24381006')
        self.assertEqual(get.call_args_list[1].args[0], self.url)
        self.assertEqual(self.config['zenodo']['id'], '24381006')
        self.assertEqual(self.config['zenodo']['pdf_sha256'], {'ES_53_00_README.pdf':'a'*64})

    def test_does_not_accept_a_draft_link(self):
        self.record['files'][0]['links']['self'] = self.url.replace('/files/', '/draft/files/')
        before = copy.deepcopy(self.config)
        with patch('requests.get', side_effect=self.responses()) as get:
            with self.assertRaises(ValueError):
                refresh_reference(self.root, self.config)
        self.assertEqual(get.call_count, 1)
        self.assertEqual(self.config, before)

    def test_checksum_failure_does_not_update_reference(self):
        self.record['files'][0]['checksum'] = 'md5:'+'0'*32
        before = copy.deepcopy(self.config)
        with patch('requests.get', side_effect=self.responses()):
            with self.assertRaises(RuntimeError):
                refresh_reference(self.root, self.config)
        self.assertEqual(self.config, before)

    def test_unpublished_record_is_not_promoted(self):
        response = Mock()
        response.raise_for_status.side_effect = requests.HTTPError('404')
        before = copy.deepcopy(self.config)
        with patch('requests.get', return_value=response):
            with self.assertRaises(requests.HTTPError):
                refresh_reference(self.root, self.config)
        self.assertEqual(self.config, before)

    def test_current_reference_does_not_download_again(self):
        self.config['zenodo']['id'] = '24381006'
        with patch('requests.get', side_effect=AssertionError('Descarga repetida')):
            refresh_reference(self.root, self.config)

    def test_draft_id_is_not_promoted_to_published_reference(self):
        self.config['zenodo']['id'] = '24381006'
        (self.root/'zenodo/zenodo_state.json').write_text(
            json.dumps({'deposition_id': 99999999}), encoding='utf-8')
        with patch('requests.get', side_effect=AssertionError('No consultar borrador')):
            refresh_reference(self.root, self.config)
        self.assertEqual(self.config['zenodo']['id'], '24381006')


class CurrentAcademicPagesTests(unittest.TestCase):
    def test_current_pdf_does_not_inherit_historical_doi_or_date(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root/'pdfs').mkdir()
            source = root/'ES_0_example.md'
            source.write_text('# Ejemplo\n\nTexto actual.', encoding='utf-8')
            pdf = root/'pdfs/ES_0_example.pdf'
            pdf.write_bytes(b'current PDF fixture')
            config = {'project': 'test', 'web_base': 'https://example.test/academico/',
                      'author': {'name': 'Victor Estrada Diaz', 'orcid': 'test'},
                      'auxiliary': [], 'scholar_profile': 'https://example.test/profile',
                      'license_url': 'https://estradad.es/licencia.php',
                      'github': 'https://example.test/repository',
                      'zenodo': {'id': '123', 'doi': '10.5281/zenodo.123',
                                 'version': '123', 'publication_date': '2026-01-01',
                                 'created': '2026-01-01',
                                 'pdf_sha256': {pdf.name: 'a'*64}}}
            config_path = root/'config.json'
            config_path.write_text(json.dumps(config), encoding='utf-8')
            sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'PUBLICAR'))
            before_source = source.read_bytes()
            before_config = config_path.read_bytes()
            report = generate(root, config_path=config_path, offline=True)
            page = (root/'academico/ES_0_example.html').read_text(encoding='utf-8')
            self.assertFalse(report['sources'][0]['archived_pdf_matches'])
            self.assertTrue(report['warnings'])
            self.assertIn('referencia histórica', page)
            self.assertNotIn('DC.relation.ispartof', page)
            self.assertNotIn('citation_publication_date', page)
            self.assertIn('citation_pdf_url', page)
            self.assertEqual(source.read_bytes(), before_source)
            self.assertEqual(config_path.read_bytes(), before_config)
            self.assertEqual((root/'academico'/pdf.name).read_bytes(), pdf.read_bytes())
            config['zenodo']['pdf_sha256'][pdf.name] = hashlib.sha256(pdf.read_bytes()).hexdigest()
            config_path.write_text(json.dumps(config), encoding='utf-8')
            report = generate(root, config_path=config_path, offline=True)
            page = (root/'academico/ES_0_example.html').read_text(encoding='utf-8')
            self.assertTrue(report['sources'][0]['archived_pdf_matches'])
            self.assertIn('DC.relation.ispartof', page)
            self.assertIn('citation_publication_date', page)


if __name__ == '__main__':
    unittest.main()
