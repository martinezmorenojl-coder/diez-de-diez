"""Textos para buscadores y redes de cada página de la web (los usa publicar.py; los artifacts no cambian).

Clave: dirección en la web ('' es la portada). Cada página, en el idioma de su juego.
Título: hasta unos 60 caracteres. Descripción: hasta 160. No poner números que cambien cada mes (cuántas listas hay).
imagen: (nombre grande, frase) de la imagen al compartir; si cambia, ejecutar imagenes.py.
"""
SEO = {
    '': dict(locale='es_ES', titulo='Diez de Diez: juegos de fútbol y baloncesto tipo top 10',
             desc='Adivina los diez nombres de cada lista con solo tres fallos. Quiz diario y gratis de LaLiga, Premier, Serie A, Bundesliga, MLS, Liga ACB, NBA y más.',
             imagen=('Diez de Diez', 'Adivina los diez nombres de cada lista')),
    'espana/': dict(locale='es_ES', titulo='Quiz de fútbol español: adivina el top 10 | Diez de Diez',
                    desc='¿Sabes los diez máximos goleadores de LaLiga? ¿Y los de tu club? Adivina la lista completa con solo tres fallos. Reto diario de fútbol español, gratis.',
                    imagen=('Diez de Diez', 'Adivina el top 10 del fútbol español')),
    'inglaterra/': dict(locale='en_GB', titulo='Premier League Quiz: Guess the Top 10 | Ten out of Ten',
                        desc="Can you name the Premier League's all-time top scorers? Guess every answer on the list with only three misses. Free daily English football quiz.",
                        imagen=('Ten out of Ten', 'Guess the top 10 of English football')),
    'estados-unidos/': dict(locale='en_US', titulo='MLS & USMNT Quiz: Guess the Top 10 | Ten out of Ten',
                            desc="Can you name MLS's all-time top scorers or the most capped USMNT players? Guess the full list with only three misses. Free daily soccer quiz.",
                            imagen=('Ten out of Ten', 'Guess the top 10 of American soccer')),
    'paises-bajos/': dict(locale='nl_NL', titulo='Voetbalquiz Eredivisie: raad de top 10 | Tien van Tien',
                          desc='Ken jij de tien topscorers van de Eredivisie, Oranje of jouw club? Raad de hele lijst met maar drie fouten. Elke dag een gratis voetbalquiz.',
                          imagen=('Tien van Tien', 'Raad de top 10 van het Nederlandse voetbal')),
    'alemania/': dict(locale='de_DE', titulo='Bundesliga-Quiz: Errate die Top 10 | Zehn von Zehn',
                      desc='Kennst du die zehn besten Torschützen der Bundesliga oder deines Vereins? Errate die ganze Liste mit nur drei Fehlern. Täglich ein kostenloses Fußball-Quiz.',
                      imagen=('Zehn von Zehn', 'Errate die Top 10 des deutschen Fußballs')),
    'italia/': dict(locale='it_IT', titulo='Quiz calcio Serie A: indovina la top 10 | Dieci su Dieci',
                    desc='Conosci i migliori marcatori della Serie A o del tuo club? Indovina la lista completa con solo tre errori. Ogni giorno un quiz gratis sul calcio italiano.',
                    imagen=('Dieci su Dieci', 'Indovina la top 10 del calcio italiano')),
    'grecia/': dict(locale='el_GR', titulo='Κουίζ ποδοσφαίρου Super League: βρες το top 10 | Δέκα στα Δέκα',
                    desc='Ξέρεις τους πρώτους σκόρερ του ελληνικού πρωταθλήματος; Βρες ολόκληρη τη λίστα με μόνο τρία λάθη. Δωρεάν καθημερινό κουίζ ελληνικού ποδοσφαίρου.',
                    imagen=('Δέκα στα Δέκα', 'Βρες το top 10 του ελληνικού ποδοσφαίρου')),
    'suecia/': dict(locale='sv_SE', titulo='Fotbollsquiz Allsvenskan: gissa topp 10 | Tio av Tio',
                    desc='Kan du Allsvenskans främsta målskyttar eller spelarna med flest landskamper? Gissa hela listan med bara tre fel. Gratis fotbollsquiz varje dag.',
                    imagen=('Tio av Tio', 'Gissa topp 10 i svensk fotboll')),
    'dinamarca/': dict(locale='da_DK', titulo='Fodboldquiz Superliga: gæt top 10 | Ti ud af Ti',
                       desc='Kender du Superligaens mest scorende spillere eller dem med flest landskampe? Gæt hele listen med kun tre fejl. Gratis fodboldquiz hver dag.',
                       imagen=('Ti ud af Ti', 'Gæt top 10 i dansk fodbold')),
    'acb/': dict(locale='es_ES', titulo='Quiz de la Liga ACB: adivina el top 10 | Diez de Diez',
                 desc='¿Sabes los máximos anotadores de la Liga ACB? Adivina la lista completa con solo tres fallos. Reto diario de ACB, Copa del Rey, Euroliga y selección.',
                 imagen=('Diez de Diez', 'Adivina el top 10 de la Liga ACB')),
    'nba/': dict(locale='es_ES', titulo='Quiz de la NBA en español: adivina el top 10 | Diez de Diez',
                 desc='¿Sabes los máximos anotadores de la historia de la NBA? Adivina la lista completa con solo tres fallos. Reto diario de récords, campeones, MVP y draft.',
                 imagen=('Diez de Diez', 'Adivina el top 10 de la NBA')),
    'nfl/': dict(locale='en_US', titulo='NFL Quiz: Guess the Top 10 | Ten out of Ten',
                 desc="Can you name the NFL's all-time passing leaders or every Super Bowl MVP? Guess the full list with only three misses. Free daily football trivia quiz.",
                 imagen=('Ten out of Ten', 'Guess the top 10 of the NFL')),
    'primera-feb/': dict(locale='es_ES', titulo='Quiz de Primera FEB y LEB Oro: adivina el top 10 | Diez de Diez',
                         desc='¿Sabes los campeones de la LEB, los MVP y los máximos anotadores? Adivina la lista completa con solo tres fallos. Reto diario de Primera FEB y LEB Oro.',
                         imagen=('Diez de Diez', 'Adivina el top 10 de Primera FEB y LEB Oro')),
    'tenis/': dict(locale='es_ES', titulo='Quiz de tenis: adivina el top 10 | Diez de Diez',
                   desc='¿Sabes quién ha ganado Roland Garros desde 2000? Adivina la lista completa con solo tres fallos. Reto diario de Grand Slam, ATP, WTA y Copa Davis, gratis.',
                   imagen=('Diez de Diez', 'Adivina el top 10 del tenis')),
    'formula-1/': dict(locale='es_ES', titulo='Quiz de Fórmula 1: adivina el top 10 | Diez de Diez',
                       desc='¿Sabes los pilotos con más victorias en la F1? Adivina la lista completa con solo tres fallos. Reto diario de campeones, circuitos y escuderías, gratis.',
                       imagen=('Diez de Diez', 'Adivina el top 10 de la Fórmula 1')),
}
# La portada cambia de idioma sola y pone el título con JavaScript: el de cada idioma.
TITULOS_PORTADA = {
    'es': SEO['']['titulo'],
    'nl': 'Tien van Tien: top 10-quiz over voetbal en basketbal',
    'de': 'Zehn von Zehn: Top-10-Quiz zu Fußball und Basketball',
    'it': 'Dieci su Dieci: quiz top 10 di calcio e pallacanestro',
    'el': 'Δέκα στα Δέκα: κουίζ top 10 για ποδόσφαιρο και μπάσκετ',
    'sv': 'Tio av Tio: topp 10-quiz om fotboll och basket',
    'da': 'Ti ud af Ti: top 10-quiz om fodbold og basketball',
    'en': 'Ten out of Ten: Top 10 Football and Basketball Quizzes',
}
# Etiqueta de Google Search Console, en la portada. No quitarla: Google la vuelve a comprobar y se perdería el acceso.
GOOGLE = 'DnwsxbB1tURNXV9E_gzMguYC7Hreyb__vILLlic-XXk'
