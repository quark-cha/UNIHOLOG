import latex2mathml.converter

ejemplos = [
    r"E=mc^2",
    r"\frac{a}{b}",
    r"\sqrt{x}",
    r"\alpha+\beta=\gamma",
    r"\sum_{i=1}^{n} x_i",
    r"\int_0^\infty e^{-x}\,dx",
]

for e in ejemplos:
    print("="*60)
    print(e)
    print()
    print(latex2mathml.converter.convert(e))