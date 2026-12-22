#!/usr/bin/env python3
"""Genera la web (docs/) a partir de la portada y los juegos.

Uso: python3 publicar.py CARPETA_ORIGEN CARPETA_DEL_REPO [URL_PUBLICA]
CARPETA_ORIGEN contiene portada/, la-decena/, diez-nl/... Para un juego nuevo, añadir una línea a JUEGOS.
"""
import html, pathlib, re, sys

PORTADA = 'C9AZjPv1ZwHMsuTq9pVR1B'
JUEGOS = {  # carpeta de origen: (dirección en la web, id del artifact en la portada)
    'la-decena': ('espana', 'UBc1zqwccMsYzBamukS4nK'),
    'diez-inglaterra': ('inglaterra', 'VKq3QopDb2KVhsebX3ca4J'),
    'diez-usa': ('estados-unidos', 'AePAifWEHncz5ZD3VscHgz'),
    'diez-nl': ('paises-bajos', 'Bz7YqEZgrBJAizPqiQKpwL'),
    'diez-de-diez-alemania': ('alemania', 'UgfMxnaEnDJMBqzUd2Lnuu'),
    'diez-italia': ('italia', '6x9cb7Qrabo4tT4dhvy1Ld'),
    'diez-grecia': ('grecia', '68sX89nXKhunroZKTR8u1j'),
    'diez-suecia': ('suecia', 'B9Thcz22783CxtJ3j3aTdr'),
    'diez-acb': ('acb', 'AgujpFUKUFhoq4S1X5V1H2'),
    'diez-nba': ('nba', 'TjyHBfyY2rt8rsq3fovusL'),
    'diez-feb': ('primera-feb', '95Ke9ZxxPejrQj9pd7DtnM'),
}
ICONO = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><rect width="120" height="120" rx="28" fill="#27113f"/>'
         '<g transform="translate(12 16) scale(.8)"><path d="M38 6 14 18 2 46 22 56 30 46V104H90V46L98 56 118 46 106 18 82 6Q60 24 38 6Z" fill="#ffd84d"/>'
         '<text x="60" y="80" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="42" text-anchor="middle" fill="#27113f">10</text></g></svg>\n')


def convertir(s, raiz, ruta, url):
    s = s.replace(f'https://claude.ai/artifact/{PORTADA}', raiz)
    for destino, art in JUEGOS.values():
        s = s.replace(f'https://claude.ai/artifact/{art}', f'{raiz}{destino}/')
    # En una web propia se navega en la misma pestaña.
    s = s.replace(' target="_blank" rel="noopener"', '')
    titulo = re.search(r'<title>(.*?)</title>', s).group(1)
    m = re.search(r'<meta name="claude:search" content="([^"]*)">', s)
    desc = html.unescape(m.group(1))
    if len(desc) > 160:
        desc = desc[:157].rsplit(' ', 1)[0] + '…'
    d = html.escape(desc)
    cab = [f'<meta name="description" content="{d}">', f'<link rel="icon" href="{raiz}icono.svg" type="image/svg+xml">',
           '<meta property="og:type" content="website">', f'<meta property="og:title" content="{titulo}">',
           f'<meta property="og:description" content="{d}">']
    if url:
        cab += [f'<link rel="canonical" href="{url}{ruta}">', f'<meta property="og:url" content="{url}{ruta}">']
    s = s.replace(m.group(0), '\n'.join(cab))
    if 'claude.ai' in s:
        raise SystemExit(f'Queda un enlace a claude.ai en «{ruta or "portada"}»: ¿falta un juego en JUEGOS?')
    return s


def main():
    origen, docs = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]) / 'docs'
    url = sys.argv[3].rstrip('/') + '/' if len(sys.argv) > 3 else ''
    paginas = [('portada', '', './')] + [(c, d + '/', '../') for c, (d, _) in JUEGOS.items()]
    listas = [(ruta, convertir((origen / c / 'index.html').read_text(encoding='utf-8'), raiz, ruta, url))
              for c, ruta, raiz in paginas]
    for ruta, s in listas:
        (docs / ruta).mkdir(parents=True, exist_ok=True)
        (docs / ruta / 'index.html').write_text(s, encoding='utf-8')
    (docs / 'icono.svg').write_text(ICONO, encoding='utf-8')
    (docs / '.nojekyll').write_text('')
    if url:
        (docs / 'sitemap.xml').write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + ''.join(f'<url><loc>{url}{r}</loc></url>\n' for r, _ in listas) + '</urlset>\n', encoding='utf-8')
    print(f'{len(listas)} páginas en {docs}')


if __name__ == '__main__':
    main()
