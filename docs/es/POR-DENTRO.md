# Por dentro

## Empezar

Este repositorio contiene el desensamblado comentado de **The Goonies** de
Konami para MSX (RC-734, 1986). No contiene el cartucho: la imagen de la ROM no
se distribuye.

### Lo que hace falta

- `pasmo` — el ensamblador que reproduce la ROM
- `z80dasm` — el desensamblador con el que se genera el listado
- `python3` — las herramientas de `tools/`
- `make`
- Tu propia copia del cartucho, en la raíz y con el nombre `goonies.rom`

Son **32.768 bytes exactos** y su huella es:

    sha256  2ba602b1a17e4797da1588afe6e65640331c15746bf5959f4778b404be929dde

Para comprobarla:

    make comprueba

### Reproducirlo entero

    make

Eso encadena las cuatro cosas que importan:

| orden | qué hace | qué demuestra |
|---|---|---|
| `make listado` | genera `src/goonies.asm` desde el trazado y las notas | que el listado no está escrito a mano |
| `make verify` | reensambla y compara el sha256 | que el listado **es** el cartucho |
| `make sanity` | comprueba el reparto de bytes | que no queda ni un byte sin explicar |
| `make test` | 40 comprobaciones | que lo que se publica se sostiene sobre los bytes |

La prueba que decide es `make verify`. Si el sha256 del reensamblado no es el
de arriba, el listado miente en alguna parte.

### Las cifras

    make densidad

    0 rutinas por debajo del 10 %, de 1176
    en total: 8774 instrucciones, 3236 comentarios, 36,9 %

### Las imágenes

    make imagenes

Dibuja en `work/gfx/` la pantalla del título, los **veinticinco mapas de nivel**
con sus bichos y sus peligros, los cinco minimapas de ronda, las figuras del
jugador en color, la hoja de casillas y los veintitrés iconos del inventario. Ninguna es una captura: se
montan ejecutando en Python los mismos pasos que ejecuta el Z80.

### El cotejo contra el emulador

    make vram

Arranca openMSX con el cartucho, lo deja correr **en frío** y vuelca la VRAM en
cinco instantes; luego resta esa VRAM de la que monta `tools/vram.py`. No hace
falta jugar ni cargar nada: la presentación, el título y la demostración salen
solos y son deterministas, porque [la demostración es una partida
grabada](CURIOSIDADES.html).

Última medida, con la última compilación:

    pantalla         color        spr patr     patrones     nombres
    titulo           0/6144       0/2048       0/6144       0/768
    los nueve        0/6144       0/2048       0/6144
    nivel 1 sala 1   0/6144       0/2048       0/6144
    nivel 1 sala 2   0/6144       0/2048       0/6144
    nivel 1 sala 3   0/6144       0/2048       0/6144

### Cómo se comenta

Las tandas de comentarios se escriben en `work/coment/tanda-NN-loquesea.notes`,
con líneas `C 0xADDR texto`, `L 0xADDR nombre` y `B 0xADDR CABECERA`, y luego:

    python3 tools/aplica_comentarios.py src/goonies.asm src/goonies.notes \
            work/coment --escribe && make listado && make verify

Van cuarenta y dos tandas.

## El cartucho

    fichero    goonies.rom
    tamano     32.768 bytes
    sha256     2ba602b1a17e4797da1588afe6e65640331c15746bf5959f4778b404be929dde
    catalogo   RC-734
    maquina    MSX1

### Dónde vive

Es un cartucho de 32 KB en las **páginas 1 y 2**, `0x4000..0xBFFF`. No hay
paginación ni mapeador: los 32 KB están a la vez y el Z80 los ve enteros.

### Las dos cabeceras

La primera es la de siempre: en `0x4000` van la firma `"AB"` y la dirección de
INIT, que aquí es `0x406A`. STATEMENT, DEVICE y TEXT están a cero, y los seis
bytes reservados también.

La segunda, en `0x4010`, no es del MSX: es la del **Konami Game Master**, el
cartucho de trucos de la casa que se enchufa en la otra ranura. Empieza por
`"CD"`, y detrás van `07 34` — el `0x07` de los RC-7xx y el `0x34` de RC-734—,
y luego once bytes con las variables que el Game Master quiere tocar.

Este cartucho **no la lee nunca**: `tools/quien_lee.py` da cero referencias a
`0x4010..0x401E`. Está ahí para que la lea el cartucho de al lado.

