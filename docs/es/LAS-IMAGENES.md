# Lo que el cartucho dibuja

Debajo de cada imagen esta de donde sale y que se esta viendo.

![La pantalla del titulo, montada paso a paso como la monta el cartucho: la fuente, el cartel de la presentacion debajo, el rotulo descomprimido en los tres bancos de patrones y sus casillas escritas una a una. Cotejada contra la VRAM de openMSX: cero bytes distintos en color, patrones, patrones de sprite y en las 768 casillas de la tabla de nombres.](../imagenes/rotulo.png?v=f6ce4fad)

*La pantalla del titulo, montada paso a paso como la monta el cartucho: la fuente, el cartel de la presentacion debajo, el rotulo descomprimido en los tres bancos de patrones y sus casillas escritas una a una. Cotejada contra la VRAM de openMSX: <b>cero</b> bytes distintos en color, patrones, patrones de sprite <b>y en las 768 casillas de la tabla de nombres</b>.*

![El nivel 1 entero: sus cuatro salas de 32x20 casillas, descomprimidas desde los ochenta bytes del mapa, con todo lo que el cartucho planta encima puesto donde lo planta -las jaulas, la puerta de entrada, las puertas de calavera, las estalactitas, las calaveras, las goteras y el objeto escondido-. Las salas van pegadas, sin rotulo, y las jaulas abiertas ensenando lo que guardan, con sus candados puestos.](../imagenes/mapa-nivel-01.png?v=02b2ea79)

*El nivel 1 entero: sus cuatro salas de 32x20 casillas, descomprimidas desde los ochenta bytes del mapa, con todo lo que el cartucho planta encima puesto donde lo planta -las jaulas, la puerta de entrada, las puertas de calavera, las estalactitas, las calaveras, las goteras y el objeto escondido-. Las salas van pegadas, sin rotulo, y las jaulas abiertas ensenando lo que guardan, con sus candados puestos.*

![Los veintitres objetos del inventario, cada uno con el nivel en el que aparece debajo. El icono no se guarda como imagen: la tabla de 0x6F68 da UNA casilla por objeto y el juego coge esa y las tres de detras para montar un 2x2 en la fila de abajo. Los niveles 6 y 15 no salen en la lista: son los dos sin objeto.](../imagenes/objetos.png?v=b1c9ed9c)

*Los veintitres objetos del inventario, cada uno con el nivel en el que aparece debajo. El icono no se guarda como imagen: la tabla de <code>0x6F68</code> da UNA casilla por objeto y el juego coge esa y las tres de detras para montar un 2x2 en la fila de abajo. Los niveles 6 y 15 no salen en la lista: son los dos sin objeto.*

![Las dieciseis posturas del jugador, compuestas y en color. Un sprite del MSX1 no lleva color dentro -va en su atributo-, asi que cada postura son varios sprites de 16x16 superpuestos, cada uno con el suyo. La fila de abajo son los mismos espejados, y esos veintidos patrones no estan en la ROM: los fabrica el cartucho al arrancar.](../imagenes/jugador.png?v=fac8a24c)

*Las dieciseis posturas del jugador, compuestas y en color. Un sprite del MSX1 no lleva color dentro -va en su atributo-, asi que cada postura son varios sprites de 16x16 superpuestos, cada uno con el suyo. La fila de abajo son los mismos espejados, y esos veintidos patrones no estan en la ROM: los fabrica el cartucho al arrancar.*

![Los patrones de sprite de un solo cuadrado, en los seis colores que usa el juego. El color no esta en el dibujo: sale del atributo, y por eso el mismo patron aparece seis veces. Los murcielagos, las calaveras y el bicho de patas salen de aqui.](../imagenes/bichos.png?v=5481e63f)

*Los patrones de sprite de un solo cuadrado, en los seis colores que usa el juego. El color no esta en el dibujo: sale del atributo, y por eso el mismo patron aparece seis veces. Los murcielagos, las calaveras y el bicho de patas salen de aqui.*

![La puerta de la calavera -que solo se abre con los siete amigos sueltos-, la puerta al nivel siguiente y las cuatro jaulas: cerrada, abierta, con el amigo dentro y con el objeto dentro. Cada una es un bloque de casillas del cartucho, sin retocar.](../imagenes/puertas-y-jaulas.png?v=bfee4b76)

