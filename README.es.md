<h1 align="center">Claude Drawing · en español</h1>

<p align="center">
  <b>Claude pinta con código, sin modelo de imagen.</b>
</p>

<p align="center">
  <a href="README.md">README original (English · 中文)</a> &nbsp;·&nbsp;
  <a href="#instalación">Instalación</a> &nbsp;·&nbsp;
  <a href="#uso-rápido">Uso rápido</a> &nbsp;·&nbsp;
  <a href="#ejemplos-en-español">Ejemplos en español</a> &nbsp;·&nbsp;
  <a href="docs/USAGE.es.md">Guía de uso</a>
</p>

<p align="center">
  <a href="examples/es/pizarra_interes_compuesto.jpg"><img src="examples/es/pizarra_interes_compuesto.jpg" width="100%" alt="Pizarra con la comparación entre interés simple y compuesto: tabla, fórmulas y gráfico de barras dibujados con tiza"></a>
</p>

**Qué es** — Una skill para [Claude Code](https://claude.com/claude-code) y una pequeña librería de dibujo: ochenta y
tres estilos, desde tinta china y óleo empastado hasta vidrieras, una piscina de bolas con trazado de rayos o una
cinta VHS. Todo es Python con **numpy + Pillow** y funciona en la CPU.

**Por qué con código** — La composición se decide, no se sortea; la misma semilla da siempre la misma imagen; funciona
sin conexión, sin GPU, sin claves ni cuotas; y cada paso se puede guardar para ver cómo se dibuja la imagen.

**Cómo pinta Claude** — Planifica la composición, escribe un script corto, renderiza, mira el resultado y lo corrige
con una lista de fallos típicos de cada estilo, normalmente en 2–4 rondas. Todo el método está en [SKILL.md](SKILL.md)
(en chino; Claude lo lee igual y te responde en español).

## Instalación

```bash
git clone https://github.com/cloveric/claude-drawing-skill.git ~/.claude/skills/claude-drawing
pip install -r ~/.claude/skills/claude-drawing/requirements.txt   # numpy, Pillow
```

**Para texto en español no hace falta ninguna fuente china.** La librería encuentra sola las fuentes latinas del
sistema (en Windows, Arial, Georgia, Segoe Print, etc.), y las tildes, la «ñ», «¿», «¡» y «€» salen bien. Detalles y
límites conocidos en la [guía de uso](docs/USAGE.es.md#fuentes-para-texto-en-español-no-hace-falta-nada).

## Uso rápido

Pídele a Claude Code *«dibújalo tú con código»*, *«hazme una pizarra con estas cifras»* o *«claude绘图»*, y si quieres
indica el estilo. También puedes ejecutar los ejemplos:

```bash
cd ~/.claude/skills/claude-drawing
python3 examples/es/pizarra_interes_compuesto.py salida.png
python3 examples/es/pizarra_cielo_azul.py salida.png --stages pasos/   # guarda también cada paso del dibujo
```

→ [Guía de uso: fuentes, código de ejemplo y todos los comandos](docs/USAGE.es.md)

## Ejemplos en español

Los ejemplos originales tienen el texto en chino. Estos, en [`examples/es/`](examples/es/), están en español y con la
maquetación ajustada:

<table>
<tr><td align="center"><a href="examples/es/pizarra_interes_compuesto.jpg"><img src="examples/es/pizarra_interes_compuesto.jpg" width="371" alt="Pizarra: interés simple o compuesto"></a><br><sub><b>Pizarra: ¿interés simple o compuesto?</b><br><code>pizarra_interes_compuesto.py</code> · cifras calculadas en el script</sub></td><td align="center"><a href="examples/es/pizarra_cielo_azul.jpg"><img src="examples/es/pizarra_cielo_azul.jpg" width="371" alt="Pizarra: por qué el cielo es azul"></a><br><sub><b>Pizarra: ¿por qué el cielo es azul?</b><br><code>pizarra_cielo_azul.py</code></sub></td></tr>
<tr><td align="center"><a href="examples/es/correccion_examen.jpg"><img src="examples/es/correccion_examen.jpg" width="371" alt="Corrección de un examen de matemáticas"></a><br><sub><b>Corrección de examen</b><br><code>correccion_examen.py</code></sub></td><td align="center"><a href="examples/es/libreta_cafe.jpg"><img src="examples/es/libreta_cafe.jpg" width="371" alt="Libreta de laboratorio: prueba de café"></a><br><sub><b>Libreta de laboratorio</b><br><code>libreta_cafe.py</code></sub></td></tr>
</table>

## Estilos

Ochenta y tres estilos en ocho familias. Las imágenes de todos están en el [README original](README.md#styles--画风) y
en la [galería](docs/GALLERY.md).

- **Tinta y pintura:** tinta china, acuarela, óleo empastado, gouache retro, plumilla y aguada, jardín de Jiangnan,
  pincel seco por bloques, retrato con ceras al óleo, verde soleado.
- **Lápiz, bolígrafo y pastel:** lápices de colores, grafito, ceras infantiles, garabato con boli, línea continua,
  cuaderno de bocetos, retrato al pastel, nocturno a plumilla.
- **Cuentos e ilustración:** anime, dibujo animado a mano, vector plano, animación de cuento, cuento en azules, cuento
  en miniatura al anochecer, cuento a lápiz en tonos cálidos, pueblo de colores, Halloween poético, ilustración plana
  estilo japonés, libro infantil con grano, colinas de ensueño.
- **Grabado y cartel:** ukiyo-e, linograbado, cianotipia, cartel tipográfico, constructivismo soviético, Bauhaus, art
  déco, serigrafía pop, cómic de la edad de oro, editorial (risografía), grafiti con plantilla, plano técnico.
- **Papel, hilo y plastilina:** collage de papel, collage de periódico, pegatinas y tique, silueta, plastilina
  (stop-motion), punto de cruz, parches bordados, hama beads.
- **Antiguo e histórico:** pintura de tumba egipcia, teatro de sombras, pintura rupestre, petroglifo, vasija griega de
  figuras negras, mosaico romano, vidriera, manuscrito iluminado, códice de Leonardo, azulejos de Delft.
- **Tecnología retro y pantallas:** pixel art, programa de dibujo de 1 bit, terminal CRT verde, arte ASCII, low poly,
  synthwave, vídeo casero VHS, cyberpunk, animación «rubber hose» de los años 30, panel de instrumento retro, cámara
  térmica, rayos X.
- **3D, interfaces y esquemas:** 3D suave, isométrico 2.5D, cristal difuso, animación de formas, interfaz pastel,
  interfaz de app de notas, tablero de tarjetas, papel Flexoki, libreta de laboratorio, corrección de examen, capas de
  papel de calco, pizarra.

## Más

| Página | Contenido |
|---|---|
| [Guía de uso](docs/USAGE.es.md) | Instalación, fuentes, código de ejemplo y todos los comandos, en español |
| [Styles](docs/STYLES.md) · [画风详解](docs/STYLES.zh.md) | Qué hace que cada estilo parezca el material real (en inglés y chino) |
| [Principles](docs/PRINCIPLES.md) · [作画要点](docs/PRINCIPLES.zh.md) | La lista que Claude repasa antes de entregar una imagen (en inglés y chino) |
| [Gallery](docs/GALLERY.md) | Todos los ejemplos a tamaño completo (≈ 57 MB) |
| [GIFs](docs/GIFS.md) | 91 GIF de imágenes dibujándose paso a paso (≈ 104 MB) |
| [SKILL.md](SKILL.md) | La skill completa: método, referencia de la API, fallos típicos y animación (en chino) |

---

Licencia MIT · Proyecto original de [@cloveric](https://github.com/cloveric). Traducción al español y ejemplos en
`examples/es/` hechos con ayuda de Claude y revisados por [@DeadY2J](https://github.com/DeadY2J).
