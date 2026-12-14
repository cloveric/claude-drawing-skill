# Claude Drawing · instalación y ejemplos (español)

[← README en español](../README.es.md) · [README original](../README.md) · [Styles](STYLES.md) · [Principles](PRINCIPLES.md) · [Usage (EN · 中文)](USAGE.md) · [Gallery](GALLERY.md) · [GIFs](GIFS.md)

## Instalación

```bash
git clone https://github.com/cloveric/claude-drawing-skill.git ~/.claude/skills/claude-drawing
pip install -r ~/.claude/skills/claude-drawing/requirements.txt   # numpy, Pillow
```

En Windows, la carpeta de skills de Claude Code está en `%USERPROFILE%\.claude\skills\`.

## Fuentes: para texto en español no hace falta nada

La guía original dice que los títulos necesitan una fuente china (CJK). Eso es solo para escribir en chino. Para
español, la librería usa las fuentes latinas del sistema y las encuentra sola:

| Sistema | Fuentes que busca (entre otras) |
|---|---|
| Windows | Arial, Arial Rounded, Century Gothic, Georgia, Courier New, Segoe Print, Segoe Script, Comic Sans |
| macOS | Helvetica Neue, Futura, Avenir Next, Georgia, Courier New, Noteworthy, Snell Roundhand |
| Linux | DejaVu, Liberation, URW Gothic, Kalam, Caveat |

Las tildes, la «ñ», «¿» y «¡», el «€» y la coma decimal salen bien con esas fuentes. Si quieres otra, se cambia por
estilo con una variable de entorno `INKPAINT_FONT_<ESTILO>`, por ejemplo `INKPAINT_FONT_HAND=C:/ruta/mi_fuente.ttf`
(la lista de estilos de fuente está en `core.latin_font` de `lib/core.py`). El repositorio no incluye archivos de
fuentes.

Límites conocidos:

- **Pixel art** (`lib/pixelart.py`) dibuja el texto con una fuente de mapa de bits propia de 3×5 píxeles que solo
  tiene algunas letras mayúsculas y números: le faltan, entre otras, `J Q V W X Z`, las tildes y la `Ñ`. Los textos
  en ese estilo conviene escribirlos con `core.load_font` en lugar de con su método `text`.
- Algunos estilos (por ejemplo la caligrafía del estilo tinta china) están pensados para títulos en chino. Con texto
  latino funcionan, pero el resultado puede verse menos natural.
- Algunos módulos traen etiquetas por defecto en chino. Por ejemplo, la leyenda «填涂示例» de
  `Grading.fill_example` en `lib/grading.py`. Los ejemplos en español de `examples/es/` las sustituyen por texto propio.

## Uso rápido

Con la skill instalada, pídele a Claude Code algo como *«dibújalo tú con código»*, *«hazme una pizarra con estas
cifras»* o *«claude绘图»*, y si quieres indica el estilo (pizarra, acuarela, libreta…). Claude planifica la
composición, escribe un script, renderiza la imagen, la mira y la corrige.

También puedes usar la librería directamente desde Python:

```python
import sys; sys.path.insert(0, "lib")

# pizarra
from chalk import Chalkboard, WHITE, YELLOW
cb = Chalkboard(1920, 1080, seed=3)
cb.slate(); cb.frame()
cb.text('¿Coche nuevo o invertir?', 104, 164, 76)
cb.underline(106, 1000, 190, YELLOW, double=True)
cb.text('6,5 % anual durante 10 años', 110, 286, 44, YELLOW)
cb.save('pizarra.png')