Ocho de los juegos de Konami que hay aquí la llevan, y los ocho están
desensamblados en esta serie: Konami's Soccer y Football (RC-732), éste,
Konami's Boxing (RC-736), Yie Ar Kung-Fu II (RC-737), Knightmare (RC-739),
Twin Bee (RC-740), Nemesis (RC-742) y F-1 Spirit (RC-752). El marcador de
delante va por **año** y no por número de catálogo: `AB` en los de 1985 y
`CD` de 1986 en adelante.

### La marca oculta

Al final del cartucho, detrás del relleno `0xFF`, están el título en katakana
escrito **del revés** y el número de catálogo:

    グーニーズ   34   0xAA

Se lee con el código de la casa: índice = byte − `0x80`, y los índices 0 a 44
son el *gojūon* corrido. El hallazgo es de **Manuel Pazos**, que lo destapó en
2021; sin él nadie sabría que hay que mirar ahí.

Este cartucho, además, deja atado un carácter que estaba sin confirmar: el
`0xBA`, índice 58, es el alargador ー. グーニーズ solo cuadra así.

### Los registros del VDP

`0x470F` vuelca ocho bytes en los registros 0 a 7, uno por uno:

| reg | valor | qué dice |
|---|---|---|
| R0 | `0x02` | modo 2 (SCREEN 2) |
| R1 | `0xE2` | 16 KB, pantalla encendida, interrupción activa, sprites de 16x16 |
| R2 | `0x0E` | nombres en `0x3800` |
| R3 | `0x7F` | colores: base `0x0000`, máscara `0x1FFF` |
| R4 | `0x07` | patrones: base `0x2000`, máscara `0x1FFF` |
| R5 | `0x76` | atributos de sprite en `0x3B00` |
| R6 | `0x03` | patrones de sprite en `0x1800` |
| R7 | `0xE4` | borde azul oscuro |

**Cuidado con R3 y R4**: en el modo 2 no son una dirección, son base y máscara.
Leerlos como dirección da colores a franjas con las formas bien, que es el
síntoma clásico.

La geometría que sale de ahí va **al revés de lo habitual**:

    color              0x0000..0x17FF   tres bancos de 0x800
    patrones de sprite 0x1800..0x1FFF   64 patrones
    patrones           0x2000..0x37FF   tres bancos de 0x800
    nombres            0x3800..0x3AFF   768 casillas
    atributos de spr   0x3B00..0x3B7F   32 sprites

La tabla de colores va **debajo** de la de patrones. Un `ld hl,00008h` en este
cartucho no apunta a patrones: apunta al color.

### El reparto de los 32.768 bytes

| |bytes|%|
|---|---:|---:|
|código trazado|17.422|53,17|
|datos identificados|15.346|46,83|
|**sin explicar**|**0**|**0,00**|
|**total**|**32.768**|**100,00**|

Lo cuenta `tools/presupuesto.py`, y `make sanity` lo comprueba en cada
compilación.

### El armazón de Konami

El despachador que reparte por tablas —`pop hl / add a,a / call ... / ld e,(hl)
/ inc hl / ld d,(hl) / ex de,hl / jp (hl)`— es el mismo en once cartuchos de la
casa. Buscando su cola (`5e 23 56 eb e9`) por las 47 ROM que hay a mano aparece
**una sola vez** en cada uno: Sky Jaguar (RC-721), Yie Ar Kung-Fu (las dos
compilaciones), Hyper Rally (RC-718), Road Fighter (RC-730), Konami's Ping Pong
(RC-731), Konami's Soccer y Football (RC-732), Hyper Sports 3 (RC-733), éste
(RC-734), Nemesis (RC-742) y F-1 Spirit (RC-752).

En este cartucho se usa **veintiséis veces**, y las veintiséis tablas van
pegadas justo detrás de su `call`.

## El código

### El bucle principal

`0x40BF` cuenta el cuadro, mira la pausa y reparte por escena. `(0xE000)` es la
escena y `(0xE001)` la subescena, y cada escena reparte sus subescenas con una
cadena de `djnz`: el registro `b` llega con la subescena y va bajando hasta
caer en el trozo que toca.

Las nueve escenas están en la tabla de `0x40F6`:

| escena | qué hace |
|---|---|
| 0 | la presentación: el cartel que baja y el rótulo |
| 1 | espera, no toca la VRAM |
| 2 | el título, los nueve andando y el juego |
| 3 | la cuenta atrás |
| 4 | empieza el nivel |
| 5 | el juego |
| 6 | se acabó una vida |
| 7 | fin de partida |
| 8 | ronda pasada |

### El despachador por tablas

Veintiséis veces aparece esto:

    call 04060h
    defw destino_0, destino_1, ...

