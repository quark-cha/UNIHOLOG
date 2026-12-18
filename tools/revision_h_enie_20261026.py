"""Revisión local autorizada por Víctor Estrada Díaz. No publica ni conecta.
Código HL3; https://estradad.es/licencia.php.
Convención confirmada por el autor: R_VED = nh/(Mc), sin pi.
"""
from pathlib import Path
import re
import json
import math
import hashlib
import zipfile
import difflib
from datetime import datetime

ROOT = Path(__file__).resolve().parents[1]
MATH = re.compile(r'\$\$[\s\S]*?\$\$|(?<!\$)\$(?!\$)[^\n$]*?\$(?!\$)')
H_REDUCED = r'\left(\frac{h}{2\pi}\right)'


def compact(text):
    return re.sub(r'\s+', '', text)


def replace_compact(text, old, new):
    """Sustituir una expresión concreta, ignorando solo espacios TeX."""
    pattern = r'\s*'.join(re.escape(c) for c in compact(old))
    return re.sub(pattern, lambda _: new, text)


def formula(match, number):
    original = match.group()
    delim = '$$' if original.startswith('$$') else '$'
    s = original[len(delim):-len(delim)]
    # La coordenada Y no es la constante; solo renombrar su uso geométrico.
    if number in (11, 19) and ('R_' in s or r'\hbar' in s or compact(s) == 'Y'):
        s = re.sub(r'\bY\b', 'ñ', s)
    s = re.sub(r'\\tilde\s*(?:\{[Nn]\}|[Nn](?![A-Za-z]))', 'ñ', s)
    s = s.replace(r'\mathcal{Ñ}', 'ñ')
    if number == 35:
        s = s.replace(r'\mathcal{N}', 'ñ')
    s = s.replace(r'P_{ved\_sch}', 'ñ')
    own = (number in (0, 7, 8, 11, 17, 19, 32, 40, 50, 51) or
           'ñ' in s or ('VED' in s and r'\hbar' in s))
    # Las referencias estándar a longitud de Planck conservan su valor.
    standard = bool(re.search(r'(?:l_p|\\ell_[pP]|\\ell\{[pP]\}|\\omega_P)', s))
    if standard and 'ñ' not in s and not ('VED' in s):
        own = False
    # Radio de carga del protón: conservar la construcción circular r_p.
    if number == 4 and ('r_p' in s or 'r_{p}' in s or compact(s).startswith(r'\hbar=')):
        own = False
    # Las fórmulas magnéticas/de presión y el circuito Q usan equivalencias
    # con h/(2pi), sin cambiar sus valores por la convención de R_VED.
    if number in (9, 12, 13, 14, 15, 39, 52):
        own = False
    for old, new in (
        (r'\frac{2 n \hbar}{\pi M c}', r'\frac{n h}{M c}'),
        (r'\frac{n_i \hbar G}{\pi c^3}', r'\frac{2 n_i h G}{c^3}'),
        (r'\frac{n \hbar G}{\pi c^3}', r'\frac{2 n h G}{c^3}'),
        (r'\frac{4 n \hbar G}{\pi c^3}', r'\frac{2 n h G}{c^3}'),
        (r'\frac{\pi c^3}{4 n \hbar}', r'\frac{c^3}{2 n h}'),
        (r'\frac{\pi c^3}{4 \hbar}', r'\frac{c^3}{2 h}'),
        (r'\frac{\pi c^3}{4 n G}', r'\frac{c^3}{2 n G}'),
        (r'\frac{\pi c^3}{n G}', r'\frac{c^3}{2 n G}'),
        (r'\frac{\pi c^3}{4 G}', r'\frac{c^3}{2 G}'),
        (r'\frac{\pi c^3}{4 G_{\mathrm{universal}}}', r'\frac{c^3}{2 G_{\mathrm{universal}}}'),
        (r'\frac{\pi c^3}{4 n}', r'\frac{c^3}{2 n}'),
        (r'\frac{2 \hbar}{\pi M_p c} \cdot 2', r'\frac{2 h}{M_p c}'),
        (r'\frac{2 \hbar}{\pi M_{BH} c} \cdot 2', r'\frac{2 h}{M_{BH} c}'),
    ):
        if own:
            s = replace_compact(s, old, new)
    if number == 7 and r'\underbrace' in s and r'\pi R_' in s:
        # Igualdad de masas, dimensionalmente kg en ambos miembros.
        s = re.sub(r'\\underbrace\{.*?\}_\{\\text\{',
                   lambda _: r'\underbrace{\frac{n h}{R_{\mathrm{VED}} c}}_{\text{',
                   s, count=1, flags=re.S)
    if own:
        s = s.replace(r'U_\hbar', 'U_h').replace(r'\hbar', 'h')
    else:
        s = s.replace(r'U_\hbar', 'U_h').replace(r'\hbar', H_REDUCED)
    # ñ cambió de normalización al confirmar R_VED = n lambda.
    if 'ñ' in s:
        for token in (r'\ell_p', r'\ell_P', 'l_p'):
            s = replace_compact(s, '4' + token + '^2', r'8\pi ' + token + '^2')
        s = s.replace(r'4.279 \times 10^{-70}', r'6.565376 \times 10^{-69}')
    if number == 4 and 'R_' in s and r'\lambda_C' in s:
        s = replace_compact(s, r'\frac{2}{\pi} \cdot \lambda_C \cdot n', r'n \lambda_C')
    if number == 7:
        s = s.replace(r'h = 1.054571817\times 10^{-34}', r'h = 6.62607015\times 10^{-34}')
        if 'R_{\mathrm{VED}}' in s and r'\approx' in s:
            if 'M_{BH}' in s:
                s = re.sub(r'\\approx.*?(?=\\ \\mathrm)', r'\\approx 2.223001 \\times 10^{-77}', s)
            elif 'M_p' in s:
                s = re.sub(r'\\approx.*?(?=\\ \\mathrm)', r'\\approx 2.642854 \\times 10^{-15}', s)
        if 'G_p' in s or 'G_{BH}' in s:
            s = s.replace(r'R_{\mathrm{VED}} R_{\mathrm{Sch}}', 'ñ')
    if number == 8:
        if 'R_{\mathrm{VED}}' in s and r'\approx' in s:
            if 'M_{BH}' in s:
                s = re.sub(r'\\approx.*?(?=\\ \\mathrm)', r'\\approx 2.223001 \\times 10^{-77}', s)
            elif 'M_p' in s:
                s = re.sub(r'\\approx.*?(?=\\ \\mathrm)', r'\\approx 2.642854 \\times 10^{-15}', s)
        if r'\approx 1.054571817' in s:
            s = s.replace(r'\approx 1.054571817', r'\approx 6.62607015')
        s = s.replace(r'R_{\mathrm{VED}} R_{\mathrm{Sch}}', 'ñ')
    return delim + s + delim


