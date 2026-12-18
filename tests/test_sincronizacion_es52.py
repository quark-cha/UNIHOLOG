"""Keep Spanish authoritative and protect files outside the approved copy. HL3."""

import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import es52_idiomas as languages
import sincronizar_demostrables_es52 as sync


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class SynchronizationTests(unittest.TestCase):
    def test_all_demonstrable_spanish_mds_have_identical_demuestra_copies(self):
        sources = [p for p in sync.sources() if sync.demonstrable(p)]
        self.assertTrue(sources)
        for source in sources:
            target = sync.TARGET/source.name
            self.assertEqual(sha(source), sha(target))
        languages.check_spanish()
        self.assertEqual(len(sources), 1)

    def test_complements_are_not_demonstrable(self):
        for name in ('ES_52_Laminas_Q_V.md', 'ES_52_Resultados_preparacion.md',
                     'ES_52_presentacion_linkedin.md'):
            self.assertFalse(sync.demonstrable(ROOT/name))

    def test_unicode_translations_keep_corrections_and_language_links(self):
        for language in ('EN', 'FR'):
            result = languages.validate_unicode(language)
            self.assertEqual(result['links'], 25)
            self.assertEqual(result['blocks'], 45)

    def test_images_keep_md_relative_layout_in_publication_copy(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as directory:
            base = Path(directory)
            source = base/'ES_52_test.md'
            image = base/'img/test.png'
            image.parent.mkdir()
            image.write_bytes(b'original image bytes')
            source.write_text('![Test](./img/test.png)\n', encoding='utf-8')
            with patch.object(languages, 'ROOT', base):
                result = languages.stage_images([source], base/'pdfs')
            self.assertEqual(result, {'img/test.png': sha(image)})
            self.assertEqual(sha(image), sha(base/'pdfs/img/test.png'))

    def test_images_outside_the_mds_img_folder_are_rejected(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as directory:
            base = Path(directory)
            source = base/'ES_52_test.md'
            source.write_text('![Test](../foreign.png)\n', encoding='utf-8')
            with patch.object(languages, 'ROOT', base), self.assertRaises(ValueError):
                languages.stage_images([source], base/'pdfs')

    def fixture(self, workspace):
        root = workspace/'UNIHOLOG'
        source = root/'ES_52_prueba.md'
        target = workspace/'DEMUESTRA/Proyectos/ES_52'/source.name
        other = workspace/'DEMUESTRA/engine.py'
        source.parent.mkdir(parents=True)
        target.parent.mkdir(parents=True)
        source.write_text('# ES_52: contenido corregido\n', encoding='utf-8')
        target.write_text('# ES_52: original\n', encoding='utf-8')
        other.write_text('original', encoding='utf-8')
        digest = sha(target)
        baseline = {target.relative_to(workspace).as_posix(): digest,
                    other.relative_to(workspace).as_posix(): sha(other)}
        guard = root/'bck/traducciones_ES_52_20261016/control_demuestra_antes.json'
        guard.parent.mkdir(parents=True)
        guard.write_text(json.dumps(baseline), encoding='utf-8')
        target.write_bytes(source.read_bytes())
        record = {'fuente': source.name, 'destino': target.relative_to(workspace).as_posix(),
                  'sha256': sha(source), 'sha256_original_protegido': digest}
        manifest = root/'SINCRONIZACION_DEMOSTRABLES_ES_52.json'
        manifest.write_text(json.dumps({'tipo': 'SINCRONIZACION_DEMOSTRABLES_ES_52',
                                        'archivos': [record]}), encoding='utf-8')
        return root, source, target, other

    def test_authorized_copy_passes_but_other_changes_are_rejected(self):
        for tamper in (None, 'source', 'target', 'other'):
            with self.subTest(tamper=tamper), tempfile.TemporaryDirectory(dir=ROOT) as directory:
                root, source, target, other = self.fixture(Path(directory))
                with patch.object(languages, 'ROOT', root):
                    if tamper is None:
                        self.assertEqual(languages.check_demuestra(), 1)
                    else:
                        {'source': source, 'target': target, 'other': other}[tamper].write_text('tampered', encoding='utf-8')
                        with self.assertRaises((ValueError, RuntimeError)):
                            languages.check_demuestra()


if __name__ == '__main__':
    unittest.main()
