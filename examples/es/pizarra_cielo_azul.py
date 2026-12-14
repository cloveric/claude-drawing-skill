"""Ejemplo (pizarra): ¿Por qué el cielo es azul? — una clase de física en una pizarra de colegio: el título con
«azul» escrito con tiza azul, un esquema (la luz blanca del sol entra en la atmósfera, una molécula de aire reparte
las ondas azules cortas en todas direcciones mientras la onda roja larga sigue recta, y un ojo en el suelo ve el cielo
azul), la ley de Rayleigh I ∝ 1/λ⁴ con la idea clave rodeada, una comparación con números entre azul y rojo, una barra
del espectro con la curva 1/λ⁴ encima, un resumen en un recuadro y una pregunta para la próxima clase. Detrás, los
restos medio borrados de la clase anterior (un prisma y la ley de Snell), pasadas de borrador y polvo de tiza; un marco
de madera y un repisa con tizas y un borrador. Sin modelo de imagen.
Versión en español de examples/chalk_lesson.py.
python3 pizarra_cielo_azul.py [salida.png] [--stages CARPETA]
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
import numpy as np
from chalk import Chalkboard, WHITE, YELLOW, PINK, BLUE, RED, ORANGE, GREEN, VIOLET
from core import polygon_mask

out = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else 'pizarra_cielo_azul.png'
stages = sys.argv[sys.argv.index('--stages') + 1] if '--stages' in sys.argv else None

cb = Chalkboard(1920, 1080, seed=11)
W, H = cb.W, cb.H

# ---- the board as the class found it: last lesson's prism, wiped off but not washed; eraser swipes; dust
cb.slate()
with cb.erased(keep=0.34, angle=2):
    cb.text('Dispersión de la luz', 1296, 250, 46)
    cb.stroke([(1000, 322), (1060, 212), (1120, 322), (1000, 322)], smooth=False, width=4)
    cb.line(930, 300, 1036, 272)
    for k, c in enumerate((RED, ORANGE, YELLOW, GREEN, BLUE, VIOLET)):
        cb.line(1092, 272 + k * 3, 1236, 268 + k * 15, c, width=3.6)
    cb.text('prisma', 1138, 226, 36)
with cb.erased(keep=0.3, angle=-3):
    cb.text('n₁ sin θ₁ = n₂ sin θ₂', 44, 700, 36)
    cb.text('Deberes  pág. 42  ej. 1–6', 1060, 64, 36)
with cb.erased(keep=0.26, angle=4):
    cb.text('v = λ f', 60, 782, 48)
    cb.text('c = 3 × 10⁸ m/s', 936, 1002, 36)
    cb.text('rojo naranja amarillo verde azul añil violeta', 520, 300, 30)
for pts, w, st in [([(40, 330), (700, 300), (1300, 322), (1880, 290)], 150, 0.5),
                   ([(40, 560), (800, 540), (1880, 590)], 140, 0.45),
                   ([(60, 790), (900, 810), (1880, 760)], 150, 0.5),
                   ([(1160, 140), (1500, 160), (1880, 130)], 110, 0.6)]:
    cb.swipe(pts, w, st, haze=0.05)
cb.smudge(1640, 860, 220, 90, rot=12, strength=0.5)
cb.smudge(300, 640, 180, 80, rot=-8, strength=0.5)
cb.dust()
cb.stage('slate')

# ---- frame, ledge, chalk and the eraser
cb.frame()
TY = cb.tray_y
cb.crumbs(160, 1820, 16)
cb.chalk_stick(262, TY, 94, WHITE, rot=-1.2)
cb.chalk_stick(372, TY, 58, YELLOW, rot=1.6, worn='left')
cb.chalk_stick(462, TY, 78, PINK, rot=-0.5)
cb.chalk_stick(545, TY, 34, BLUE, rot=4, worn=None)
cb.eraser(1670, TY + 2)
cb.stage('frame')

# ---- title
x = 104
for seg, col in [('¿Por qué el cielo es ', WHITE), ('azul', BLUE), ('?', WHITE)]:
    cb.text(seg, x, 164, 82, col)
    x += cb.text_width(seg, 82)
cb.underline(106, x + 6, 192, YELLOW, width=5.5, double=True)
cb.text('30 de septiembre · miércoles', 1846, 94, 30, WHITE, anchor='rs', pressure=0.9)
TW = cb.text_width('Física · Óptica', 28)
cb.text('Física · Óptica', 1846 - 18 - TW / 2, 158, 28, PINK, anchor='ms')
cb.box(1846 - TW - 36, 124, 1850, 174, PINK, width=3.0, pressure=0.8)
cb.stage('title')

# ---- the sun and its white light
SX, SY, SR = 196, 432, 58
yy, xx = np.mgrid[0:H, 0:W]
cb.shade(((xx - SX) ** 2 + (yy - SY) ** 2 < (SR - 4) ** 2).astype(np.float32), YELLOW, angle=12, stick=30, pressure=0.5)
cb.circle(SX, SY, SR, YELLOW, width=4.4)
rays = []
for k in range(12):
    a = np.deg2rad(k * 30 + 8)
    r0, r1 = SR + 14, SR + (38 if k % 2 == 0 else 26)
    rays.append([(SX + np.cos(a) * r0, SY + np.sin(a) * r0), (SX + np.cos(a) * r1, SY + np.sin(a) * r1)])
cb.strokes(rays, YELLOW, 4.2, 0.85, 0.3, smooth=False)
cb.text('Sol', SX, 562, 32, YELLOW, anchor='ms')
cb.arrow([(300, 452), (470, 460), (628, 470)], WHITE, width=5.0, head=20)
cb.text('luz blanca', 318, 410, 25, WHITE, pressure=0.85)
cb.text('(mezcla de colores)', 318, 438, 22, WHITE, pressure=0.85)
cb.stage('sun')

# ---- the atmosphere over the curved ground; air molecules
GX, RG = 820, 2600.0                                                    # Earth: centre far below, radius RG
ground = lambda x: 716 + RG - np.sqrt(RG ** 2 - (x - GX) ** 2)
top = lambda x: 716 - 372 + (RG + 372) - np.sqrt((RG + 372) ** 2 - (x - GX) ** 2)
xs = np.linspace(440, 1210, 40)
air = polygon_mask(H, W, [(x, top(x) + 10) for x in xs] + [(x, ground(x) - 8) for x in xs[::-1]], 2)
thick = (0.25 + 0.75 * np.clip((yy - 380) / 330.0, 0, 1) ** 1.4) * np.clip((xx - 436) / 190, 0, 1) ** 1.5 * np.clip((1214 - xx) / 120, 0, 1) ** 1.5
cb.shade(air, BLUE, angle=3, stick=44, pressure=0.34, overlap=0.1, strength=0.62, weight=thick)   # denser air near the ground
cb.stroke([(x, ground(x)) for x in np.linspace(430, 1216, 9)], WHITE, 4.6, 0.9)
cb.strokes([[(x, ground(x) + 4), (x - 13, ground(x) + 21)] for x in np.arange(452, 1212, 17)], WHITE, 2.6, 0.62, 0.2, smooth=False)
cb.dashed([(x, top(x)) for x in np.linspace(436, 1214, 9)], WHITE, 20, 13, 3.4, 0.78)
cb.text('atmósfera', 1210, top(1210) - 14, 28, WHITE, anchor='rs', pressure=0.9)
MOL = [(548, 392), (498, 548), (724, 636), (884, 436), (1016, 608), (1150, 630), (792, 688)]
for mx, my in MOL:
    cb.circle(mx, my, 7.5, WHITE, width=3.0, pressure=0.8)
MX, MY = 646, 474
cb.circle(MX, MY, 11, WHITE, width=3.6)
cb.dot(MX, MY, 4.2)
cb.circle(466, 694, 7.5, WHITE, width=3.0, pressure=0.8)
cb.text('= aire (N₂, O₂)', 482, 703, 24, WHITE, pressure=0.9)
cb.stage('atmosphere')

# ---- the waves: long red carries straight on, short blue scatters every way; the eye on the ground
cb.wave((666, 476), (1196, 500), 58, 12, RED, width=4.4, head=18)
cb.text('rojo: λ larga → sigue casi recto', 1206, 552, 25, RED, anchor='rs')
for p1 in [(604, 382), (770, 386), (530, 618), (846, 640)]:
    cb.wave((MX + (p1[0] - MX) * 0.1, MY + (p1[1] - MY) * 0.1), p1, 17, 6.5, BLUE, width=3.8, head=14)
cb.text('azul: λ corta → se dispersa', 780, 430, 25, BLUE)
EX, EY = 904, 668                                                       # the eye, looking up to the left
cb.stroke([(EX - 58, EY + 3), (EX - 22, EY - 26), (EX + 26, EY - 24), (EX + 58, EY + 1)], WHITE, 4.2, 0.92)
cb.stroke([(EX - 58, EY + 3), (EX - 16, EY + 24), (EX + 28, EY + 20), (EX + 58, EY + 1)], WHITE, 3.8, 0.88)
ring = (((xx - (EX - 8)) ** 2 + (yy - (EY - 3)) ** 2 < 17 ** 2) & ((xx - (EX - 10)) ** 2 + (yy - (EY - 5)) ** 2 > 7 ** 2)).astype(np.float32)
cb.shade(ring, BLUE, angle=35, stick=20, pressure=0.8, overlap=0.2, ragged=0.4)
cb.circle(EX - 8, EY - 3, 17, BLUE, width=3.2)
cb.dot(EX - 14, EY - 10, 3.0, WHITE)
lash = [[(EX + dx, EY + dy), (EX + dx * 1.18, EY + dy - 13)] for dx, dy in ((-40, -16), (-20, -24), (2, -26), (24, -23))]
cb.strokes(lash, WHITE, 2.8, 0.8, 0.2, smooth=False)
cb.text('el ojo: cielo azul', 976, 700, 25, WHITE, pressure=0.92)
cb.stage('waves')

# ---- Rayleigh's law
cb.line(1252, 262, 1256, 800, WHITE, width=2.6, pressure=0.45)
cb.text('Dispersión de Rayleigh', 1296, 312, 44, YELLOW)
cb.text('I', 1300, 448, 76)
cb.text('I = intensidad', 1300, 554, 22, BLUE, pressure=0.85)
pw = cb.propto(1300 + cb.text_width('I', 76) + 22, 448, 76)
FX = 1300 + cb.text_width('I', 76) + 22 + pw + 72
cb.text('1', FX, 410, 58, anchor='ms')
cb.rule(FX - 50, 428, FX + 54, 430, WHITE, width=4.6, pressure=0.9)
cb.text('λ', FX - 10, 500, 62, anchor='ms')
cb.text('4', FX + 22, 472, 36, anchor='ms')
cb.stage('formula')

# ---- the key point, looped; a worked comparison
cb.loop(FX + 2, 452, 84, 76, YELLOW, width=4.6, rot=-4)
cb.arrow([(FX + 88, 488), (FX + 112, 506), (FX + 132, 510)], YELLOW, width=3.8, head=13)
cb.text('cuanto más corta', FX + 140, 486, 25, YELLOW)
cb.text('es la λ, más', FX + 140, 516, 25, YELLOW)
cb.text('se dispersa', FX + 140, 546, 25, YELLOW)
cb.text('azul 450 nm  vs  rojo 700 nm', 1300, 596, 28, WHITE, pressure=0.9)
cb.text('(700 ÷ 450)⁴ ≈ 5,9', 1300, 650, 32, WHITE)
cb.text('→ el azul, ×6', 1300 + cb.text_width('(700 ÷ 450)⁴ ≈ 5,9', 32) + 16, 648, 22, BLUE)
cb.stage('key')

# ---- spectrum bar with the 1/λ⁴ curve over it
BX0, BX1, BY0, BY1 = 1322, 1800, 892, 930
px_of = lambda l: BX0 + (l - 400) / 300 * (BX1 - BX0)
cols = [(400, 435, VIOLET), (435, 485, BLUE), (485, 520, '#a6e3dc'), (520, 565, GREEN), (565, 590, YELLOW), (590, 625, ORANGE), (625, 700, RED)]
for l0, l1, c in cols:
    m = polygon_mask(H, W, [(px_of(l0) - 5, BY0), (px_of(l1) + 5, BY0), (px_of(l1) + 5, BY1), (px_of(l0) - 5, BY1)], 1)
    cb.shade(m, c, angle=0, stick=42, pressure=0.95, overlap=0.0, overshoot=3, ragged=0.5, strength=1.0)
cb.rule(BX0 - 16, 878, BX0 - 16, 700, WHITE, width=3.2, pressure=0.8)
cb.arrow([(BX0 - 16, 706), (BX0 - 16, 682)], WHITE, width=3.2, head=12)
cb.text('intensidad dispersada', BX0 + 2, 704, 22, WHITE, pressure=0.85)
ls = np.linspace(400, 700, 30)
cb.stroke([(px_of(l), 878 - 164 * (400 / l) ** 4) for l in ls], WHITE, 4.0, 0.9)
for l, c, s in ((450, BLUE, 'azul'), (700, RED, 'rojo')):
    cb.dot(px_of(l), 878 - 164 * (400 / l) ** 4, 8.0, c)
    cb.text(s, px_of(l) + (12 if l < 700 else -2), 878 - 164 * (400 / l) ** 4 - 16, 24, c, anchor='ls' if l < 700 else 'rs')
cb.strokes([[(px_of(l), BY1 + 3), (px_of(l), BY1 + 17)] for l in (400, 500, 600, 700)], WHITE, 3.2, 0.95, 0.1, smooth=False)
for l in (400, 500, 600, 700):
    cb.text(str(l), px_of(l), BY1 + 40, 22, WHITE, anchor='ms', pressure=0.9)
cb.text('λ / nm', BX1 + 16, BY1 - 10, 20, WHITE, pressure=0.9)
cb.stage('spectrum')

# ---- 小结 box and a question for next time
RW = cb.text_width('Resumen', 36)
cb.box(92, 806, 880, 994, WHITE, width=3.8, gap=(186 - RW / 2 - 12, 186 + RW / 2 + 12))
cb.text('Resumen', 186, 818, 36, YELLOW, anchor='ms')
for i, s in enumerate(['① La luz blanca del sol mezcla todos los colores',
                       '② El aire dispersa más la luz de λ corta: I ∝ 1/λ⁴',
                       '③ La luz azul llega de todo el cielo → lo vemos azul']):
    cb.text(s, 124, 872 + i * 50, 26, WHITE)
cb.text('Piensa:', 930, 874, 30, PINK)
cb.text('¿Por qué el atardecer', 930, 920, 28, PINK)
cb.text('es rojo?', 930, 960, 28, PINK)
cb.underline(930, 930 + cb.text_width('¿Por qué el atardecer', 28), 976, PINK, width=3.4, sag=1.5)

cb.save(out, stages_dir=stages)
print('saved', out)
