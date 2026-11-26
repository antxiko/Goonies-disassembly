# The Goonies (Konami, MSX1) - desensamblado
#
# El orden de las cosas: trazar el flujo -> generar el listado -> comprobar que
# vuelve a dar la ROM byte a byte -> las comprobaciones que el reensamblado NO
# cubre.
#
# El cartucho no se distribuye: hace falta en la raiz como goonies.rom, y
# `make comprueba` verifica su sha256.

ROM      = goonies.rom
SHA      = 2ba602b1a17e4797da1588afe6e65640331c15746bf5959f4778b404be929dde
SRC      = src
WORK     = work
ORG      = 0x4000
TITULO   = THE GOONIES - Konami - MSX1 - cartucho RC-734 de 32 KB en las paginas 1 y 2

all: listado verify sanity test

$(ROM):
	@echo "=================================================================="
	@echo " Falta $(ROM), y este repositorio NO lo distribuye."
	@echo ""
	@echo " Es The Goonies (Konami, RC-734) para MSX, 32768 bytes exactos."
	@echo " Ponlo aqui con ese nombre. Para comprobar que es el mismo:"
	@echo "     shasum -a 256 $(ROM)"
	@echo "     $(SHA)"
	@echo "=================================================================="
	@false

comprueba: $(ROM)
	@echo "$(SHA)  $(ROM)" | shasum -a 256 -c -

# El trazado sigue el flujo desde los puntos de entrada. Los que no se pueden
# deducir estaticamente -ganchos de interrupcion, destinos de saltos
# indirectos- estan declarados en el .entries, cada uno con su justificacion.
$(WORK)/goonies.trace.json: $(ROM) $(SRC)/goonies.entries $(SRC)/goonies.nocode
	@mkdir -p $(WORK)
	python3 tools/z80trace.py $(ROM) $(ORG) $(SRC)/goonies.entries \
	        $(WORK)/goonies $(SRC)/goonies.nocode

trace: $(WORK)/goonies.trace.json

listado: $(WORK)/goonies.trace.json $(SRC)/goonies.notes
	python3 tools/mkasm.py $(ROM) $(ORG) $(WORK)/goonies.trace.json \
	        $(SRC)/goonies.notes work/msx.sym $(SRC)/goonies.asm "$(TITULO)"

# La prueba que decide si el desensamblado es fiable.
verify: $(SRC)/goonies.asm $(ROM)
	@sh tools/verify_build.sh $(SRC)/goonies.asm $(ROM) $(ORG)

# Lo que el reensamblado NO puede cazar: que unos datos se esten leyendo como
# codigo. El binario sale identico igual, porque los bytes no cambian; lo unico
# que cambia es lo que decimos de ellos.
sanity: $(WORK)/goonies.trace.json
	@echo "=================================================================="
	@echo " ningun byte declarado como datos puede salir como codigo"
	@echo "=================================================================="
	@python3 tools/check_trace.py $(WORK)/goonies.trace.json $(SRC)/goonies.nocode
	@python3 tools/check_datos_como_codigo.py $(WORK) $(SRC)
	@echo "=================================================================="
	@echo " ningun punto de entrada puede caer dentro de una zona de datos"
	@echo "=================================================================="
	@python3 tools/check_entradas.py $(SRC)/goonies.entries $(SRC)/goonies.notes \
	        $(SRC)/goonies.nocode
	@echo "=================================================================="
	@echo " ni un byte del cartucho sin asignar"
	@echo "=================================================================="
	@python3 tools/presupuesto.py $(WORK) $(SRC)

densidad:
	@python3 tools/densidad.py $(SRC)/goonies.asm

test:
	@echo "=================================================================="
	@echo " Tests"
	@echo "=================================================================="
	@python3 -m unittest discover -s tests -v

# Las imagenes, montadas ejecutando en Python los pasos del cartucho. No hay ni
# una captura de pantalla en este repositorio.
imagenes: $(ROM)
	@mkdir -p work/gfx
	python3 tools/graficos.py $(ROM) $(ORG) work/gfx
	python3 tools/figuras.py $(ROM) work/gfx
	python3 tools/mapas.py $(ROM) work/gfx

# Y la comprobacion de que esas imagenes son las de verdad: se deja correr el
# cartucho en openMSX, se vuelca su VRAM y se compara BYTE A BYTE. Mirar el
# dibujo no basta.
OPENMSX = C:/Program Files/openMSX/openmsx.exe
vram: $(ROM)
	@rm -rf work/omsx && mkdir -p work/omsx
	"$(OPENMSX)" -machine Philips_VG_8020 -cart $(ROM) -script tools/omsx_vram.tcl
	@python3 tools/coteja_vram.py $(ROM) $(ORG) work/omsx

# LA WEB
#
# Bilingue: el ingles en docs/ y el castellano en docs/es/. Las paginas se
# make_web.py, que declara las cifras medidas de ESTE cartucho.
#
# La pagina de EL MAPA no se escribe a mano: la genera paginas_niveles.py
# recorriendo las listas de cada nivel, para que lo que va debajo de cada
# nivel -llaves, jaulas, objeto escondido, puertas- este medido y no escrito
# a ojo.
#
# Y las imagenes se REHACEN aqui, no se copian a mano: si una herramienta de
# dibujo se queda fuera de este target, la lamina se queda vieja sin que nadie
# proteste.
# La web: en el repositorio solo van las paginas en markdown; GitHub Pages las
# convierte con Jekyll (tools/jekyll.py escribe su configuracion y plantillas).
# La portada la monta make_web.py con lo de tools/contenido_web.py. Para
# comprobar los enlaces se construye en local con el mismo Jekyll (3.10).
JEKYLL ?= C:/msys64/mingw64/bin/ruby C:/msys64/mingw64/bin/jekyll
web: $(ROM)
	@mkdir -p docs/imagenes
	python3 tools/graficos.py $(ROM) $(ORG) docs/imagenes
	python3 tools/figuras.py $(ROM) docs/imagenes
	python3 tools/mapas.py $(ROM) docs/imagenes
	python3 tools/paginas_niveles.py $(ROM) docs
	python3 tools/marca_versiones.py docs
	python3 tools/jekyll.py docs
	python3 tools/make_web.py docs/imagenes docs/index.html en
	python3 tools/make_web.py docs/imagenes docs/es/index.html es
	rm -rf work/_site
	$(JEKYLL) build -s docs -d work/_site
	python3 tools/check_enlaces.py work/_site

clean:
	rm -rf $(WORK)/goonies.trace.json $(WORK)/goonies.blocks


PYMUS ?= python3     # el que tenga numpy y lameenc
# La musica: el motor del cartucho ejecutado (tools/musica.py) a MP3
musica: $(ROM)
	$(PYMUS) tools/musica.py todas docs/audio
	$(PYMUS) tools/pagina_musica.py

.PHONY: musica all comprueba trace listado verify sanity test densidad imagenes vram web clean
