<?php
// ============================================================
// LICENCIA DUAL – TEXTO INTEGRADO
// La salida Markdown se solicita exclusivamente con formato=md
// ============================================================

$idiomas_disponibles = ['es', 'en', 'fr', 'zh', 'de', 'it', 'ar', 'ja', 'pt', 'el'];

// El código de idioma solo necesita caracteres ASCII.
$idioma_recibido = $_GET['idioma'] ?? 'es';
$idioma = is_string($idioma_recibido)
    ? strtolower(trim($idioma_recibido))
    : 'es';

if (!in_array($idioma, $idiomas_disponibles, true)) {
    $idioma = 'es';
}

$licencias = [
    'es' => <<<'TXT'
# Licencia Dual

- **Texto (CC BY-NC-SA 4.0)**: Compartir, adaptar, no comercial, atribución, compartir igual.
- **Código: HL3 con condición adicional no comercial (VED-HL3-NC 1.0). La explotación comercial requiere autorización previa, expresa y por escrito de Víctor Estrada Díaz. No es HL3 estándar.**

**Principios éticos**: Respeto a la dignidad humana, no uso lucrativo sin permiso, prohibición de usos dañinos.

Más info: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [HL3 (base)](https://firstdonoharm.dev/version/3/0/)

Reconocer expresamente la autoría de Víctor Estrada Díaz y conservar la referencia a su obra, sus avisos y licencias.

Esta condición regula nuevas concesiones identificadas. No revoca derechos anteriormente concedidos ni modifica licencias de terceros.

LicenseRef-VED-HL3-NC-1.0
https://estradad.es/licencia.php?idioma=es

VED-HL3-NC 1.0 — HL3 CON CONDICIÓN ADICIONAL NO COMERCIAL
Identificador propio: LicenseRef-VED-HL3-NC-1.0
Fecha de esta declaración: 18 de diciembre de 2026
Autor y titular del material original: Víctor Estrada Díaz
Obra: https://estradad.es/
Condiciones: https://estradad.es/licencia.php

1. NATURALEZA Y BASE ÉTICA
Esta es una adaptación propia del autor, no el texto estándar de HL3 ni una
licencia oficial de sus redactores. Incorpora por referencia las condiciones
de la Hippocratic License 3.0 disponibles en:
https://firstdonoharm.dev/version/3/0/full.html
La condición adicional del apartado 3 limita expresamente las concesiones de
uso y explotación comercial. No debe identificarse esta adaptación como HL3
estándar sin mencionar la condición no comercial.

2. AUTORÍA Y PERMISOS NO COMERCIALES
En las nuevas concesiones identificadas con esta licencia, el autor permite
usar, estudiar, copiar, modificar y distribuir su código original con fines
no comerciales, sujeto a las condiciones éticas de HL3 y a esta declaración.
Debe reconocerse expresamente la autoría de Víctor Estrada Díaz, conservarse
la referencia a su obra, esta licencia y los avisos originales, e identificarse
las modificaciones y sus responsables sin atribuir al autor cambios ajenos.
Los derivados del material aquí licenciado deben conservar estas condiciones.

3. CONDICIÓN ADICIONAL NO COMERCIAL
No se concede autorización para la explotación comercial del código original
del autor ni de sus derivados sin autorización previa, expresa y por escrito
de Víctor Estrada Díaz. Esta condición se aplica también a las facultades de
las secciones 2.1 y 2.2 de la base HL3 cuando impliquen explotación comercial.
No se ofrece HL3 estándar como alternativa para eludir esta condición en las
nuevas concesiones expresamente identificadas con esta adaptación.

Se entiende por explotación comercial un uso dirigido principalmente a
obtener una ventaja comercial o contraprestación monetaria, incluida la venta
de copias o derivados y la incorporación del código a productos o servicios
comerciales. La atribución, la disponibilidad pública del código o la ausencia
de cobro por la descarga no constituyen por sí mismas un permiso comercial.
Una autorización comercial requiere un acuerdo escrito que delimite su
alcance y conserve la autoría y las condiciones éticas. No se presume concedida.

4. CONDICIONES ÉTICAS
Se mantienen las condiciones éticas de la base HL3. Además, el autor prohíbe
destinar su material a guerra, dominación, explotación de personas, vigilancia
masiva, discriminación, daño ambiental o usos contrarios a los derechos humanos
o a la dignidad humana. Un acuerdo comercial no levanta estas prohibiciones.

5. VERSIONES ANTERIORES Y CÓDIGO CONSERVADO
Esta declaración regula nuevas concesiones expresamente identificadas con
VED-HL3-NC. No revoca ni restringe retroactivamente derechos válidamente
concedidos bajo licencias anteriores. La mera adición de este documento no
convierte todas las versiones pasadas en no comerciales ni elimina el acceso
a ellas. Cada versión se interpreta con sus avisos y concesiones aplicables.

Las copias de máquinas congeladas pueden conservar sus bytes y sus avisos
históricos. El manifiesto de licencias de esta entrega permite identificarlas.
No modificar sus huellas ni sus avisos para aparentar una concesión distinta.
La referencia a esta adaptación en una distribución nueva no niega los
permisos anteriores que un destinatario pudiera acreditar.

6. ALCANCE Y TERCEROS
La licencia solo alcanza los derechos que corresponden al autor sobre su
código original. No cambia licencias de dependencias, referencias, aportaciones
de terceros ni textos o código con una licencia aplicable distinta. No crea
derechos exclusivos sobre ideas, hechos o conocimientos que no los tengan.
Los textos del autor mantienen CC BY-NC-SA 4.0, salvo indicación específica.

7. AVISOS Y COPIAS
Conservar esta declaración y el enlace a la base HL3 con las copias y derivados.
El identificador abreviado o un comentario en un archivo no sustituye el texto
completo. Los avisos deben acompañar también las distribuciones electrónicas.
El autor conserva la posibilidad de acordar otras licencias por escrito.

8. LÍMITES
El material se facilita sin garantías en la medida permitida por la normativa
aplicable. Este texto no garantiza la eficacia de una reclamación, no sustituye
asesoramiento jurídico y no modifica derechos imperativos. Ante discrepancias
de traducción de esta declaración del autor, el texto español es la referencia,
sin alterar el significado de la base HL3 ni los derechos anteriores.
TXT,

    'en' => <<<'TXT'
# Dual License

- **Text (CC BY-NC-SA 4.0)**: Share, adapt, non-commercial, attribution, share alike.
- **Code: HL3 with an additional non-commercial condition (VED-HL3-NC 1.0). Commercial exploitation requires prior, express, written authorization from Víctor Estrada Díaz. This is not standard HL3.**

**Ethical principles**: Respect for human dignity, no lucrative use without permission, prohibition of harmful uses.

More info: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [HL3 (base)](https://firstdonoharm.dev/version/3/0/)

Explicitly credit Víctor Estrada Díaz and preserve the reference to his work, notices and licenses.

This condition governs newly identified grants. It does not revoke previously granted rights or change third-party licenses.

LicenseRef-VED-HL3-NC-1.0
https://estradad.es/licencia.php?idioma=es
TXT,

    'fr' => <<<'TXT'
# Licence Duale

- **Texte (CC BY-NC-SA 4.0)** : Partager, adapter, non commercial, attribution, partage à l'identique.
- **Code : HL3 avec condition supplémentaire non commerciale (VED-HL3-NC 1.0). Toute exploitation commerciale exige une autorisation préalable, expresse et écrite de Víctor Estrada Díaz. Ce n’est pas HL3 standard.**

**Principes éthiques** : Respect de la dignité humaine, pas d'utilisation lucrative sans autorisation, interdiction des usages nuisibles.

Plus d'infos : [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [HL3 (base)](https://firstdonoharm.dev/version/3/0/)

Reconnaître explicitement Víctor Estrada Díaz comme auteur et conserver les références, avis et licences.

Cette condition régit les nouvelles autorisations identifiées. Elle ne révoque pas les droits antérieurs et ne modifie pas les licences de tiers.

LicenseRef-VED-HL3-NC-1.0
https://estradad.es/licencia.php?idioma=es
TXT,

    'zh' => <<<'TXT'
# 双重许可证

- **文本 (CC BY-NC-SA 4.0)**：分享、改编、非商业、署名、相同方式共享。
- **代码：HL3 加非商业附加条件（VED-HL3-NC 1.0）。商业利用须事先获得 Víctor Estrada Díaz 明确的书面授权。这不是标准 HL3。**

**伦理原则**：尊重人类尊严，未经许可不得营利，禁止有害用途。

更多信息：[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [HL3 (base)](https://firstdonoharm.dev/version/3/0/)

必须明确注明作者 Víctor Estrada Díaz，并保留作品出处、声明及许可证。

此条件适用于明确标识的新授权，不撤销已授予的权利，也不更改第三方许可证。

LicenseRef-VED-HL3-NC-1.0
https://estradad.es/licencia.php?idioma=es
TXT,

    'de' => <<<'TXT'
# Duale Lizenz

- **Text (CC BY-NC-SA 4.0)** : Teilen, anpassen, nicht kommerziell, Namensnennung, Weitergabe unter gleichen Bedingungen.
- **Code: HL3 mit zusätzlicher nichtkommerzieller Bedingung (VED-HL3-NC 1.0). Kommerzielle Verwertung erfordert die vorherige ausdrückliche schriftliche Genehmigung von Víctor Estrada Díaz. Dies ist nicht die Standard-HL3.**

**Ethische Grundsätze** : Achtung der Menschenwürde, keine gewinnbringende Nutzung ohne Genehmigung, Verbot schädlicher Nutzungen.

Mehr Info: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [HL3 (base)](https://firstdonoharm.dev/version/3/0/)

Víctor Estrada Díaz ausdrücklich als Urheber nennen und Werkverweise, Hinweise und Lizenzen erhalten.

Die Bedingung gilt für neu gekennzeichnete Rechtseinräumungen. Frühere Rechte und Lizenzen Dritter bleiben unberührt.

LicenseRef-VED-HL3-NC-1.0
https://estradad.es/licencia.php?idioma=es
TXT,

    'it' => <<<'TXT'
# Licenza Doppia

- **Testo (CC BY-NC-SA 4.0)** : Condividere, adattare, non commerciale, attribuzione, condividi allo stesso modo.
- **Codice: HL3 con condizione aggiuntiva non commerciale (VED-HL3-NC 1.0). Lo sfruttamento commerciale richiede la preventiva autorizzazione espressa e scritta di Víctor Estrada Díaz. Non è HL3 standard.**

**Principi etici** : Rispetto della dignità umana, nessun uso lucrativo senza autorizzazione, divieto di usi dannosi.

Maggiori info: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [HL3 (base)](https://firstdonoharm.dev/version/3/0/)

Riconoscere espressamente la paternità di Víctor Estrada Díaz e conservare riferimenti, avvisi e licenze.

La condizione riguarda nuove concessioni identificate; non revoca diritti già concessi e non modifica licenze di terzi.

LicenseRef-VED-HL3-NC-1.0
https://estradad.es/licencia.php?idioma=es
TXT,

    'ar' => <<<'TXT'
# رخصة مزدوجة

- **النص (CC BY-NC-SA 4.0)** : مشاركة، تعديل، غير تجاري، نسب، مشاركة بالمثل.
- **الكود: HL3 مع شرط إضافي للاستخدام غير التجاري (VED-HL3-NC 1.0). يتطلب الاستغلال التجاري إذناً مسبقاً وصريحاً وخطياً من Víctor Estrada Díaz. هذا ليس ترخيص HL3 القياسي.**

**المبادئ الأخلاقية** : احترام الكرامة الإنسانية، عدم الاستخدام الربحي دون إذن، حظر الاستخدامات الضارة.

مزيد من المعلومات: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [HL3 (base)](https://firstdonoharm.dev/version/3/0/)

يجب نسب العمل صراحةً إلى Víctor Estrada Díaz والإبقاء على المرجع والإشعارات والتراخيص.

ينطبق الشرط على المنح الجديدة المحددة ولا يلغي حقوقاً ممنوحة سابقاً أو يغير تراخيص الغير.

LicenseRef-VED-HL3-NC-1.0
https://estradad.es/licencia.php?idioma=es
TXT,

    'ja' => <<<'TXT'
# デュアルライセンス

- **テキスト (CC BY-NC-SA 4.0)** : 共有、適応、非営利、表示、継承。
- **コード：HL3 に非商用の追加条件を付した VED-HL3-NC 1.0。商業利用には Víctor Estrada Díaz による事前の明示的な書面による許可が必要です。標準の HL3 ではありません。**

**倫理的原則** : 人間の尊厳の尊重、許可なく営利目的で使用しないこと、有害な使用の禁止。

詳細情報: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [HL3 (base)](https://firstdonoharm.dev/version/3/0/)

著作者 Víctor Estrada Díaz を明記し、作品への参照、通知、ライセンスを保持してください。

この条件は明示された新規許諾に適用され、既に付与された権利を取り消さず、第三者のライセンスも変更しません。

LicenseRef-VED-HL3-NC-1.0
https://estradad.es/licencia.php?idioma=es
TXT,

    'pt' => <<<'TXT'
# Licença Dupla

- **Texto (CC BY-NC-SA 4.0)** : Compartilhar, adaptar, não comercial, atribuição, partilha igual.
- **Código: HL3 com condição adicional não comercial (VED-HL3-NC 1.0). A exploração comercial exige autorização prévia, expressa e por escrito de Víctor Estrada Díaz. Não é HL3 padrão.**

**Princípios éticos** : Respeito pela dignidade humana, não utilização lucrativa sem autorização, proibição de usos nocivos.

Mais info: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [HL3 (base)](https://firstdonoharm.dev/version/3/0/)

Reconhecer expressamente a autoria de Víctor Estrada Díaz e conservar referências, avisos e licenças.

A condição rege novas concessões identificadas; não revoga direitos anteriormente concedidos nem altera licenças de terceiros.

LicenseRef-VED-HL3-NC-1.0
https://estradad.es/licencia.php?idioma=es
TXT,

    'el' => <<<'TXT'
# Διπλή Άδεια

- **Κείμενο (CC BY-NC-SA 4.0)** : Κοινοποίηση, προσαρμογή, μη εμπορική, αναφορά, παρόμοια διανομή.
- **Κώδικας: HL3 με πρόσθετο όρο μη εμπορικής χρήσης (VED-HL3-NC 1.0). Η εμπορική εκμετάλλευση απαιτεί προηγούμενη, ρητή και γραπτή άδεια του Víctor Estrada Díaz. Δεν είναι η τυπική HL3.**

**Ηθικές αρχές** : Σεβασμός της ανθρώπινης αξιοπρέπειας, μη κερδοσκοπική χρήση χωρίς άδεια, απαγόρευση επιβλαβών χρήσεων.

Περισσότερα: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [HL3 (base)](https://firstdonoharm.dev/version/3/0/)

Να αναγνωρίζεται ρητά η πατρότητα του Víctor Estrada Díaz και να διατηρούνται οι αναφορές, οι ειδοποιήσεις και οι άδειες.

Ο όρος αφορά νέες προσδιορισμένες παραχωρήσεις· δεν ανακαλεί προηγούμενα δικαιώματα ούτε αλλάζει άδειες τρίτων.

LicenseRef-VED-HL3-NC-1.0
https://estradad.es/licencia.php?idioma=es
TXT
];

$contenido = $licencias[$idioma] ?? $licencias['es'];

// La salida Markdown se solicita con formato=md.
$formato_recibido = $_GET['formato'] ?? 'html';
$formato = is_string($formato_recibido)
    ? strtolower(trim($formato_recibido))
    : 'html';

if ($formato === 'md') {
    header('Content-Type: text/markdown; charset=UTF-8');
    header('Content-Disposition: inline; filename="licencia-' . $idioma . '.md"');
    header('X-Content-Type-Options: nosniff');
    echo $contenido;
    exit;
}

$titulos = [
    'es' => 'Licencia Dual – Ética y Uso',
    'en' => 'Dual License – Ethics and Use',
    'fr' => 'Licence Duale – Éthique et Utilisation',
    'zh' => '双重许可证 – 伦理与使用',
    'de' => 'Duale Lizenz – Ethik und Nutzung',
    'it' => 'Licenza Doppia – Etica e Utilizzo',
    'ar' => 'رخصة مزدوجة – الأخلاق والاستخدام',
    'ja' => 'デュアルライセンス – 倫理と使用',
    'pt' => 'Licença Dupla – Ética e Uso',
    'el' => 'Διπλή Άδεια – Ηθική και Χρήση'
];

$titulo = $titulos[$idioma] ?? $titulos['es'];
$direccion = $idioma === 'ar' ? 'rtl' : 'ltr';
?>
<!DOCTYPE html>
<html lang="<?= htmlspecialchars($idioma, ENT_QUOTES, 'UTF-8') ?>" dir="<?= $direccion ?>">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title><?= htmlspecialchars($titulo, ENT_QUOTES, 'UTF-8') ?></title>
    <style>
        * { box-sizing: border-box; }

        body {
            font-family: system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif;
            max-width: 800px;
            margin: 2rem auto;
            padding: 0 1.5rem;
            background: #fafafa;
            color: #1a1a1a;
            line-height: 1.6;
        }

        h1 {
            border-bottom: 3px solid #005a9c;
            padding-bottom: 0.5rem;
        }

        .licencia {
            background: #ffffff;
            padding: 1.5rem 2rem;
            border-left: 5px solid #005a9c;
            border-radius: 6px;
            white-space: pre-wrap;
            font-family: inherit;
            font-size: 1rem;
            margin: 1.5rem 0;
        }

        [dir="rtl"] .licencia {
            border-left: 0;
            border-right: 5px solid #005a9c;
        }

        .lang-switcher {
            margin-top: 2rem;
            padding-top: 1rem;
            border-top: 1px solid #ddd;
            display: flex;
            flex-wrap: wrap;
            gap: 0.2rem 0.5rem;
            font-size: 0.9rem;
        }

        .lang-switcher a {
            color: #005a9c;
            text-decoration: none;
            padding: 0.1rem 0.4rem;
        }

        .lang-switcher a:hover { text-decoration: underline; }

        .lang-switcher .actual {
            font-weight: bold;
            background: #d0e0f0;
            border-radius: 4px;
            padding: 0.1rem 0.6rem;
        }

        .footer {
            margin-top: 3rem;
            padding-top: 1rem;
            border-top: 1px solid #ddd;
            font-size: 0.8rem;
            text-align: center;
            color: #777;
        }

        .footer a { color: #005a9c; }
    </style>
</head>
<body>
    <h1><?= htmlspecialchars($titulo, ENT_QUOTES, 'UTF-8') ?></h1>

    <div class="licencia"><?= htmlspecialchars($contenido, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8') ?></div>

    <div class="lang-switcher">
        <span style="font-weight: 600;">Idioma / Language:</span>
        <?php foreach ($idiomas_disponibles as $lang): ?>
            <?php if ($lang === $idioma): ?>
                <span class="actual"><?= strtoupper($lang) ?></span>
            <?php else: ?>
                <a href="?idioma=<?= urlencode($lang) ?>"><?= strtoupper($lang) ?></a>
            <?php endif; ?>
        <?php endforeach; ?>
    </div>

    <div class="footer">
        <a href="https://estradad.es">https://estradad.es</a> ·
        ORCID: 0000-0001-9942-1021<br>
        <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="noopener noreferrer">CC BY-NC-SA 4.0</a> ·
        <a href="https://firstdonoharm.dev/version/3/0/" target="_blank" rel="noopener noreferrer">HL3 + NC (VED)</a>
    </div>
</body>
</html>