`0x4060` hace `pop hl` para recuperar su propia dirección de retorno —que es el
principio de la tabla—, `add a,a`, y salta a la entrada número `a`. El `pop`
también quita la vuelta, así que **el destino remata por su cuenta**.

Cuántas entradas tiene cada tabla no se estima: lo cierran, por este orden, el
`ld hl,<nnnn> / push hl` que fabrica la dirección de vuelta, el encaje de que
ninguna entrada apunte dentro de la propia tabla, y en un caso un `call`. Las
veintiséis están en `src/goonies.entries` con su aritmética.

### Los tres intérpretes de dibujo

El cartucho no guarda pantallas: guarda guiones, y tiene tres maneras de
leerlos.

**`0x4682`, guión literal.** `[dirVRAM][bytes...]`, con `0xFE` para cambiar de
dirección y seguir y `0xFF` para cerrar. Escribe byte a byte con WRTVRM.

**`0x4699`, el mismo guión pero borrando.** Es la misma rutina con `c = 0` en
vez de `0xFF`, así que el `and c` de `0x4692` convierte cada byte en un cero.
El mismo guión sirve para pintar y para borrar, sin guardar nada aparte.

**`0x469D`, guión RLE**, por el puerto del VDP:

    0x00        fin
    0x80        cambia de dirección y sigue
    0x01..0x7F  el byte siguiente, repetido n veces
    0x81..0xFF  n & 0x7F bytes literales

Y **se lee al revés de lo que parece**. Quién separa los dos casos es a dónde
vuelve el `djnz`: el de `0x46BA` vuelve al `ld a,(de) / inc de` —o sea
**relee**, y por eso el bit 7 puesto es el literal—, y el de `0x46C4` vuelve
solo al `out (c),a`, así que el bit 7 a cero es la repetición.

Que la medida es buena lo demuestra el encaje: **cada guión acaba exactamente
donde empieza el siguiente**, sin un byte de sobra. Los recorre
`tools/formatos.py` y `tools/cobertura.py` comprueba el encaje.

### Cómo caben 64.000 casillas en 2.983 bytes

Son cien salas de 32x20 casillas: **64.000 casillas**. Y ocupan esto:

| |bytes|
|---|---:|
|los 25 mapas, 80 bytes cada uno|2.000|
|las definiciones de los 108 bloques|717|
|la tabla de punteros a bloques|216|
|la tabla de punteros a mapas|50|
|**total**|**2.983**|

Que son **veintiuna casillas por byte**. Tres capas lo hacen posible:

**Uno.** Un nivel son ochenta bytes: cuatro columnas por veinte filas de
bloques de **8x4 casillas**. Eso da 32 columnas por 80 filas, que es lo mismo
que decir las cuatro salas seguidas. Se montan en RAM en `0xE600`, `0xE880`,
`0xEB00` y `0xED80` —640 bytes cada una— y `0x5F13` vuelca la que toca a la
tabla de nombres a partir de la fila 2, que las dos de arriba son el marcador.

**Dos.** El **bit 7 del byte pide el bloque espejado**, y se usa **615 veces de
las 2.000**. Espejar un bloque es gratis: se lee del revés.

**Tres.** Los 108 bloques **comparten cola**. Cuando dos acaban con las mismas
filas, el puntero del segundo entra a mitad del primero y esos bytes valen para
los dos. Contando cada byte una sola vez ocupan **717** en lugar de **841**. El
bloque 9, por ejemplo, son dos bytes propios (`0x39 0x03`) y detrás se mete
entero el bloque 10.

Y encima, cada bloque va comprimido. Lo descomprime `0x5A05` sobre `0xE1F0` y
para cuando el puntero llega a `0xE210`, o sea a las 32 casillas justas:

    0x0n        n ceros
    0x1n        n veces 0x40
    0x2n <b>    n veces <b>
    0x3n <b>    la fábrica de parejas de 0x5A50
    otro        esa casilla, tal cual

**Los 108 bloques se usan todos.** Ni uno sobra.

### Cómo se enlazan las cuatro salas

Dos tablas gemelas de **19 filas por 4 columnas**, en `0x52DB` y `0x5327`.
`0x52CD` entra con `(0xE06A)*4 + la sala de ahora`: la fila la elige el
*reparto de salas* del nivel y la columna la sala en la que estás.

Las 19 filas no son una estimación. Los 25 bytes de `0x9D67` —uno por nivel,
los que van a `(0xE06A)`— valen como mucho 18, así que hacen falta 19 filas y
ni una más. Y 19×4 = 76 bytes es justo lo que hay de `0x52DB` a `0x5327`, y
otro tanto de `0x5327` a `0x5373`.

