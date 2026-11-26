#!/usr/bin/env python3
"""El CONTENIDO de la portada: los hallazgos y los pies de la galeria.

Va aparte de make_web.py a proposito. make_web.py es el generador -la
plantilla, la maquetacion, el HTML- y no cambia de un juego al siguiente; esto
es lo unico que hay que reescribir entero en cada cartucho. Teniendolo separado
no hay que ir buscando los textos del juego anterior dentro del generador, que
es justo como se han colado los nombres equivocados otras veces.

Cada hallazgo es (titulo, html) y cada entrada de galeria
(fichero, pie en castellano, pie en ingles).

Todas las cifras de aqui estan medidas sobre este cartucho, con las
herramientas de tools/, y no copiadas de ningun otro proyecto.
"""


GALERIA = [
    ("rotulo.png",
     "La pantalla del titulo, montada paso a paso como la monta el cartucho: "
     "la fuente, el cartel de la presentacion debajo, el rotulo descomprimido "
     "en los tres bancos de patrones y sus casillas escritas una a una. "
     "Cotejada contra la VRAM de openMSX: <b>cero</b> bytes distintos en "
     "color, patrones, patrones de sprite <b>y en las 768 casillas de la "
     "tabla de nombres</b>.",
     "The title screen, built step by step the way the cartridge builds it: "
     "the font, the intro sign underneath, the lettering decompressed into all "
     "three pattern banks and its tiles written one by one. Checked against "
     "openMSX's VRAM: <b>zero</b> bytes different in colour, patterns, sprite "
     "patterns <b>and across all 768 tiles of the name table</b>."),

    ("mapa-nivel-01.png",
     "El nivel 1 entero: sus cuatro salas de 32x20 casillas, descomprimidas "
     "desde los ochenta bytes del mapa, con todo lo que el cartucho planta "
     "encima puesto donde lo planta -las jaulas, la puerta de entrada, las "
     "puertas de calavera, las estalactitas, las calaveras, las goteras y el "
     "objeto escondido-. Las salas van pegadas, sin rotulo, y las jaulas "
     "abiertas ensenando lo que guardan, con sus candados puestos.",
     "The whole of level 1: its four 32x20 tile rooms, decompressed from the "
     "eighty bytes of the map, with everything the cartridge puts on top "
     "placed exactly where it puts it - the cages, the way in, the skull "
     "doors, the stalactites, the skulls, the drips and the hidden item. The "
     "rooms are drawn touching, with no caption, and the cages open, showing "
     "what they hold, with their padlocks on."),

    ("objetos.png",
     "Los veintitres objetos del inventario, cada uno con el nivel en el que "
     "aparece debajo. El icono no se guarda como imagen: la tabla de "
     "<code>0x6F68</code> da UNA casilla por objeto y el juego coge esa y las "
     "tres de detras para montar un 2x2 en la fila de abajo. Los niveles 6 y "
     "15 no salen en la lista: son los dos sin objeto.",
     "The twenty-three inventory items, each with the level it appears in "
     "underneath. The icon is not stored as a picture: the table at "
     "<code>0x6F68</code> gives ONE tile per item and the game takes that one "
     "and the next three to build a 2x2 on the bottom row. Levels 6 and 15 do "
     "not show up in the list: they are the two with no item."),

    ("jugador.png",
     "Las dieciseis posturas del jugador, compuestas y en color. Un sprite del "
     "MSX1 no lleva color dentro -va en su atributo-, asi que cada postura son "
     "varios sprites de 16x16 superpuestos, cada uno con el suyo. La fila de "
     "abajo son los mismos espejados, y esos veintidos patrones no estan en la "
     "ROM: los fabrica el cartucho al arrancar.",
     "The player's sixteen poses, composed and in colour. An MSX1 sprite "
     "carries no colour of its own - that lives in its attribute - so each "
     "pose is several overlapping 16x16 sprites, each with its own. The bottom "
     "row is the same mirrored, and those twenty-two patterns are not in the "
     "ROM at all: the cartridge manufactures them at boot."),

    ("bichos.png",
     "Los patrones de sprite de un solo cuadrado, en los seis colores que usa "
     "el juego. El color no esta en el dibujo: sale del atributo, y por eso el "
     "mismo patron aparece seis veces. Los murcielagos, las calaveras y el "
     "bicho de patas salen de aqui.",
     "The single-square sprite patterns, in the six colours the game uses. The "
     "colour is not in the drawing: it comes from the attribute, which is why "
     "the same pattern shows up six times over. The bats, the skulls and the "
     "many-legged creature all come from here."),

    ("puertas-y-jaulas.png",
     "La puerta de la calavera -que solo se abre con los siete amigos "
     "sueltos-, la puerta al nivel siguiente y las cuatro jaulas: cerrada, "
     "abierta, con el amigo dentro y con el objeto dentro. Cada una es un "
     "bloque de casillas del cartucho, sin retocar.",
     "The skull door - which opens only once all seven friends are freed - the "
     "door to the next level, and the four cages: shut, open, with the friend "
     "inside and with the item inside. Each is a tile block straight out of "
     "the cartridge, untouched."),

    ("titulo.png",
     "La pantalla del titulo, montada ejecutando en Python los mismos pasos "
     "que el cartucho: el rotulo comprimido, la fuente de la casa y las tres "
     "lineas de la licencia de Warner.",
     "The title screen, built by running in Python the same steps the "
     "cartridge runs: the compressed logo, the in-house font and the three "
     "lines of the Warner licence."),

    ("sprites.png",
     "Los patrones de sprite en crudo, como quedan en la VRAM. Puestos asi no "
     "se entiende casi nada, y por eso las laminas de arriba no son este "
     "volcado: un bicho son VARIOS patrones, y lo que cambia de una postura a "
     "otra es donde va cada uno.",
     "The raw sprite patterns, as they sit in VRAM. Laid out like this they "
     "say almost nothing, which is why the sheets above are not this dump: a "
     "creature is SEVERAL patterns, and what changes from one pose to the "
     "next is where each one goes."),

    ("ronda-1.png",
     "Los cinco niveles de la ronda 1 y sus puertas de calavera. Cada nivel "
     "va con el reparto de salas que le da 0x52DB, y cada raya une DOS "
     "puertas que se emparejan de verdad: la puerta j del nivel A dice "
     "(B, k) y la puerta k del nivel B dice (A, j). Las 64 del cartucho "
     "emparejan asi, y ninguna sale de su ronda. Los planos van a 1:1 y las "
     "rayas por detras de ellos.",
     "The five levels of round 1 and their skull doors. Each level is laid "
     "out with the room arrangement 0x52DB gives it, and every line joins "
     "TWO doors that really pair up: door j of level A says (B, k) and door "
     "k of level B says (A, j). All 64 in the cartridge pair up like that, "
     "and none leaves its round. The plans are at 1:1 and the lines run "
     "behind them."),

    ("mapa-nivel-08.png",
     "El nivel 8, uno de los que no son ni una fila ni un 2x2: la sala 1 "
     "arriba a la izquierda y las otras tres en fila debajo. Las escaleras y "
     "las plataformas siguen de una sala a la de al lado, que es la prueba de "
     "que el reparto de 0x52DB es el bueno.",
     "Level 8, one of those that are neither a row nor a 2x2: room 1 at the "
     "top left and the other three in a row below. Ladders and platforms "
     "carry on from one room into the next, which is the proof that the "
     "arrangement at 0x52DB is the right one."),

    ("mapa-nivel-13.png",
     "El nivel 13, uno de los tres que llevan el bicho de patas: el que espera "
     "escondido en una casilla de 8x8 hasta que el jugador la pisa. Se ve "
     "tambien el agua, que tapa lo que hay debajo y se lo apunta para "
     "devolverlo al recogerse.",
     "Level 13, one of the three that carry the many-legged creature: the one "
     "that lies hidden in an 8x8 box until the player steps on it. You can "
     "also see the water, which covers what is beneath it and writes it down "
     "so it can put it back when it retracts."),

    ("mapa-nivel-25.png",
     "El nivel 25, el ultimo: treinta y dos columnas que crecen, ocho "
     "estalactitas, tres bolas de piedra y tres perseguidores repartidos por "
     "las cuatro salas. Es el nivel con mas columnas del cartucho, con "
     "diferencia.",
     "Level 25, the last one: thirty-two rising columns, eight stalactites, "
     "three boulders and three chasers spread across the four rooms. It is by "
     "some distance the level with the most columns in the cartridge."),

    ("casillas.png",
     "Las 256 casillas del nivel 1 en sus tres bancos, una debajo de otra. "
     "SCREEN 2 tiene tres juegos de colores independientes, uno por tercio de "
     "pantalla, y por eso el mismo dibujo sale de tres colores segun donde "
     "caiga. Aqui estan las tres versiones, tal como quedan en la VRAM.",
     "The 256 tiles of level 1 in their three banks, one under the other. "
     "SCREEN 2 has three independent colour sets, one per third of the screen, "
     "which is why the same drawing comes out in three colours depending on "
     "where it lands. Here are all three versions, exactly as they sit in "
     "VRAM."),
]