*La puerta de la calavera -que solo se abre con los siete amigos sueltos-, la puerta al nivel siguiente y las cuatro jaulas: cerrada, abierta, con el amigo dentro y con el objeto dentro. Cada una es un bloque de casillas del cartucho, sin retocar.*

![La pantalla del titulo, montada ejecutando en Python los mismos pasos que el cartucho: el rotulo comprimido, la fuente de la casa y las tres lineas de la licencia de Warner.](../imagenes/titulo.png?v=f6ce4fad)

*La pantalla del titulo, montada ejecutando en Python los mismos pasos que el cartucho: el rotulo comprimido, la fuente de la casa y las tres lineas de la licencia de Warner.*

![Los patrones de sprite en crudo, como quedan en la VRAM. Puestos asi no se entiende casi nada, y por eso las laminas de arriba no son este volcado: un bicho son VARIOS patrones, y lo que cambia de una postura a otra es donde va cada uno.](../imagenes/sprites.png?v=9cd6bd16)

*Los patrones de sprite en crudo, como quedan en la VRAM. Puestos asi no se entiende casi nada, y por eso las laminas de arriba no son este volcado: un bicho son VARIOS patrones, y lo que cambia de una postura a otra es donde va cada uno.*

![Los cinco niveles de la ronda 1 y sus puertas de calavera. Cada nivel va con el reparto de salas que le da 0x52DB, y cada raya une DOS puertas que se emparejan de verdad: la puerta j del nivel A dice (B, k) y la puerta k del nivel B dice (A, j). Las 64 del cartucho emparejan asi, y ninguna sale de su ronda. Los planos van a 1:1 y las rayas por detras de ellos.](../imagenes/ronda-1.png?v=f161d5ce)

*Los cinco niveles de la ronda 1 y sus puertas de calavera. Cada nivel va con el reparto de salas que le da 0x52DB, y cada raya une DOS puertas que se emparejan de verdad: la puerta j del nivel A dice (B, k) y la puerta k del nivel B dice (A, j). Las 64 del cartucho emparejan asi, y ninguna sale de su ronda. Los planos van a 1:1 y las rayas por detras de ellos.*

![El nivel 8, uno de los que no son ni una fila ni un 2x2: la sala 1 arriba a la izquierda y las otras tres en fila debajo. Las escaleras y las plataformas siguen de una sala a la de al lado, que es la prueba de que el reparto de 0x52DB es el bueno.](../imagenes/mapa-nivel-08.png?v=ab3e16c2)

*El nivel 8, uno de los que no son ni una fila ni un 2x2: la sala 1 arriba a la izquierda y las otras tres en fila debajo. Las escaleras y las plataformas siguen de una sala a la de al lado, que es la prueba de que el reparto de 0x52DB es el bueno.*

![El nivel 13, uno de los tres que llevan el bicho de patas: el que espera escondido en una casilla de 8x8 hasta que el jugador la pisa. Se ve tambien el agua, que tapa lo que hay debajo y se lo apunta para devolverlo al recogerse.](../imagenes/mapa-nivel-13.png?v=50c1f04d)

*El nivel 13, uno de los tres que llevan el bicho de patas: el que espera escondido en una casilla de 8x8 hasta que el jugador la pisa. Se ve tambien el agua, que tapa lo que hay debajo y se lo apunta para devolverlo al recogerse.*

![El nivel 25, el ultimo: treinta y dos columnas que crecen, ocho estalactitas, tres bolas de piedra y tres perseguidores repartidos por las cuatro salas. Es el nivel con mas columnas del cartucho, con diferencia.](../imagenes/mapa-nivel-25.png?v=360cdfd6)

*El nivel 25, el ultimo: treinta y dos columnas que crecen, ocho estalactitas, tres bolas de piedra y tres perseguidores repartidos por las cuatro salas. Es el nivel con mas columnas del cartucho, con diferencia.*

![Las 256 casillas del nivel 1 en sus tres bancos, una debajo de otra. SCREEN 2 tiene tres juegos de colores independientes, uno por tercio de pantalla, y por eso el mismo dibujo sale de tres colores segun donde caiga. Aqui estan las tres versiones, tal como quedan en la VRAM.](../imagenes/casillas.png?v=a03fd024)

*Las 256 casillas del nivel 1 en sus tres bancos, una debajo de otra. SCREEN 2 tiene tres juegos de colores independientes, uno por tercio de pantalla, y por eso el mismo dibujo sale de tres colores segun donde caiga. Aqui estan las tres versiones, tal como quedan en la VRAM.*