Cuál de las dos se mira lo decide por dónde te sales: en `0x5290`, si la
columna baja de `0x15` se va a la primera; en `0x5296`, si llega a `0xC0`, a la
segunda. Una es la salida por la izquierda y la otra por la derecha.

### Los sprites

`0x586A` monta **tres sprites de golpe** a partir de una entrada de nueve
bytes: desplazamiento en y, desplazamiento en x y número de patrón, tres veces.
La entrada la elige `(ix+005h)` multiplicado por nueve.

Y hay una rotación para que no parpadeen siempre los mismos. Los atributos de
sprite se copian a la VRAM empezando **cada cuadro por un sitio distinto** del
búfer de `0xE0AC`. Son once posiciones, y cada entrada trae de dónde empieza y
cuántos bytes van antes de dar la vuelta: `0xE0AC+8n` y `0x54-8n`, con n de 0 a
10. Los `0x54` bytes son 21 sprites.

Pero los once primeros sprites no entran en la rotación: van siempre en el
mismo sitio, porque son **el marcador y el jugador**, que no pueden parpadear.

### El sonido

El motor está en `0xB585..0xB80A` y toca por el PSG con WRTPSG. Se le pide una
pieza con `ld a,<n> / call 0B590h`, y el `and 03fh` de `0xB59F` dice que el
número cabe en seis bits. Antes de tocar mira la prioridad de lo que ya suena
(`cp e / ret c`), así que **un efecto flojo no pisa a la música**.

Cada voz es un puntero, y las voces de una pieza van **seguidas** en la tabla:
`0x5BCB` hace `add a,a` y coge 2 o 3 entradas a partir de `0xB814 + n*2`. Por
eso la tabla no se reparte en piezas: es una bolsa de 47 punteros. Las tres
últimas valen `0xBFEE`, que es donde empieza el relleno: son voces vacías.

Y ojo con dónde empieza esa tabla, que estuvo a punto de colarse. Parece que va
de `0xB814` a `0xB874` con 48 entradas, y entonces la primera vale `0x393C`,
que no es ningún sitio de la música. No es así: **la tabla de periodos tiene
doce bytes, no diez** —es una octava cromática entera, y los doce salen a razón
1,059 unos de otros, que es la raíz doceava de dos—, así que llega hasta
`0xB816` y los punteros son 47. Que la cuenta sea `0xB814 + n*2` solo quiere
decir que **la primera pieza es la número 1**: no hay pieza 0.

## En el emulador

Todo lo de esta página se hace **arrancando el cartucho en frío**. No hace falta
jugar, ni grabar una partida, ni poner un punto de ruptura: la presentación, el
título y la demostración salen solos y siempre iguales, porque [la demostración
es una partida grabada](CURIOSIDADES.html).

### Dónde está cada pantalla

`tools/omsx_sonda.tcl` mira noventa veces, una por segundo emulado, qué escena
corre. Con eso se eligen los instantes sin adivinar:

| segundo | escena | qué se ve |
|---:|---|---|
| 5–11 | 0 | la presentación, con el cartel que baja |
| 12–15 | 1 | el título con el rótulo THE GOONIES |
| 16–35 | 2.1 | los nueve personajes andando |
| 36– | 2.3 | la demostración jugándose sola |

Para lanzarla:

    openmsx -machine Philips_VG_8020 -cart goonies.rom \
            -script tools/omsx_sonda.tcl

### El cotejo contra la VRAM

    make vram

Arranca openMSX sin renderizador y sin freno, vuelca los 16 KB de VRAM en cinco
instantes —13, 25, 45, 60 y 75 segundos— y luego resta esa VRAM de la que monta
`tools/vram.py`, que es la traducción a Python de las rutinas de carga del
cartucho.

Las tres primeras tablas son estáticas: se montan al entrar en la pantalla y no
se tocan hasta que cambia. **Tienen que salir a cero.**

    pantalla         color        spr patr     patrones
    titulo           0/6144       0/2048       0/6144      (y nombres 0/768)
    los nueve        0/6144       0/2048       0/6144
    nivel 1 sala 1   0/6144       0/2048       0/6144
    nivel 1 sala 2   0/6144       0/2048       0/6144
    nivel 1 sala 3   0/6144       0/2048       0/6144

### La trampa que costó la mitad del trabajo

**El cartucho no borra los patrones ni el color al cambiar de escena. Solo la
tabla de nombres.**

Montar la pantalla del título por su cuenta daba cientos de bytes de diferencia
que no eran un error de lectura: era **herencia que faltaba**. La pantalla del
título se pinta encima de lo que dejó la presentación —la fuente y el cartel
que baja—, y el nivel se pinta encima de lo que dejó la pantalla de los nueve.