NOMBRE = 'The Goonies'

ANIO = 1986

REPOSITORIO = 'https://github.com/antxiko/Goonies-disassembly'
CODIGO = 17422
COMENTARIOS = 3236
DATOS = 15346
DENSIDAD = '36,9'
DENSIDAD_EN = '36.9'
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nimg.enlinea{display:inline-block;vertical-align:middle;margin:0 .15em}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'
INSTRUCCIONES = 8774
RUTINAS = 1176

EDITOR = 'Konami'

PORTADA = {
    'es': dict(
        titulo='The Goonies - desensamblado comentado',
        claim='<b>Cien salas y ninguna se repite</b>, en un cartucho de 32 KB, y ni una esta dibujada: cada sala son ochenta bytes que apuntan a bloques de 8x4 casillas, y esos bloques <b>comparten cola</b> y se piden espejados. Encima va una lista de peligros por nivel y otra por sala, con dieciseis clases de bicho. Y el nombre de cada ronda <b>es a la vez su contrasena</b>: los mismos bytes que pintan el rotulo son los que se teclean para llegar alli.',
        ficha=['Konami - <b>(c) Konami 1986</b>', 'Cartucho <b>RC-734</b>, 32 KB', 'MSX1 - <b>paginas 1 y 2</b>', 'Volcado <b>2ba602b1...</b>'],
        h_num='El cartucho en cifras',
        cifras=[('100 %', 'del binario explicado'), ('1176', 'rutinas con nombre'), ('36,9 %', 'del listado comentado'), ('17.422', 'bytes de codigo'), ('15.346', 'bytes de datos'), ('0', 'bytes sin identificar')],
        pie_leg='Esto es trabajo de documentacion y preservacion: el codigo y los graficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.',
        aviso='<b>Aqui no hay ninguna captura.</b> Todas las imagenes estan <b>dibujadas desde los bytes de la ROM</b>, ejecutando en Python el descompresor, el motor de figuras y el interprete de rotulos que corre el Z80, y <b>cotejadas byte a byte contra la VRAM de openMSX</b>: las cinco pantallas dan <b>cero</b> diferencias en color, patrones y patrones de sprite. El listado y las cifras se reproducen con <code>make</code>, y el reensamblado devuelve la ROM <b>byte a byte</b>.',
    ),
    'en': dict(
        titulo='The Goonies - a commented disassembly',
        claim='<b>A hundred rooms and not one repeats</b>, in a 32 KB cartridge, and none of them is drawn: each room is eighty bytes pointing at 8x4 tile blocks, and those blocks <b>share tails</b> and can be asked for mirrored. On top goes one hazard list per level and another per room, with sixteen classes of creature. And the name of each round <b>is its own password</b>: the very bytes that paint the caption are the ones you type to get there.',
        ficha=['Konami - <b>(c) Konami 1986</b>', 'An <b>RC-734</b> 32 KB cartridge', 'MSX1 - <b>pages 1 and 2</b>', 'Dump <b>2ba602b1...</b>'],
        h_num='The cartridge in numbers',
        cifras=[('100%', 'of the binary explained'), ('1176', 'named routines'), ('36.9%', 'of the listing commented'), ('17,422', 'bytes of code'), ('15,346', 'bytes of data'), ('0', 'bytes unidentified')],
        pie_leg='This is documentation and preservation work: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.',
        aviso="<b>Not one capture here.</b> Every picture is <b>drawn from the bytes of the ROM</b>, by running in Python the same decompressor, figure engine and label interpreter the Z80 runs, and then <b>checked byte for byte against openMSX's VRAM</b>: all five screens come out with <b>zero</b> differences in colour, patterns and sprite patterns. The listing and the numbers are reproducible with <code>make</code>, and reassembling gives back the ROM <b>byte for byte</b>.",
    ),
}

