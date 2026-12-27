# Pleno al diez

Juegos de listas de fútbol y baloncesto: adivina los diez nombres de cada lista con solo tres fallos.

**Jugar:** https://martinezmorenojl-coder.github.io/diez-de-diez/

## Cómo está organizado

- `docs/`: la web que publica GitHub Pages. `docs/index.html` es la portada y cada juego tiene su carpeta (`espana/`, `inglaterra/`, `acb/`, `nba/`...).
- `publicar.py`: genera `docs/` a partir de los juegos originales. No conviene editar `docs/` a mano, porque la siguiente publicación lo sobrescribe.
- `serie.py`: pone el nombre de la serie, el sonido (`docs/sonido.js`) y el enlace de la portada a la [portada principal](https://martinezmorenojl-coder.github.io/), y cuenta las listas que muestra cada juego para su tarjeta (necesita Node). Lo llama `publicar.py`.
- `seo.py`: título, descripción y texto de la imagen al compartir de cada página. `imagenes.py` crea esas imágenes.

Las listas se actualizan una vez al mes.