# acuarela
from watercolor import Watercolor, hexc
from core import blob_pts
w = Watercolor(1920, 1080, seed=1); w.paper()
w.gradient_wash(0, 540, top=hexc('#8fb0cf'), bottom=hexc('#f2cfae'))
hoja = w.shape(blob_pts(900, 760, 260, 90, rough=0.1), soft=2.5)
w.glaze(hoja, hexc('#a9c46b'), 0.75, edge=0.55, gran=0.35, bloom=1); w.save("acuarela.png")
```

Todos los ejemplos se ejecutan igual: `python3 examples/<nombre>.py salida.png`. Con `--stages carpeta/` guardan además
cada paso del dibujo (sirve para hacer un vídeo o GIF de cómo se dibuja).

## Ejemplos en español

Están en `examples/es/`. Son versiones con el texto en español, con la maquetación ajustada para que quepa (el español
ocupa más que el chino):

```bash
python3 examples/es/pizarra_cielo_azul.py         salida.png                  # Pizarra: ¿Por qué el cielo es azul?
python3 examples/es/pizarra_interes_compuesto.py  salida.png                  # Pizarra: ¿Interés simple o compuesto? (cifras y gráfico de barras)
python3 examples/es/correccion_examen.py          salida.jpg --stages pasos/  # Corrección de examen: Matemáticas
python3 examples/es/libreta_cafe.py               salida.png                  # Libreta de laboratorio: Prueba de café
```

`pizarra_interes_compuesto.py` es un ejemplo nuevo, pensado para vídeos con comparaciones de cifras: calcula los
valores en el propio script, así que puedes cambiar el capital, el interés o los años y la tabla, las barras y la
diferencia se recalculan solas.

## Todos los ejemplos originales

Los textos de estos ejemplos están en chino (o en chino e inglés). Sirven igual para ver cómo se construye cada
estilo; si los usas de base, cambia los textos por los tuyos.

```bash
python3 examples/bawansiqian.py         out.png --stages stages/   # Tinta china: ochenta y cuatro mil puertas del dharma
python3 examples/moon_river.py          out.png                    # Tinta china: la luna en mil ríos
python3 examples/watercolor_autumn.py   out.png                    # Acuarela: lago en otoño
python3 examples/watercolor_washes.py   out.png --layout cover     # Acuarela: fondos de aguadas (--layout bill, --seed N para variantes)
python3 examples/papercut_balloons.py   out.png                    # Collage de papel: pueblo de globos
python3 examples/colorpencil_dessert.py out.png                    # Lápices de colores (estilo coreano): postre de la tarde
python3 examples/anime_summer.py        out.png                    # Anime: cielo de verano
python3 examples/editorial_ideas.py     out.png                    # Editorial (risografía): ideas que crecen
python3 examples/oil_wheatfield.py      out.png                    # Óleo empastado: trigal bajo las estrellas
python3 examples/ukiyoe_fuji.py         out.png                    # Ukiyo-e: amanecer en el Fuji
python3 examples/pixel_rainy_cafe.py    out.png                    # Pixel art: cafetería en una noche de lluvia
python3 examples/clay_lighthouse.py     out.png                    # Plastilina (stop-motion): isla del faro
python3 examples/cyanotype_botanicals.py out.png                   # Cianotipia: plantas
python3 examples/stitch_sampler.py      out.png                    # Punto de cruz: hogar
python3 examples/panel_radio.py         out.png                    # Panel de instrumento retro: radio Aurora 64
python3 examples/sticker_market.py      out.png                    # Collage de pegatinas y tique: mercadillo del fin de semana
python3 examples/notebook_brewing.py    out.png                    # Libreta de laboratorio: experimento de café (versión española: examples/es/libreta_cafe.py)
python3 examples/chalk_lesson.py        out.png                    # Pizarra: por qué el cielo es azul (versión española: examples/es/pizarra_cielo_azul.py)
python3 examples/cyberpunk_neon_street.py out.png                  # Cyberpunk: ciudad de neón
python3 examples/cartoon_toaster.py     out.png                    # Dibujo animado a mano: tostadas de buenos días
python3 examples/isometric_weather_island.py out.png               # Isométrico 2.5D: estación meteorológica en una isla
python3 examples/lineart_paper_plane.py out.png                    # Línea continua: de esta ventana a aquella
python3 examples/soft3d_rise.py         out.png                    # 3D suave: emerger
python3 examples/morph_water_cycle.py   out.png                    # Animación de formas: el viaje de una gota
python3 examples/newscollage_curiosity.py out.png                  # Collage de periódico: semanario de la curiosidad
python3 examples/aurora_morning.py      out.png                    # Cristal difuso: plan de la mañana
python3 examples/bauhaus_form_colour.py out.png                    # Geometría Bauhaus: forma y color
python3 examples/synthwave_coastline.py out.png                    # Synthwave retro: costa 1987
python3 examples/perler_strawberry_coaster.py out.png              # Hama beads: posavasos de fresa
python3 examples/petroglyph_migration.py out.png                   # Petroglifo: temporada de migración
python3 examples/tomb_harvest.py        out.png                    # Pintura de tumba egipcia: cosecha del Nilo
python3 examples/mosaic_harbor.py       out.png                    # Mosaico romano: pesca en el puerto
python3 examples/stainedglass_seasons.py out.png                   # Vidriera: ventana de las cuatro estaciones
python3 examples/illuminated_starchart.py out.png                  # Manuscrito iluminado: el libro de las estrellas
python3 examples/codex_ornithopter.py   out.png                    # Códice de Leonardo: ornitóptero
python3 examples/silhouette_family.py   out.png                    # Silueta: retratos recortados
python3 examples/letterpress_circus.py  out.png                    # Cartel tipográfico: llega el circo
python3 examples/constructivism_radio.py out.png                   # Constructivismo soviético: radio
python3 examples/artdeco_express.py     out.png                    # Art déco: expreso nocturno
python3 examples/comic_rocket.py        out.png                    # Cómic de la edad de oro: escuadrón cohete
python3 examples/popart_cat_moods.py    out.png                    # Serigrafía pop: los seis humores del gato
python3 examples/lineprinter_launch.py  out.png                    # Arte ASCII (impresora de líneas): registro de lanzamiento
python3 examples/lowpoly_canyon.py      out.png                    # Low poly: vuelo por el cañón
python3 examples/stencil_kite.py        out.png                    # Grafiti con plantilla: volar la cometa
python3 examples/patch_camping.py       out.png                    # Parches bordados: tres noches de acampada
python3 examples/blueprint_lighthouse.py out.png                   # Plano técnico: sección de un faro
python3 examples/crayon_picnic.py       out.png                    # Ceras infantiles: mi fin de semana
python3 examples/crt_weather.py         out.png                    # Terminal CRT verde: ¿hoy hace falta paraguas?
python3 examples/thermal_kitchen.py     out.png                    # Cámara térmica: la temperatura de la cocina
python3 examples/delft_canal.py         out.png                    # Azulejos de Delft: pueblo del canal y una ráfaga de viento
python3 examples/cave_hunt.py           out.png                    # Pintura rupestre: la cueva junto a la hoguera
python3 examples/macpaint_garden.py     out.png                    # Programa de dibujo de 1 bit: jardín en la ventana
python3 examples/blackfigure_games.py   out.png                    # Vasija griega de figuras negras: carrera a pie y de carros
python3 examples/graphite_bicycle.py    out.png                    # Grafito: la bicicleta de la esquina
python3 examples/xray_luggage.py        out.png                    # Rayos X: control de equipaje
python3 examples/rubberhose_morning.py  out.png                    # Animación «rubber hose» de los años 30: el despertador
python3 examples/linocut_snowy_village.py out.png                  # Linograbado: vuelta a casa en una noche nevada
python3 examples/vhs_birthday.py        out.png                    # Vídeo casero VHS: soplar las velas
python3 examples/flatvector_night_camp.py out.png                  # Vector plano: acampada nocturna en la montaña
python3 examples/storybook_acorn.py     out.jpg --gif out.gif      # Animación de cuento: el otoño de la bellotita
python3 examples/ballpoint_board_game.py out.png                   # Garabato con boli: la gran partida de serpientes y escaleras
python3 examples/overlay_city_map.py    out.jpg --stages stages/   # Capas de papel de calco: paseo por el puerto
python3 examples/pastelui_packing.py    out.jpg --stages stages/   # Interfaz pastel: revisar la maleta antes de salir
python3 examples/grading_math_quiz.py   out.jpg --stages stages/   # Corrección de examen: matemáticas (versión española: examples/es/correccion_examen.py)
python3 examples/shadowpuppet_cuju.py  out.jpg --stages stages/   # Teatro de sombras: cuju (fútbol antiguo chino)
python3 examples/penwash_neighbours.py  out.jpg --stages stages/   # Plumilla y aguada: apunte de la esquina
python3 examples/gouache_rainy_day.py   out.jpg --stages stages/   # Gouache retro: tres retratos en un día de lluvia
python3 examples/bluebook_shared_umbrella.py out.jpg --stages stages/   # Cuento en azules: el paraguas prestado
python3 examples/jiangnan_spring_water.py out.jpg --stages stages/   # Jardín de Jiangnan: agua de primavera
python3 examples/drybrush_noodle_counter.py out.jpg --stages stages/   # Pincel seco por bloques: la barra de fideos
python3 examples/twilight_paper_kite.py out.jpg --stages stages/   # Cuento en miniatura al anochecer: al borde de la noche
python3 examples/nocturne_lava_sea.py out.jpg --stages stages/   # Nocturno a plumilla: lava que llega al mar
python3 examples/obsidianui_reading_notes.py out.jpg --stages stages/   # Interfaz de app de notas: notas de lectura de El principito
python3 examples/canvasboard_moving_plan.py out.jpg --stages stages/   # Tablero de tarjetas: plan de mudanza
python3 examples/flexoki_pour_over.py out.jpg --stages stages/   # Papel Flexoki: un café de filtro
python3 examples/pencilbook_tortoise_crossing.py out.jpg --stages stages/   # Cuento a lápiz en tonos cálidos: la gran tortuga cruza el río
python3 examples/colortown_festival_steps.py out.jpg --stages stages/   # Pueblo de colores: la calle de escaleras en fiestas tras la lluvia
python3 examples/pastelvignette_marmalade_scarf.py out.jpg --stages stages/   # Retrato al pastel: gato naranja con bufanda
python3 examples/poetichalloween_ghost_jar.py out.jpg --stages stages/   # Halloween poético: el fantasmita en un tarro
python3 examples/oilpastel_warm_cup.py out.jpg --stages stages/   # Retrato con ceras al óleo: con algo caliente entre las manos
python3 examples/sketchbook_reading_hour.py out.jpg --stages stages/   # Cuaderno de bocetos: la tarde de lectura
python3 examples/sketchbook_kite_day.py out.jpg --stages stages/   # Cuaderno de bocetos: volar la cometa (16:9)
python3 examples/spotillo_rainy_saturday.py out.jpg --stages stages/   # Ilustración plana estilo japonés: sábado de lluvia (--layout wide para 16:9)
python3 examples/grainbook_snow_walk.py out.jpg --stages stages/   # Libro infantil con grano: paseo con el perro en la nieve (--layout wide para 16:9)
python3 examples/grainbook_duck_pond.py out.jpg --stages stages/   # Libro infantil con grano: dar de comer a los patos (16:9)
python3 examples/dreamhills_long_walk.py out.jpg --stages stages/   # Colinas de ensueño: paseo por las colinas (1:2 vertical; --preset night o noon)
python3 examples/dreamhills_long_walk.py out.jpg --layout wide      # Colinas de ensueño: la misma imagen en 16:9
python3 examples/sunlitgreen_window_seat.py out.jpg --stages stages/   # Verde soleado: el asiento junto a la ventana (9:16; --layout wide para 16:9; --preset late para luz de tarde)
python3 examples/sunlitgreen_stream_steps.py out.jpg --stages stages/  # Verde soleado: escalones junto al arroyo (9:16; --layout wide para 16:9)
```
