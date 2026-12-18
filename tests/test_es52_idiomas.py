import importlib.util
from pathlib import Path
import tempfile
import json
import shutil
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('es52_idiomas', ROOT / 'es52_idiomas.py')
MODULE = importlib.util.module_from_spec(spec)
spec.loader.exec_module(MODULE)


class TranslationChecks(unittest.TestCase):
    def test_all_twelve_translations_preserve_math_and_language_links(self):
        for language in MODULE.LANGUAGES:
            for source in MODULE.SOURCES:
                with self.subTest(language=language, source=source):
                    result = MODULE.validate(language, source)
                    self.assertGreater(result['sections'], 0)

    def test_destination_is_flat_and_language_specific(self):
        for lang in MODULE.LANGUAGES:
            path = MODULE.destination(MODULE.SOURCES[2], lang)
            self.assertEqual(path.parent, ROOT)
            self.assertEqual(path.name, lang + '_52_Traductores_y_compiladores_de_V.md')

    def test_code_dollars_are_not_mistaken_for_formulas(self):
        text = '# Title\n\n$x=1$\n\n```sh\necho $HOME\n```\n\n$$y=2$$\n'
        fences, math, images = MODULE.preserved_parts(text)
        self.assertEqual(math, ['$x=1$', '$$y=2$$'])
        self.assertEqual(fences, ['echo $HOME\n'])
        self.assertEqual(images, [])

    def test_normalization_updates_documents_not_programs_or_images(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as directory:
            path = Path(directory) / 'FR_52_test.md'
            path.write_text('[Base](../EN_52_Maquina_V_UNIHOLOG.pdf)\n'
                            '[Tool](https://estradad.es/teorias/pdf/DEMUESTRA/proyectos/ES_52/Traductores_V/ES_52_Traductores_y_compiladores_de_V.pdf)\n'
                            '[Program](https://estradad.es/comparacion/ES_52.py)\n'
                            '![Image](img/ES_52.png)\n', encoding='utf-8')
            MODULE.normalize_links(path, 'FR')
            result = path.read_text(encoding='utf-8')
            self.assertIn('](./FR_52_Maquina_V_UNIHOLOG.pdf)', result)
            self.assertIn('](./FR_52_Traductores_y_compiladores_de_V.pdf)', result)
            self.assertIn('https://estradad.es/comparacion/ES_52.py', result)
            self.assertIn('img/ES_52.png', result)

    def test_program_links_keep_the_actual_shared_resource(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as directory:
            path = Path(directory) / 'EN_52_test.md'
            path.write_text('[v1](../../comparacion/v1.py)', encoding='utf-8')
            MODULE.normalize_links(path, 'EN')
            self.assertIn('/DEMUESTRA/comparacion/v1.py', path.read_text(encoding='utf-8'))

    def test_language_cards_open_the_main_document_not_a_later_supplement(self):
        php = shutil.which('php') or r'C:/xampp/php/php.exe'
        if not Path(php).is_file():
            self.skipTest('PHP unavailable')
        with tempfile.TemporaryDirectory(dir=ROOT) as directory:
            folder = Path(directory)
            shutil.copy2(ROOT / 'web-base/index.php', folder / 'index.php')
            shutil.copy2(ROOT / 'web-base/documentos_principales.csv', folder / 'documentos_principales.csv')
            for language in ('ES', 'EN', 'FR'):
                for suffix in ('Maquina_V_UNIHOLOG', 'Relaciones_medida_y_Bell'):
                    (folder / f'{language}_52_{suffix}.pdf').write_bytes(b'PDF fixture')
            code = 'ob_start(); require $argv[1]; ob_end_clean(); echo json_encode($docs[52]["files"]);'
            result = subprocess.run([php, '-r', code, str(folder / 'index.php')],
                                    capture_output=True, text=True, encoding='utf-8', timeout=20)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stderr, '')
            files = json.loads(result.stdout)
            for language in ('es', 'en', 'fr'):
                self.assertEqual(files[language]['pdf'], f'{language.upper()}_52_Maquina_V_UNIHOLOG.pdf')


if __name__ == '__main__':
    unittest.main()
