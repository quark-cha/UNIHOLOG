"""Preserve the author's modular rule and the surrounding original text."""

import importlib.util
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import es52_idiomas

spec = importlib.util.spec_from_file_location('control_v', ROOT/'Traductores_V/Pruebas_V/control_trabajo_v2_v3.py')
CONTROL = importlib.util.module_from_spec(spec)
spec.loader.exec_module(CONTROL)


class ModularCompositionTests(unittest.TestCase):
    def test_rule_present_in_nine_documents_with_matching_translated_formulas(self):
        for role in ('main', 'translator', 'results'):
            formulas = []
            for lang in ('ES', 'EN', 'FR'):
                name = lang+'_52_'+{'main': 'Maquina_V_UNIHOLOG',
                    'translator': 'Traductores_y_compiladores_de_V',
                    'results': 'Resultados_preparacion'}[role]+'.md'
                path = ROOT/'Traductores_V'/name if role == 'translator' and lang == 'ES' else ROOT/name
                data = path.read_bytes()
                original, section_sha = CONTROL.extraer_aclaracion(data)
                self.assertEqual(len(section_sha), 64)
                self.assertNotIn(b'V_COMPOSITION_RULE_BEGIN', original)
                text = data.decode('utf-8').replace('\r\n', '\n').split('<!-- V_COMPOSITION_RULE_BEGIN -->')[1].split('<!-- V_COMPOSITION_RULE_END -->')[0]
                self.assertIn(r'\mathbf{x}_i(t_i)\in\{0,1\}^{r_i}', text)
                formulas.append(es52_idiomas.preserved_parts(text)[1])
            self.assertEqual(formulas[0], formulas[1])
            self.assertEqual(formulas[0], formulas[2])

    def test_only_the_added_section_is_removed(self):
        for newline in (b'\n', b'\r\n'):
            section = newline.join((b'<!-- V_COMPOSITION_RULE_BEGIN -->', b'new',
                                    b'<!-- V_COMPOSITION_RULE_END -->', b'', b''))
            original, _ = CONTROL.extraer_aclaracion(b'before'+newline+newline+section+b'after')
            self.assertEqual(original, b'before'+newline+newline+b'after')

    def test_missing_or_repeated_boundaries_are_rejected(self):
        for data in (b'no section', b'<!-- V_COMPOSITION_RULE_BEGIN -->\n'*2):
            with self.assertRaises(ValueError):
                CONTROL.extraer_aclaracion(data)


if __name__ == '__main__':
    unittest.main()
