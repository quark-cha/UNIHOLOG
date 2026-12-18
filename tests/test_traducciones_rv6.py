"""Traducciones del original de Víctor Estrada Díaz; estradad.es/licencia.php."""
from collections import Counter
import csv
from pathlib import Path
import re
import unittest

ROOT=Path(__file__).resolve().parents[1]
LANGUAGES=('EN','FR','IT','PT','DE','AR','JP','RU','CH')
URL='https://estradad.es/teorias/pdf/DEMUESTRA/proyectos/ES_46_RV6/'


def expressions(text):
    return re.findall(r'\$\$.*?\$\$|(?<!\$)\$(?!\$).*?(?<!\$)\$(?!\$)',text,re.S)


def normalize_math(expression):
    # Translate prose in \text{}, but preserve identifiers, operators and numbers.
    return re.sub(r'\s+','',re.sub(r'\\text\{[^{}]*\}',r'\\text{}',expression))


class Rv6TranslationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source=(ROOT/'ES_46_RV6.md').read_text(encoding='utf-8-sig')

    def test_nine_complete_sources_and_numbered_sections(self):
        chapter=lambda t:re.findall(r'^#{1,6}\s+(\d+(?:\.\d+)*)(?:[.\s]|$)',t,re.M)
        for lang in LANGUAGES:
            with self.subTest(language=lang):
                text=(ROOT/f'{lang}_46_RV6.md').read_text(encoding='utf-8-sig')
                self.assertRegex(text,rf'^# {lang}_46_00:[ \t]+\S')
                self.assertEqual(chapter(text),chapter(self.source))
                self.assertEqual(len(re.findall(r'^#+ ',text,re.M)),len(re.findall(r'^#+ ',self.source,re.M)))
                self.assertNotRegex(text,r'@@M\d+@@|@\d+@|\ufffd')
                self.assertIn('Víctor Estrada Díaz',text)
                self.assertIn(URL,text)
                self.assertLess(text.index(URL),text.index('# 0.'))

    def test_every_mathematical_expression_and_display_order_is_preserved(self):
        expected=Counter(map(normalize_math,expressions(self.source)))
        displays=lambda t:list(map(normalize_math,re.findall(r'\$\$.*?\$\$',t,re.S)))
        for lang in LANGUAGES:
            with self.subTest(language=lang):
                text=(ROOT/f'{lang}_46_RV6.md').read_text(encoding='utf-8-sig')
                self.assertEqual(Counter(map(normalize_math,expressions(text))),expected)
                self.assertEqual(displays(text),displays(self.source))
                self.assertEqual(re.findall(r'^Deps:.*',text,re.M),re.findall(r'^Deps:.*',self.source,re.M))

    def test_catalog_main_revision_is_explicit_in_every_language(self):
        with (ROOT/'web-base/documentos_principales.csv').open(encoding='utf-8-sig',newline='') as f:
            row=next(r for r in csv.DictReader(f,delimiter=';') if r['Id']=='46')
        for lang in ('ES',)+LANGUAGES:
            self.assertEqual(row[lang],f'{lang}_46_RV6.pdf')
        with (ROOT/'catalogo.cat').open(encoding='utf-8-sig',newline='') as f:
            row=next(r for r in csv.DictReader(f,delimiter=';') if r['Id']=='46')
        for lang in ('ES',)+LANGUAGES:
            self.assertTrue(row[lang],lang)

    def test_titles_identify_the_proof_and_latest_revision(self):
        for lang in ('ES',)+LANGUAGES:
            with self.subTest(language=lang):
                text=(ROOT/f'{lang}_46_RV6.md').read_text(encoding='utf-8-sig')
                self.assertIn('46-RV6',text.splitlines()[0])
                self.assertNotIn('FUNDAMENTOS',text.splitlines()[0])
                self.assertIn(URL,text.split('# 0.',1)[0])

    def test_shared_demuestra_link_is_not_rewritten_to_missing_translations(self):
        for lang in LANGUAGES:
            text=(ROOT/f'{lang}_46_RV6.md').read_text(encoding='utf-8-sig')
            self.assertIn('](%s)'%URL,text)
            self.assertNotIn('/proyectos/'+lang+'_46_RV6/',text)


if __name__=='__main__':
    unittest.main()
