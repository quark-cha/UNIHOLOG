"""Pruebas de empaquetado y fases Zenodo sin conexiones externas."""
import ast
from contextlib import redirect_stdout
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch
import zipfile

HERE = Path(__file__).resolve().parent
ROOT = Path(r'C:\Users\vedq\Desktop\desarrollo\SRC-VED')
STAGED = (HERE / 'ZenodoPublisher.py').exists()
sys.path.insert(0, str(ROOT / 'PUBLICAR'))
path = HERE / 'ZenodoPublisher.py' if STAGED else ROOT / 'PUBLICAR/PackPublica/ZenodoPublisher.py'
with patch('requests.get', return_value=Mock(status_code=200, text='Test license')):
    spec = importlib.util.spec_from_file_location('PackPublica.zenodo_zip_tested', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

class ZipTests(unittest.TestCase):
    def setUp(self):
        self.block = patch('requests.sessions.Session.request', side_effect=AssertionError('Red prohibida'))
        self.block.start()
        self.addCleanup(self.block.stop)
        self.env = patch.dict(os.environ, {'PUBLICAR_PROJECT_NAME': 'UNIHOLOG', 'ZENODO_LANGS': 'ES,EN'})
        self.env.start()
        self.addCleanup(self.env.stop)
        self.publisher = module.ZenodoPublisher(token='unused-test-token')
        self.publisher.zenodo_zip = True

    def test_project_enables_zip_and_stops_after_preparation_failure(self):
        source = HERE / 'uni_publica.py' if STAGED else ROOT / 'UNIHOLOG/publica.py'
        tree = ast.parse(source.read_text(encoding='utf-8-sig'))
        main = next(n for n in tree.body if isinstance(n, ast.If) and isinstance(n.test, ast.Compare))
        publication = next(n for n in main.body if isinstance(n, ast.If) and ast.unparse(n.test) == 'TEST & 8')
        body = next(n for n in publication.body if isinstance(n, ast.Try)).body
        stop = next(i for i,n in enumerate(body) if isinstance(n, ast.If) and 'preparacion.get' in ast.unparse(n.test))
        fake = Mock()
        fake.generate_state_files.return_value = {'success': False, 'message': 'fallo local'}
        namespace = dict(ZenodoPublisher=Mock(return_value=fake), ZENODO_TITLE='test', ZENODO_PDF_DIR='zenodo')
        with self.assertRaisesRegex(RuntimeError, 'fallo local'):
            exec(compile(ast.Module(body=body[:stop+1], type_ignores=[]), '<test>', 'exec'), namespace)
        self.assertTrue(fake.zenodo_zip)
        fake.publish_from_state.assert_not_called()

    def test_122_pdf_fit_without_omissions_and_repeat_is_identical(self):
        with tempfile.TemporaryDirectory(dir=HERE) as directory:
            root = Path(directory)
            source = root / 'pdfs'
            source.mkdir()
            target = root / 'zenodo'
            expected = {}
            for language in ('ES', 'EN'):
                for number in range(61):
                    name = f'{language}_{number}_example.pdf'
                    data = f'%PDF fixture {language} {number}'.encode()
                    (source / name).write_bytes(data)
                    (root / name.replace('.pdf', '.md')).write_text('# Test', encoding='utf-8')
                    expected[name] = data
            self.publisher.prepare_local_publication_set(source, target)
            files = self.publisher.compute_local_hashes(target)
            self.assertEqual(set(files), {'UNIHOLOG_ES.zip', 'UNIHOLOG_EN.zip', 'MANIFEST_HASHES.txt'})
            members = {}
            for language in ('ES', 'EN'):
                with zipfile.ZipFile(target / f'UNIHOLOG_{language}.zip') as archive:
                    self.assertIsNone(archive.testzip())
                    for name in archive.namelist():
                        if name.endswith('.pdf'):
                            members[Path(name).name] = archive.read(name)
            self.assertEqual(members, expected)
            before = {p.name: (p.read_bytes(), p.stat().st_mtime_ns) for p in target.glob('*.zip')}
            self.publisher.prepare_local_publication_set(source, target)
            self.assertEqual(before, {p.name: (p.read_bytes(), p.stat().st_mtime_ns) for p in target.glob('*.zip')})

    def test_successful_preparation_is_not_reported_as_publication(self):
        with tempfile.TemporaryDirectory(dir=HERE) as directory:
            target = Path(directory)
            self.publisher.prepare_local_publication_set = Mock(return_value=[])
            self.publisher.compute_local_hashes = Mock(return_value={'UNIHOLOG_ES.zip': 'hash'})
            self.publisher.fetch_remote_state = Mock(return_value={'conceptrecid': 10, 'record_id': 100, 'files': {}})
            output = io.StringIO()
            with redirect_stdout(output):
                result = self.publisher.generate_state_files(10, target)
            self.assertTrue(result['success'])
            self.assertNotIn('publicado y verificado', output.getvalue())

    def test_failure_has_one_diagnostic_not_two(self):
        with tempfile.TemporaryDirectory(dir=HERE) as directory:
            self.publisher.prepare_local_publication_set = Mock(side_effect=RuntimeError('fallo local'))
            task = module.TreeTrace('test')
            with patch.object(task, 'failure', wraps=task.failure) as failure:
                with patch.object(module, 'TreeTrace', return_value=task):
                    result = self.publisher.generate_state_files(10, Path(directory))
                self.assertFalse(result['success'])
                self.assertEqual(failure.call_count, 1)

if __name__ == '__main__':
    unittest.main()