NOTES = {
    'ES': ('Convención del autor: $R_{\\mathrm{VED}}=nh/(Mc)=n\\lambda$, sin dividir por $2\\pi$. '
           'La constante se llama **ñ**: $ñ=R_{\\mathrm{VED}}R_{\\mathrm{Sch}}$. '
           'Un radio de circunferencia equivalente, si se utiliza, se denota separadamente como $r=R_{\\mathrm{VED}}/(2\\pi)$.'),
    'EN': ('Author’s convention: $R_{\\mathrm{VED}}=nh/(Mc)=n\\lambda$, without division by $2\\pi$. '
           'The constant is named **ñ**: $ñ=R_{\\mathrm{VED}}R_{\\mathrm{Sch}}$. '
           'An equivalent circular radius, when used, is denoted separately as $r=R_{\\mathrm{VED}}/(2\\pi)$.'),
    'FR': ('Convention de l’auteur : $R_{\\mathrm{VED}}=nh/(Mc)=n\\lambda$, sans division par $2\\pi$. '
           'La constante se nomme **ñ** : $ñ=R_{\\mathrm{VED}}R_{\\mathrm{Sch}}$. '
           'Un rayon de circonférence équivalente est noté séparément $r=R_{\\mathrm{VED}}/(2\\pi)$.'),
}


