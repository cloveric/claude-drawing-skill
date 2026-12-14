"""Ejemplo (pizarra): ¿Interés simple o compuesto? — una pizarra de clase pensada para vídeos con cifras y
comparaciones: el título con «compuesto» en tiza amarilla, el planteamiento (10.000 € al 5 % anual), las dos fórmulas,
una tabla con lo que vale el dinero a 10, 20 y 30 años, un gráfico de barras a tiza (azul = simple, amarillo =
compuesto) con la diferencia final rodeada, un recuadro con la idea clave y una advertencia. Detrás, restos borrados
de una clase anterior y polvo de tiza; marco de madera, repisa con tizas y borrador. Sin modelo de imagen.

Cifras: simple = 10.000 · (1 + 0,05 · n); compuesto = 10.000 · 1,05ⁿ (redondeado al euro).
python3 pizarra_interes_compuesto.py [salida.png] [--stages CARPETA]
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
import numpy as np
from chalk import Chalkboard, WHITE, YELLOW, PINK, BLUE, RED, GREEN
from core import polygon_mask

out = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else 'pizarra_interes_compuesto.png'
stages = sys.argv[sys.argv.index('--stages') + 1] if '--stages' in sys.argv else None

C, R = 10000, 0.05
YEARS = (10, 20, 30)
simple = {n: round(C * (1 + R * n)) for n in YEARS}
compound = {n: round(C * (1 + R) ** n) for n in YEARS}
eur = lambda v: f'{v:,}'.replace(',', '.') + ' €'                       # 43219 -> '43.219 €'

cb = Chalkboard(1920, 1080, seed=5)
W, H = cb.W, cb.H

# ---- la pizarra tal como quedó: restos de la clase anterior, pasadas de borrador, polvo
cb.slate()
with cb.erased(keep=0.3, angle=-2):
    cb.text('Porcentajes', 1300, 250, 44)
    cb.text('25 % de 80 = 20', 1240, 640, 36)
    cb.text('IVA 21 %', 300, 760, 40)
for pts, w, st in [([(40, 320), (900, 300), (1880, 330)], 150, 0.5),
                   ([(60, 700), (960, 720), (1880, 680)], 150, 0.45)]:
    cb.swipe(pts, w, st, haze=0.05)
cb.smudge(1500, 880, 220, 80, rot=8, strength=0.5)
cb.dust()
cb.stage('slate')

cb.frame()
TY = cb.tray_y
cb.crumbs(160, 1820, 16)
cb.chalk_stick(262, TY, 94, WHITE, rot=-1.2)
cb.chalk_stick(372, TY, 58, YELLOW, rot=1.6, worn='left')
cb.chalk_stick(462, TY, 78, BLUE, rot=-0.5)
cb.eraser(1670, TY + 2)
cb.stage('frame')

# ---- título
x = 104
for seg, col in [('¿Interés simple o ', WHITE), ('compuesto', YELLOW), ('?', WHITE)]:
    cb.text(seg, x, 164, 76, col)
    x += cb.text_width(seg, 76)
cb.underline(106, x + 6, 190, YELLOW, width=5.5, double=True)
TW = cb.text_width('Finanzas personales', 28)
cb.text('Finanzas personales', 1846 - 18 - TW / 2, 158, 28, PINK, anchor='ms')
cb.box(1846 - TW - 36, 124, 1850, 174, PINK, width=3.0, pressure=0.8)
cb.stage('title')

# ---- planteamiento y fórmulas
cb.text('10.000 € al 5 % anual', 110, 286, 46)
cb.text('Simple:', 110, 352, 32, BLUE)
cb.text('C · (1 + r · n)', 340, 352, 34)
cb.text('Compuesto:', 110, 410, 32, YELLOW)
cb.text('C · (1 + r)ⁿ', 340, 410, 34)
cb.text('C = capital   r = 5 %   n = años', 110, 452, 22, WHITE, pressure=0.85)
cb.stage('formulas')

# ---- tabla
COLX = (190, 470, 760)
for x, t, col in zip(COLX, ('Años', 'Simple', 'Compuesto'), (WHITE, BLUE, YELLOW)):
    cb.text(t, x, 530, 28, col, anchor='ms')
cb.rule(110, 548, 880, 550, WHITE, width=3.4)
cb.line(330, 500, 332, 730, WHITE, width=2.6, pressure=0.6)
cb.line(610, 500, 612, 730, WHITE, width=2.6, pressure=0.6)
for i, n in enumerate(YEARS):
    y = 600 + i * 56
    cb.text(str(n), COLX[0], y, 32, anchor='ms')
    cb.text(eur(simple[n]), COLX[1], y, 32, anchor='ms')
    cb.text(eur(compound[n]), COLX[2], y, 32, YELLOW if n == 30 else WHITE, anchor='ms')
cb.loop(COLX[2] + 2, 600 + 2 * 56 - 11, 118, 30, YELLOW, width=4.0, rot=-2)
cb.stage('table')

# ---- gráfico de barras
cb.line(960, 250, 964, 840, WHITE, width=2.6, pressure=0.45)
GX0, GX1, GY0, GY1, VMAX = 1100, 1840, 330, 800, 45000
py = lambda v: GY1 - v / VMAX * (GY1 - GY0)
cb.rule(GX0, GY1, GX1, GY1 + 2, WHITE, width=3.6)
cb.rule(GX0, GY1, GX0 - 2, GY0 - 20, WHITE, width=3.2)
for v in (10000, 20000, 30000, 40000):
    cb.line(GX0 - 10, py(v), GX0 + 6, py(v), WHITE, width=2.6, pressure=0.7)
    cb.text(f'{v // 1000}.000', GX0 - 18, py(v) + 7, 20, WHITE, anchor='rs', pressure=0.85)
cb.text('€', GX0 - 18, GY0 - 14, 22, WHITE, anchor='rs', pressure=0.85)
for k, n in enumerate(YEARS):
    cx = 1260 + k * 230
    for (x0, x1, v, col) in ((cx - 84, cx - 10, simple[n], BLUE), (cx + 10, cx + 84, compound[n], YELLOW)):
        m = polygon_mask(H, W, [(x0, py(v)), (x1, py(v)), (x1, GY1), (x0, GY1)], 1)
        cb.shade(m, col, angle=8, stick=30, pressure=0.6, overlap=0.2, strength=0.85)
        cb.box(x0, py(v), x1, GY1, col, width=2.8, pressure=0.85, overshoot=4)
        cb.text(f'{v / 1000:.1f}'.replace('.', ',') + ' k', (x0 + x1) / 2, py(v) - 12, 19, col, anchor='ms')
    cb.text(f'{n} años', cx, GY1 + 36, 24, WHITE, anchor='ms')
cb.box(1110, 268, 1132, 290, BLUE, width=2.6); cb.text('simple', 1144, 288, 22, BLUE)
cb.box(1250, 268, 1272, 290, YELLOW, width=2.6); cb.text('compuesto', 1284, 288, 22, YELLOW)
cb.stage('chart')

# ---- la diferencia, rodeada
diff = compound[30] - simple[30]
top30 = py(compound[30])
cb.loop(1260 + 2 * 230 + 47, top30 - 18, 56, 24, YELLOW, width=4.0, rot=-6)
cb.text(f'+{eur(diff)}', 1300, 396, 40, YELLOW)
cb.text('más que con interés simple', 1300, 430, 22, YELLOW, pressure=0.9)
cb.arrow([(1560, 384), (1630, 352), (1680, top30 - 22)], YELLOW, width=3.6, head=14)
cb.stage('key')

# ---- idea clave y advertencia
RW = cb.text_width('Idea clave', 32)
cb.box(92, 806, 900, 994, WHITE, width=3.8, gap=(214 - RW / 2 - 12, 214 + RW / 2 + 12))
cb.text('Idea clave', 214, 818, 32, YELLOW, anchor='ms')
for i, s in enumerate(['El compuesto gana intereses sobre los intereses:',
                       'cuanto más tiempo pasa, más se nota la diferencia.']):
    cb.text(s, 124, 880 + i * 48, 25, WHITE)
cb.text('Ojo: sin impuestos ni inflación', 930, 900, 26, PINK)
cb.text('(5 % fijo todos los años)', 930, 940, 22, PINK, pressure=0.85)

cb.save(out, stages_dir=stages)
print('saved', out)
