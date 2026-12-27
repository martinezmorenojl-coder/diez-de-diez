#!/usr/bin/env python3
"""Pone en las páginas el nombre de la serie, el sonido de los juegos y, en la portada, el enlace a la principal y cuántas listas tiene cada juego.

publicar.py lo aplica solo al regenerar la web. El sonido está en docs/sonido.js.
Uso directo, sobre la web ya generada (se puede repetir): python3 serie.py CARPETA_DEL_REPO
"""
import pathlib, re, subprocess, sys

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


# La portada que reúne todos los juegos, y su nombre en cada idioma. Solo está en español e inglés: el enlace le pasa el idioma si es uno de los dos.
PRINCIPAL = '../'
INICIO = {'es': 'Juegos del día', 'nl': 'Spellen van de dag', 'de': 'Spiele des Tages', 'it': 'Giochi del giorno', 'el': 'Παιχνίδια της ημέρας',
          'sv': 'Dagens spel', 'en': 'Games of the day', 'da': 'Dagens spil', 'bg': 'Игри на деня'}


def cambia(s, viejo, nuevo):
    if s.count(viejo) != 1:
        raise SystemExit(f'No encuentro una sola vez «{viejo}» en la portada')
    return s.replace(viejo, nuevo)


def inicio(s, url=PRINCIPAL, extra=''):
    """Enlace de la portada de Pleno al diez a la portada principal."""
    if 'id="inicio"' in s:
        return s
    s = cambia(s, '</style>', '.ini{display:inline-flex;align-items:center;gap:8px;min-height:44px;margin-bottom:-12px;justify-self:start;color:var(--ink);font-weight:700;text-underline-offset:4px}'
               '.ini::before{content:"";width:9px;height:9px;margin-left:3px;border:solid;border-width:0 0 3px 3px;transform:rotate(45deg)}\n</style>')
    s = cambia(s, '<header class="top">', f'<a class="ini" id="inicio" href="{url}"{extra} data-i="ini">{INICIO["es"]}</a>\n<header class="top">')
    for lang, texto in INICIO.items():
        s, n = re.subn(rf"^{lang}:\{{(?=day:)", lambda m: f"{m[0]}ini:'{texto}',", s, flags=re.M)
        if n != 1:
            raise SystemExit(f'No encuentro los textos en «{lang}» de la portada')
    return cambia(s, "\n $('lang').value=LG;", "\n $('inicio').href=$('inicio').href.replace(/#.*|$/,LG==='es'||LG==='en'?'#idioma-'+LG:'');\n $('lang').value=LG;")


def listas(s):
    """Cuántas listas muestra un juego: ejecuta sus datos con Node, porque muchas se generan y otras se ocultan (/*OCULTAS*/)."""
    i = s.index('const LISTS=')
    i = s.index('{', s.rindex('<script', 0, i)) + 1
    datos = s[i:s.index('\nconst dailyList=', i)]
    js = 'const location={hash:""},localStorage={getItem:()=>null,setItem(){}};\n' + datos + '\nconsole.log("listas:"+LISTS.length);'
    r = subprocess.run(['node', '-'], input=js, capture_output=True, text=True, encoding='utf-8')
    n = re.search(r'^listas:(\d+)$', r.stdout, re.M)
    if r.returncode or not n:
        raise SystemExit(f'No puedo contar las listas de un juego: {r.stderr[-500:]}')
    return int(n[1])


def cuenta(s, juegos):
    """Pone en cada tarjeta de la portada el número de listas que muestra su juego. juegos: {carpeta: página}."""
    s, n = re.subn(r",c:\d+,u:'\./([^/']+)/'", lambda m: f",c:{listas(juegos[m[1]])},u:'./{m[1]}/'", s)
    if n != len(juegos):
        raise SystemExit(f'La portada tiene {n} tarjetas y hay {len(juegos)} juegos')
    return s


def aplicar(s, ruta):
    s = nombre(s)
    return sonido(s) if ruta else inicio(s)


if __name__ == '__main__':
    docs = pathlib.Path(sys.argv[1]) / 'docs'
    portada, juegos = docs / 'index.html', {}
    for f in sorted(docs.glob('*/index.html')):
        juegos[f.parent.name] = aplicar(f.read_bytes().decode(), f.parent.name + '/')
        f.write_bytes(juegos[f.parent.name].encode())
    portada.write_bytes(cuenta(aplicar(portada.read_bytes().decode(), ''), juegos).encode())