def chapter(s, number, lang):
    original = s
    s = MATH.sub(lambda m: formula(m, number), s)
    # Nombres de la constante en prosa y títulos, sin tocar coordenadas.
    s = re.sub(r'\\tilde\s*(?:\{[Nn]\}|[Nn](?![A-Za-z]))', 'ñ', s)
    s = s.replace(r'\mathcal{Ñ}', 'ñ')
    if number == 35:
        s = s.replace(r'\mathcal{N}', 'ñ')
    s = s.replace('GQ = HQ/ℏ', 'GQ = 2π·HQ/h')
    s = s.replace('ℏ', 'h').replace('ħ', 'h')
    s = s.replace(r'\hbar', H_REDUCED)
    s = re.sub(r'(?<!\w)Ñ(?!\w)', 'ñ', s)
    if number in (0, 11, 19):
        for old, new in [('Planck reducida', 'Planck'), ('reduced Planck constant', 'Planck constant'),
                         ('Planck réduite', 'Planck')]:
            s = s.replace(old, new)
    if number == 11:
        s = s.replace('$Y$', '$ñ$')
    if number in (7, 8, 11) and s != original:
        note = NOTES.get(lang)
        if note:
            # Insertar tras el DOI, conservar todos los apartados originales.
            pos = s.find('<hr>')
            s = s[:pos] + note + '\n\n' + s[pos:] if pos >= 0 else s
    return s


CORE = {0, 4, 7, 8, 11, 17, 19, 32, 40}


def conservative_chapter(s, number, lang):
    if number in CORE:
        out = chapter(s, number, lang)
        # No insertar una nueva normalización circular en la explicación.
        if lang in NOTES:
            old_note=NOTES[lang]
            shorter=old_note.split(' Un radio de circunferencia')[0]
            shorter=shorter.split(' An equivalent circular radius')[0]
            shorter=shorter.split(' Un rayon de circonférence')[0]
            out=out.replace(old_note,shorter)
        if number in (4, 17):
            def fix_mass(m):
                value=m.group()
                if 'VED' in value:
                    value=replace_compact(value, r'2\pi c R_', 'c R_')
                return value
            out=MATH.sub(fix_mass,out)
        if number == 7:
            out=out.replace(r'G(n) = \frac{c^3}{2 h} \cdot \frac{R_{\mathrm{VED}} R_{\mathrm{Sch}}}{n}',
                            r'ñ = R_{\mathrm{VED}} R_{\mathrm{Sch}} = \frac{2 n h G(n)}{c^3}'
                            '\n\\qquad\n' + r'G(n) = \frac{ñ c^3}{2 n h}')
            out=out.replace(r'1.321409 \times 10^{-15}',r'1.321427 \times 10^{-15}')
            # ñ se mantiene nombrada, también en los ejemplos numéricos.
            for key in ('G_p','G_{BH}'):
                token=key+r' = \frac{c^3}{2 h}'
                out=out.replace(token,
                    r'ñ = R_{\mathrm{VED}} R_{\mathrm{Sch}} \approx 6.565376 \times 10^{-69}\ \mathrm{m^2}'
                    '\n\\qquad\n'+token)
        if number in (7,8):
            out=out.replace(r'\approx 2.954 \times 10^8',r'\approx 2.953384 \times 10^8')
        if number == 8:
            out=out.replace(r'h(n) = \frac{c^3}{2 G_{\mathrm{universal}}}',
                            r'h = \frac{c^3}{2 G(n)}')
            old={
             'ES':'3. **Límite de onda libre:** Para $n \\to \\infty$, $h(n) \\to 0$, consistente con que la energía libre no genera gravedad.',
             'EN':'3. **Free wave limit:** For $n \\to \\infty$, $h(n) \\to 0$, consistent with free energy not generating gravity.',
             'FR':None,
            }.get(lang)
            new={
             'ES':'3. **Límite de onda libre:** Para ñ y h fijos, $G(n)=ñc^3/(2nh) \\to 0$ cuando $n \\to \\infty$; h permanece constante.',
             'EN':'3. **Free wave limit:** At fixed ñ and h, $G(n)=ñc^3/(2nh) \\to 0$ as $n \\to \\infty$; h remains constant.',
             'FR':'3. **Limite d’onde libre :** À ñ et h fixés, $G(n)=ñc^3/(2nh) \\to 0$ lorsque $n \\to \\infty$ ; h reste constante.',
            }.get(lang)
            if new:
                out=re.sub(r'(?m)^3\. .*?h\(n\).*$',lambda _:new,out)
        return out
    # Conservar los otros capítulos: no modificar pruebas o radios ajenos al lote.
    return s