Por eso `vram.desde_el_encendido()` encadena las escenas en el orden de la tabla
de `0x40F6`:

    escena 0.0   la fuente y el cartel que baja      (0x412B)
    escena 0.2   el rotulo THE GOONIES               (0x4123)
    escena 1     espera, no toca la VRAM             (0x4139)
    escena 2.0   las dos ultimas filas a cero y el
                 decorado de los nueve               (0x4175)
    escena 2.3   el nivel                            (0x41B9)

Con la cadena entera, las cinco pantallas cierran a cero.

### La fase del agua

Las tres casillas del agua se quedan en la fase que dejó el último repintado, y
esa depende del bit 2 del contador de cuadros **y de si la sala anterior tenía
agua**. El cotejo prueba las dos y dice cuál cuadra; las dos tandas son
distintas, así que acertar por casualidad no es posible.

Se ve en el volcado: en la sala 0 del nivel 1 no hay agua (`(0xE345)` a cero) y
las casillas están como las dejó el guión original; en la sala 1 sí la hay y
están en la otra fase; y la sala 2, que tampoco tiene, **hereda la fase que dejó
la sala 1**.

### Las casillas que bailan

La tabla de nombres no se coteja a cero, y no debe: ahí el juego repinta cada
cuadro los bichos, el agua, las jaulas y el marcador. Lo que se mira es cuántas
casillas bailan y si son las que deben. En el nivel 1 son 19, 47 y 29 de las
640 de cada sala, y caen en las filas donde hay bichos.

En la pantalla del título, en cambio, **sí** cierra a cero: las 768 casillas.
Ahí no se mueve nada.

### Trampas de Tcl ya pagadas en esta serie

- Nada de corchetes dentro de un `format`.
- El fichero binario, con `-translation binary`.
- `debug read_block`, que `debug save_to_file` no existe.
- Reprogramar el temporizador **lo primero**, antes de hacer nada.

## Código compartido con otros cartuchos de Konami

Este desensamblado se ha comparado, instrucción por instrucción, con
todos los demás de Konami de la serie. Cuenta un bloque cuando las
mismas instrucciones, al menos seis desde una etiqueta hasta su `ret`
o su salto sin condición, están en los dos cartuchos; las direcciones
no se miran, porque cambian de un cartucho a otro. De los otros 57,
**52** tienen al menos un bloque en común con este; estos son los
que más comparten:

| Cartucho | Bloques | Instrucciones | Por ejemplo (aquí = allí) |
|---|---:|---:|---|
| [Knightmare](https://antxiko.github.io/Knightmare-disassembly/es/) | 31 | 394 | `lee_mando_y_teclado` (0x4742) |
| [Yie Ar Kung-Fu II](https://antxiko.github.io/YieArKungFu2-disassembly/es/) | 29 | 319 | `guion_rle` (0x469D) |
| [Hyper Sports 3](https://antxiko.github.io/HyperSports3-disassembly/es/) | 24 | 294 | `guion_rle` (0x469D) = `descomprime_a_vram` |
| [Konami’s Soccer](https://antxiko.github.io/KonamisSoccer-disassembly/es/) | 24 | 301 | `lee_mando_y_teclado` (0x4742) = `lee_el_mando_1` |
| [Konami's Ping Pong](https://antxiko.github.io/KonamisPingPong-disassembly/es/) | 22 | 235 | `guion_rle` (0x469D) = `descomprime` |
| [Hyper Rally](https://antxiko.github.io/HyperRally-disassembly/es/) | 21 | 266 | `lee_mando_y_teclado` (0x4742) = `LEE_MANDOS` |
| [Yie Ar Kung-Fu](https://antxiko.github.io/YieArKungFu-disassembly/es/) | 21 | 208 | `pinta_guion` (0x4682) = `dibuja_la_lista` |
| [Road Fighter](https://antxiko.github.io/RoadFighter-disassembly/es/) | 19 | 247 | `lee_mando_y_teclado` (0x4742) = `lee_el_mando` |
| [King's Valley](https://antxiko.github.io/KingsValley-disassembly/es/) | 18 | 253 | `toca_la_nota` (0xB700) = `tono_con_periodo_explicito` |
| [Mopi Ranger](https://antxiko.github.io/MopiRanger-disassembly/es/) | 18 | 178 | `baja_un_paso` (0x49DD) = `avanza_la_cortinilla` |

La matriz entera, los 58 cartuchos entre sí, está en
[Las rutinas](https://antxiko.github.io/MSX-disassembly-database/es/LAS-RUTINAS.html) de la base de datos de la
serie, con el método y el programa que la mide.