# La portada: las cifras y el pie tal como estaban
for _i, _c in {'es': ([('100 %', 'del binario explicado'), ('1176', 'rutinas con nombre'), ('36,9 %', 'del listado comentado'), ('17.422', 'bytes de codigo'), ('15.346', 'bytes de datos'), ('0', 'bytes sin identificar')], 'El cartucho en cifras', 'Esto es trabajo de documentacion y preservacion: el codigo y los graficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.'), 'en': ([('100%', 'of the binary explained'), ('1176', 'named routines'), ('36.9%', 'of the listing commented'), ('17,422', 'bytes of code'), ('15,346', 'bytes of data'), ('0', 'bytes unidentified')], 'The cartridge in numbers', 'This is documentation and preservation work: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.')}.items():
    PORTADA[_i]["cifras"] = _c[0]
    PORTADA[_i]["h_num"] = _c[1]
    PORTADA[_i]["pie_leg"] = _c[2]
PORTADA['es']['aviso'] = '<b>Aqui no hay ninguna captura.</b> Todas las imagenes estan <b>dibujadas desde los bytes de la ROM</b>, ejecutando en Python el descompresor, el motor de figuras y el interprete de rotulos que corre el Z80, y <b>cotejadas byte a byte contra la VRAM de openMSX</b>: las cinco pantallas dan <b>cero</b> diferencias en color, patrones y patrones de sprite. El listado y las cifras se reproducen con <code>make</code>, y el reensamblado devuelve la ROM <b>byte a byte</b>.'
PORTADA['en']['aviso'] = "<b>Not one capture here.</b> Every picture is <b>drawn from the bytes of the ROM</b>, by running in Python the same decompressor, figure engine and label interpreter the Z80 runs, and then <b>checked byte for byte against openMSX's VRAM</b>: all five screens come out with <b>zero</b> differences in colour, patterns and sprite patterns. The listing and the numbers are reproducible with <code>make</code>, and reassembling gives back the ROM <b>byte for byte</b>."

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-LEVELS.html', 'LOS-NIVELES.html', 'The map', 'El mapa',
      'twenty-five levels of four rooms each',
      'veinticinco niveles de cuatro salas'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'What the cartridge draws', 'Lo que el cartucho dibuja',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie'),
     ('THE-MUSIC.html', 'LA-MUSICA.html', 'The music', 'La m&#250;sica',
      'the tunes, from its own sound engine',
      'las m&uacute;sicas, de su propio motor de sonido')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the cartridge, the code and the emulator',
      'empezar, el cartucho, el c&oacute;digo y el emulador')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'IN-THE-EMULATOR.html': 'UNDER-THE-HOOD.html',
    'EN-EL-EMULADOR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CARTRIDGE.html': 'UNDER-THE-HOOD.html',
    'EL-CARTUCHO.html': 'POR-DENTRO.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
}

LOGOTIPO = 'rotulo.png'

PIE_LEGAL = {'es': '<em>The Goonies</em> lo publico Konami para MSX en 1986; su numero de catalogo es RC-734 y son 32 KB. El juego se basa en la pelicula de Richard Donner (Warner Bros., 1985). Todos los derechos sobre el juego siguen siendo de sus titulares. Este trabajo es de preservacion, estudio y documentacion, y la imagen del cartucho no se distribuye.', 'en': '<em>The Goonies</em> was published by Konami for the MSX in 1986; its catalogue number is RC-734 and it is 32 KB. The game is based on the Richard Donner film (Warner Bros., 1985). All rights in the game remain with their holders. This is preservation, study and documentation work, and the cartridge image is not distributed.'}
