#!/usr/bin/env python3
"""Pone en las páginas el nombre de la serie y el sonido de los juegos.

publicar.py lo aplica solo al regenerar la web. El sonido está en docs/sonido.js.
Uso directo, sobre la web ya generada (se puede repetir): python3 serie.py CARPETA_DEL_REPO
"""
import pathlib, sys

# Los demás idiomas conservan su nombre (Tien van Tien, Zehn von Zehn…)
NOMBRES = {'Diez de Diez': 'Pleno al diez', 'Ten out of Ten': 'Perfect Ten'}


def nombre(s):
    for viejo, nuevo in NOMBRES.items():
        s = s.replace(viejo, nuevo)
    return s


def sonido(s):
    """Efectos de sonido y botón para silenciarlos en un juego de listas."""
    if 'sonido.js' in s:
        return s
    i = s.index('</style>', s.index('id="tema"'))
    s = s[:i] + 'nav .son{flex:none!important;width:52px;padding:0!important}\n' + s[i:]
    j = s.rindex('</body>')
    return s[:j] + '<script src="../sonido.js"></script>\n' + s[j:]


def aplicar(s, ruta):
    s = nombre(s)
    return sonido(s) if ruta else s


if __name__ == '__main__':
    docs = pathlib.Path(sys.argv[1]) / 'docs'
    for f in [docs / 'index.html', *sorted(docs.glob('*/index.html'))]:
        ruta = '' if f.parent == docs else f.parent.name + '/'
        f.write_bytes(aplicar(f.read_bytes().decode(), ruta).encode())
