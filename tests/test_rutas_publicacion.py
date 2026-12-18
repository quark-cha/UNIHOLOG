"""Destinos de publicación de UNIHOLOG. Víctor Estrada Díaz; estradad.es/licencia.php."""
import ast
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class RutasPublicacionTests(unittest.TestCase):
    def publisher(self, name):
        tree=ast.parse((ROOT/'publica.py').read_text(encoding='utf-8-sig'))
        node=next(n for n in ast.walk(tree) if isinstance(n,ast.Assign)
                  and any(isinstance(t,ast.Name) and t.id==name for t in n.targets))
        return {k.arg:ast.literal_eval(k.value) for k in node.value.keywords}

    def test_markdown_upload_cannot_include_root_pdfs(self):
        options=self.publisher('wp_md')
        self.assertEqual(options['extensions'],{'.md'})
        self.assertEqual(options['remote_dir'],'/estradad.es/teorias/pdf/UNIHOLOG/md')

    def test_pdf_upload_uses_only_the_pdfs_directory(self):
        options=self.publisher('wp_pdf')
        self.assertEqual(options['extensions'],{'.pdf'})
        self.assertEqual(options['local_dir'],'./pdfs')
        self.assertEqual(options['remote_dir'],'/estradad.es/teorias/pdf/UNIHOLOG')

    def test_auxiliary_converter_cannot_create_root_artifacts(self):
        tree=ast.parse((ROOT/'sincronizar_resultados_v.py').read_text(encoding='utf-8-sig'))
        node=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='main')
        scope={}
        exec(compile(ast.Module(body=[node],type_ignores=[]),'procedimiento_auxiliar','exec'),scope)
        with self.assertRaises(SystemExit) as stopped:
            scope['main']()
        self.assertIn('reune_md.py',str(stopped.exception))
        self.assertIn('publica.py',str(stopped.exception))

    def test_translation_helper_cannot_copy_html_to_pdfs(self):
        tree=ast.parse((ROOT/'es52_idiomas.py').read_text(encoding='utf-8-sig'))
        node=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='render')
        scope={}
        exec(compile(ast.Module(body=[node],type_ignores=[]),'conversor_traducciones','exec'),scope)
        with self.assertRaises(RuntimeError) as stopped:
            scope['render']([])
        self.assertIn('reune_md.py',str(stopped.exception))
        self.assertIn('publica.py',str(stopped.exception))

if __name__=='__main__':
    unittest.main()
