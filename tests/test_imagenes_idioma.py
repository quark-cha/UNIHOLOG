"""The MD selects one image; HTML, PDF and DOCX share that content."""

import base64
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT.parent/'PUBLICAR'))
from PackPublica.documento import Documento
from PackPublica.imagenes import resolver_imagen_local
from PackPublica.md import Md
import es52_idiomas


class LanguageImageTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory(dir=ROOT)
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        (self.root/'img').mkdir()
        logger = patch('PackPublica.base._get_logger', return_value=Mock())
        logger.start()
        self.addCleanup(logger.stop)

    def image(self, name, content):
        path = self.root/'img'/name
        path.write_bytes(content)
        return path

    def md(self, language='EN'):
        path = self.root/(language+'_52_test.md')
        path.write_text('# Title\n\n![Diagram](./img/ES_diagram.png)\n', encoding='utf-8')
        return Md(Documento(path))

    def test_localized_image_has_priority_over_spanish(self):
        self.image('ES_diagram.png', b'spanish')
        for lang in ('EN', 'FR'):
            with self.subTest(language=lang):
                localized = self.image(lang+'_diagram.png', lang.encode())
                self.assertEqual(resolver_imagen_local('./img/ES_diagram.png', self.root, lang), localized)

    def test_absent_translation_falls_back_to_spanish(self):
        spanish = self.image('ES_diagram.png', b'spanish')
        for lang in ('EN', 'FR'):
            self.assertEqual(resolver_imagen_local('./img/'+lang+'_diagram.png', self.root, lang), spanish)

    def test_unprefixed_original_is_preserved_when_no_variant_exists(self):
        original = self.image('diagram.png', b'original')
        self.assertEqual(resolver_imagen_local('./img/FR_diagram.png', self.root, 'fr'), original)

    def test_remote_images_are_not_downloaded_or_replaced(self):
        for url in ('https://example.org/ES_diagram.png', '//example.org/diagram.png',
                    'data:image/png;base64,eA=='):
            self.assertIsNone(resolver_imagen_local(url, self.root, 'fr'))

    def test_missing_original_is_an_error_not_a_fabricated_image(self):
        with self.assertRaisesRegex(FileNotFoundError, 'ES_diagram.png'):
            resolver_imagen_local('./img/FR_diagram.png', self.root, 'fr')
        self.assertEqual(list((self.root/'img').iterdir()), [])

    def test_html_pdf_and_docx_receive_the_same_selected_image(self):
        self.image('ES_diagram.png', b'spanish')
        self.image('FR_diagram.png', b'french')
        source = self.md('FR')
        before = source.fichero.read_bytes()
        previous = os.getcwd()
        os.chdir(self.root)
        try:
            html = source.html(forzar=True)
            encoded = base64.b64encode(b'french').decode()
            self.assertIn('data:image/png;base64,'+encoded, html.contenido)
            with patch('PackPublica.html.Pdf') as pdf, patch('PackPublica.html.Docx') as docx:
                html.pdf()
                html.docx()
                pdf.assert_called_once_with(html.contenido, source.documento, page_size='6x9')
                docx.assert_called_once_with(html.contenido, source.documento)
            self.assertEqual(source.fichero.read_bytes(), before)
        finally:
            os.chdir(previous)

    def test_html_is_regenerated_before_and_after_translation_is_added(self):
        self.image('ES_diagram.png', b'spanish')
        source = self.md()
        previous = os.getcwd()
        os.chdir(self.root)
        try:
            first = source.html(forzar=True)
            self.assertIn(base64.b64encode(b'spanish').decode(), first.contenido)
            self.assertIsNotNone(source.html())
            self.image('EN_diagram.png', b'english')
            updated = source.html()
            self.assertIsNotNone(updated)
            self.assertIn(base64.b64encode(b'english').decode(), updated.contenido)
        finally:
            os.chdir(previous)

    def test_html_is_regenerated_when_image_content_changes(self):
        image = self.image('ES_diagram.png', b'first')
        source = self.md()
        previous = os.getcwd()
        os.chdir(self.root)
        try:
            source.html(forzar=True)
            self.assertIsNotNone(source.html())
            image.write_bytes(b'updated')
            self.assertIsNotNone(source.html())
        finally:
            os.chdir(previous)

    def test_existing_newer_html_is_overwritten_not_reused(self):
        self.image('ES_diagram.png', b'spanish')
        source = self.md()
        previous = os.getcwd()
        os.chdir(self.root)
        try:
            source.html()
            output = self.root/'htmls'/source.fichero.with_suffix('.html').name
            output.write_text('STALE OUTPUT', encoding='utf-8')
            future = source.fichero.stat().st_mtime+10000
            os.utime(output, (future, future))
            self.assertIsNotNone(source.html(forzar=False))
            self.assertNotIn('STALE OUTPUT', output.read_text(encoding='utf-8'))
        finally:
            os.chdir(previous)

    def test_publication_copy_retains_original_and_localized_image(self):
        self.image('ES_diagram.png', b'spanish')
        self.image('EN_diagram.png', b'english')
        source = self.md().fichero
        with patch.object(es52_idiomas, 'ROOT', self.root):
            records = es52_idiomas.stage_images([source], self.root/'pdfs')
        self.assertEqual(set(records), {'img/ES_diagram.png', 'img/EN_diagram.png'})
        self.assertEqual((self.root/'pdfs/img/ES_diagram.png').read_bytes(), b'spanish')
        self.assertEqual((self.root/'pdfs/img/EN_diagram.png').read_bytes(), b'english')


if __name__ == '__main__':
    unittest.main()
