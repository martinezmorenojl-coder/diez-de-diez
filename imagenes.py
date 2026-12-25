#!/usr/bin/env python3
"""Crea web/compartir/<página>.png (1200x630), la imagen que sale al compartir cada enlace.

Uso: python3 imagenes.py [página...]   (sin nombres, todas). Solo hace falta si cambian seo.py, los colores o hay juego nuevo.
Necesita Chromium (variable CHROMIUM o /opt/pw-browsers/chromium).
"""
import html, os, pathlib, subprocess, sys, tempfile

AQUI = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(AQUI), str(AQUI.parent / 'portada')]
sys.dont_write_bytecode = True
from publicar import JUEGOS, imagen
from seo import SEO
from tema import KIT

FONDO = {  # fondo y texto, los mismos que KIT en portada/index.html
    'la-decena': ('#8f0b1c', '#fff'), 'diez-inglaterra': ('#9fb4e8', '#1c0c30'), 'diez-usa': ('#f3a7ae', '#1c0c30'),
    'diez-nl': ('#2b4aa8', '#fff'), 'diez-de-diez-alemania': ('#e8b400', '#1c0c30'), 'diez-italia': ('#8ed1a8', '#1c0c30'),
    'diez-grecia': ('#7cc0f5', '#1c0c30'), 'diez-suecia': ('#12457e', '#fff'), 'diez-dinamarca': ('#f4d9b8', '#1c0c30'), 'diez-bulgaria': ('#b9e3c6', '#1c0c30'), 'diez-acb': ('#ffd0a6', '#1c0c30'),
    'diez-nba': ('#f3a7ae', '#1c0c30'), 'diez-feb': ('#ffc83d', '#1c0c30'), 'diez-nfl': ('#8fd6a4', '#1c0c30'),
    'diez-tenis': ('#1d6fb8', '#fff'), 'diez-f1': ('#ffb199', '#1c0c30'),
    'diez-ciclismo': ('#ffe04a', '#1c0c30'),
}
CSS = """
@font-face{font-family:Rubik;src:url(%(f)s/Rubik.ttf);font-weight:300 900}
@font-face{font-family:Commissioner;src:url(%(f)s/Commissioner.ttf);font-weight:100 900}
*{margin:0;box-sizing:border-box}
body{width:1200px;height:630px;overflow:hidden;position:relative;font-family:Rubik,Commissioner,sans-serif}
.t{position:absolute;left:72px;top:0;height:630px;width:600px;display:flex;flex-direction:column;justify-content:center;gap:28px}
h1{font-size:108px;line-height:1;font-weight:900;letter-spacing:-.03em}
p{font-size:44px;line-height:1.18;font-weight:500;text-wrap:balance}
svg{position:absolute;display:block}
svg text{font:900 42px Rubik;text-anchor:middle}
"""


def camiseta(carpeta, estilo):
    forma, c, m, n = KIT[carpeta]
    return (f'<svg viewBox="0 0 120 108" style="{estilo}">{forma.format(c=c, m=m)}'
            f'<text x="60" y="78" fill="{n}">10</text></svg>')


def pagina(ruta):
    carpeta = next((c for c, (d, _) in JUEGOS.items() if d + '/' == ruta), None)
    if carpeta:
        fondo, tinta = FONDO[carpeta]
        dibujo = camiseta(carpeta, 'width:520px;right:36px;top:90px;transform:rotate(-8deg)')
    else:
        fondo, tinta = '#ffd84d', '#27113f'
        nueve = ['la-decena', 'diez-inglaterra', 'diez-italia', 'diez-nba', 'diez-nl', 'diez-acb', 'diez-grecia', 'diez-usa', 'diez-suecia']
        dibujo = ''.join(camiseta(c, f'width:166px;left:{672 + i % 3 * 172}px;top:{60 + i // 3 * 172}px;transform:rotate(-8deg)')
                         for i, c in enumerate(nueve))
    nombre, frase = (html.escape(x) for x in SEO[ruta]['imagen'])
    css = CSS % {'f': (AQUI / 'fuentes').as_uri()}
    return (f'<!DOCTYPE html><meta charset="utf-8"><style>{css}body{{background:{fondo};color:{tinta}}}</style>'
            f'<div class="t"><h1>{nombre}</h1><p>{frase}</p></div>{dibujo}')


def main():
    pedidas = sys.argv[1:]
    (AQUI / 'compartir').mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for ruta in SEO:
            nombre = imagen(ruta)
            if pedidas and nombre[:-4] not in pedidas:
                continue
            f = pathlib.Path(tmp) / 'p.html'
            f.write_text(pagina(ruta), encoding='utf-8')
            subprocess.run([os.environ.get('CHROMIUM', '/opt/pw-browsers/chromium'), '--headless', '--no-sandbox', '--hide-scrollbars',
                            '--allow-file-access-from-files', '--window-size=1200,630', '--virtual-time-budget=3000',
                            f'--screenshot={AQUI / "compartir" / nombre}', f.as_uri()], check=True, stderr=subprocess.DEVNULL)
            print(nombre)


if __name__ == '__main__':
    main()