def transform(text, filename):
    default = re.match(r'([A-Z]{2})_(\d+)', filename)
    lang = default[1] if default else filename[:2]
    number = int(default[2]) if default else None
    chunks = re.split(r'(?m)(?=^# [A-Z]{2}_\d+(?:[: —\s]))', text)
    result = []
    for s in chunks:
        header = re.match(r'# ([A-Z]{2})_(\d+)', s)
        n = int(header[2]) if header else number
        result.append(conservative_chapter(s, n, header[1] if header else lang))
    return ''.join(result)


def main():
    if (ROOT/'datos/revision_h_enie_20261026_142315/manifest.json').is_file():
        raise SystemExit('Revisión ya aplicada. No se vuelve a escribir la obra; consultar el informe final de sincronización.')
    sources = [p for p in ROOT.glob('*.md') if re.match(r'^[A-Z]{2}_(?:\d|TOT_|EINSTEINVED)', p.name)]
    changes = []
    for p in sorted(sources):
        before = p.read_text(encoding='utf-8-sig')
        after = transform(before, p.name)
        if before != after:
            changes.append((p, before, after))
    stamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    out = ROOT/'datos'/('revision_h_enie_'+stamp)
    out.mkdir(parents=True, exist_ok=False)
    with zipfile.ZipFile(out/'originales.zip', 'x', zipfile.ZIP_DEFLATED) as z:
        for p, _, _ in changes:
            z.write(p, p.relative_to(ROOT).as_posix())
    manifest=[]
    diff=[]
    for p,before,after in changes:
        # Impedir pérdida de apartados: las adiciones no sustituyen capítulos.
        assert len(re.findall(r'^#{1,6} ', before, re.M)) == len(re.findall(r'^#{1,6} ', after, re.M)), p
        p.write_text(after, encoding='utf-8')
        manifest.append({'archivo':p.relative_to(ROOT).as_posix(),
                         'sha256_anterior':hashlib.sha256(before.encode()).hexdigest(),
                         'sha256_nuevo':hashlib.sha256(after.encode()).hexdigest()})
        diff.extend(difflib.unified_diff(before.splitlines(True),after.splitlines(True),
                                         fromfile=p.name+' (antes)',tofile=p.name+' (después)'))
    (out/'cambios.diff').write_text(''.join(diff),encoding='utf-8')
    (out/'manifest.json').write_text(json.dumps({'convencion_confirmada':'R_VED = nh/(Mc)',
        'constante':'ñ = 2nhG(n)/c³','G':'G(n) = ñc³/(2nh)',
        'archivos':manifest,'publicado':False},ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'informe':str(out),'archivos_modificados':len(changes)},ensure_ascii=True))


if __name__ == '__main__':
    main()
