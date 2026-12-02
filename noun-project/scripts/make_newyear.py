"""Generate the 'New Year & Year-end' glyph icon set (12 SVGs) as AI drafts for hand editing."""
import math, os, sys
from iconlib import *
OUT = sys.argv[1] if len(sys.argv) > 1 else "icons"
os.makedirs(OUT, exist_ok=True)
S = lambda n, g: save(n, g, OUT)

def star(cx, cy, R, r, n=5, rot=-90):
    pts = []
    for i in range(n * 2):
        a = math.radians(rot + i * 180 / n); rr = R if i % 2 == 0 else r
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    return Polygon(pts)

def ring(cx, cy, R, w):
    return Point(cx, cy).buffer(R).difference(Point(cx, cy).buffer(R - w))


def ellipse(cx, cy, rx, ry):
    return affinity.scale(Point(cx, cy).buffer(1), rx, ry)

def bowr(cx, cy, s=1):
    loops = unary_union([affinity.rotate(affinity.scale(Point(cx+dx*s, cy).buffer(6*s), 1.3, 0.7), a, origin=(cx+dx*s, cy)) for dx, a in ((-8, 20), (8, -20))])
    return unary_union([loops, Point(cx, cy).buffer(3.4*s)])

# 01 Calendar (new page, first day circled)
page = box(14, 20, 86, 88).buffer(4, join_style=1)
head_cut = box(10, 38, 90, 40.4)
cells = unary_union([box(22+c*13, 46+r*12, 30+c*13, 52+r*12) for r in range(3) for c in range(5) if not (r == 0 and c == 0)])
mark = ring(26, 49, 7.5, 2.4)
rings_ = unary_union([box(x-2.6, 10, x+2.6, 28).buffer(1.2) for x in (32, 68)])
cal = page.difference(head_cut).difference(cells).difference(Point(26, 49).buffer(7.5)).union(mark).union(Point(26, 49).buffer(3))
S("01_new_year_calendar", layer([cal, rings_], 1.8))

# 02 Midnight clock
face = ring(50, 54, 36, 6)
ticks = unary_union([affinity.rotate(box(48.6, 22, 51.4, 28 if k % 3 else 31), k * 30, origin=(50, 54)) for k in range(12)])
hands = unary_union([stem([(50, 54), (50, 30)], 4), stem([(50, 54), (52, 38)], 5.5)])
spark = star(84, 16, 9, 2.4, n=4, rot=0)
S("02_midnight_clock", unary_union([face, ticks, hands, Point(50, 54).buffer(4.5), spark]))

# 03 Sunrise (haedoji)
sun = Point(50, 62).buffer(22).intersection(box(0, 0, 100, 62))
rays = unary_union([affinity.rotate(stem([(50, 32), (50, 24)], 4), a, origin=(50, 62)) for a in (-80, -54, -27, 0, 27, 54, 80)])
waves = unary_union([LineString([(x, 70 + 6*j + 2*math.sin((x)/5)) for x in range(10, 91, 2)]).buffer(1.8) for j in range(3)])
S("03_sunrise", unary_union([sun, rays, waves, box(10, 61, 90, 64.4)]))

# 04 Sheep (2027 Year of the Sheep)
wool = unary_union([Point(x, y).buffer(r) for x, y, r in ((36, 50, 11), (50, 46, 12), (64, 50, 11), (40, 62, 11), (56, 63, 11), (68, 60, 9), (30, 58, 8))])
headp = ellipse(22, 48, 8, 10)
ear = affinity.rotate(ellipse(14, 42, 6, 2.6), 30, origin=(14, 42))
legs = unary_union([box(x, 66, x+5, 86).buffer(0.8) for x in (36, 46, 56, 64)])
eye = Point(20, 46).buffer(1.6)
S("04_year_of_sheep", layer([legs, wool, unary_union([headp, ear]).difference(eye)], 1.8))

# 05 Lucky pouch (bokjumeoni)
pouch = Polygon(qbez((34, 40), (8, 66), (24, 86)) + [(76, 86)] + qbez((76, 86), (92, 66), (66, 40))[1:]).buffer(3, join_style=1)
neck = Polygon([(36, 26), (64, 26), (68, 40), (32, 40)]).buffer(1)
top = unary_union([ellipse(42, 22, 8, 5), ellipse(58, 22, 8, 5)])
tie = box(28, 38, 72, 44).buffer(1.5)
knot = unary_union([Point(50, 41).buffer(4.5), stem([(48, 44), (42, 58)], 2.4), stem([(52, 44), (58, 58)], 2.4)])
pattern = unary_union([ring(50, 68, 9, 2.2), box(40, 67, 60, 69.2), box(49, 58, 51.2, 78)]).intersection(Point(50, 68).buffer(9))
body5 = pouch.difference(pattern).difference(ring(50, 68, 12, 1.6))
S("05_lucky_pouch", layer([unary_union([top, neck]), body5, tie, knot], 1.6))

# 06 Yutnori sticks
def yut(cx, cy, rot, marked):
    st = box(cx - 4, cy - 32, cx + 4, cy + 32).buffer(3, join_style=1)
    if marked:  # flat side: three X marks
        xs = unary_union([unary_union([LineString([(cx - 3, y - 3), (cx + 3, y + 3)]).buffer(1.1),
                                       LineString([(cx - 3, y + 3), (cx + 3, y - 3)]).buffer(1.1)]) for y in (cy - 16, cy, cy + 16)])
        st = st.difference(xs)
    else:       # round side: a long highlight groove
        st = st.difference(box(cx - 1, cy - 24, cx + 1, cy + 24).buffer(0.4))
    return affinity.rotate(st, rot, origin=(cx, cy))
sticks = [yut(22, 52, -10, True), yut(40, 48, -3, False), yut(60, 48, 3, True), yut(78, 52, 10, False)]
S("06_yutnori", layer(sticks, 1.8))

# 07 Fireworks
burst = []
for k in range(12):
    a = k * 30
    burst.append(affinity.rotate(stem([(42, 26), (42, 10)], 3.2), a, origin=(42, 42)))
    burst.append(affinity.rotate(Point(42, 6).buffer(2.4), a + 15, origin=(42, 42)))
small = [affinity.rotate(stem([(76, 66), (76, 58)], 2.6), k * 45, origin=(76, 72)) for k in range(8)]
sparkle = star(24, 80, 9, 2.6, n=4, rot=0)
S("07_fireworks", unary_union(burst + small + [Point(42, 42).buffer(4), sparkle, star(84, 30, 6, 1.8, n=4, rot=0)]))

# 08 Champagne toast
def flute(cx, rot):
    glass = Polygon(qbez((cx - 9, 20), (cx - 10, 52), (cx, 54)) + qbez((cx, 54), (cx + 10, 52), (cx + 9, 20))[1:]).buffer(0)
    glass = glass.difference(LineString([(cx - 7, 30), (cx + 7, 30)]).buffer(1.2))
    bubbles = unary_union([Point(cx - 2, 40).buffer(1.4), Point(cx + 2.5, 45).buffer(1.1)])
    g = unary_union([glass.difference(bubbles), box(cx - 1.6, 52, cx + 1.6, 78), ellipse(cx, 80, 10, 3)])
    return affinity.rotate(g, rot, origin=(cx, 78))
clink = unary_union([affinity.rotate(stem([(50, 10), (50, 3)], 2.6), a, origin=(50, 16)) for a in (-40, 0, 40)])
S("08_champagne_toast", unary_union([layer([flute(32, 8), flute(68, -8)], 1.8), clink]))

# 09 Party popper
cone = Polygon([(16, 88), (36, 46), (58, 68)]).buffer(1.5, join_style=1)
stripes9 = unary_union([affinity.rotate(box(10, 58 + k*10, 70, 60.2 + k*10), -45, origin=(37, 67)) for k in range(-1, 3)]).intersection(cone.buffer(-2.5))
confetti = unary_union([affinity.rotate(box(x, y, x + 7, y + 3), a, origin=(x, y)) for x, y, a in ((56, 22, 30), (74, 34, -20), (66, 50, 60), (44, 30, -50), (82, 56, 10))] +
                       [Point(x, y).buffer(2.4) for x, y in ((52, 40), (70, 18), (86, 42), (60, 58))] +
                       [star(80, 14, 6, 2, n=4, rot=0)] +
                       [LineString([(40, 40), (42, 30), (36, 22), (40, 12)]).buffer(1.6, cap_style=1)])
S("09_party_popper", unary_union([cone.difference(stripes9), confetti]))

# 10 Hourglass (countdown)
frame = unary_union([box(22, 8, 78, 16).buffer(1.5), box(22, 84, 78, 92).buffer(1.5), box(26, 16, 30, 84), box(70, 16, 74, 84)])
glass10 = Polygon(qbez((34, 16), (34, 40), (49, 50)) + qbez((51, 50), (66, 40), (66, 16))[1:] + [(66, 16)]).buffer(0)
glass10 = unary_union([glass10, affinity.scale(glass10, 1, -1, origin=(50, 50))])
shell = glass10.difference(glass10.buffer(-2.4))
sand_top = glass10.intersection(box(0, 32, 100, 48))
sand_bot = glass10.intersection(Polygon([(30, 84), (50, 66), (70, 84)]))
S("10_countdown_hourglass", unary_union([frame, shell, sand_top, sand_bot, box(49.2, 48, 50.8, 70)]))

# 11 Korean shield kite (bangpae-yeon)
kite = box(22, 12, 78, 72).buffer(2, join_style=1)
hole = Point(50, 40).buffer(9)
frame11 = unary_union([LineString([(22, 12), (78, 72)]).buffer(1), LineString([(78, 12), (22, 72)]).buffer(1),
                       LineString([(50, 12), (50, 72)]).buffer(1), LineString([(22, 26), (78, 26)]).buffer(1)])
top_band = box(22, 12, 78, 20)
kite = kite.difference(frame11).difference(hole).union(top_band.intersection(kite)).union(ring(50, 40, 11, 2))
tails = unary_union([LineString([(x0, 72)] + [(x0 + 4 * math.sin(t / 2.2) * d, 72 + t * 3) for t in range(1, 8)]).buffer(1.8, cap_style=1)
                     for x0, d in ((30, 1), (70, -1))])
string = LineString([(50, 72), (60, 86), (82, 94)]).buffer(1.1, cap_style=1)
S("11_shield_kite", unary_union([kite, tails, string]))

# 12 New Year money envelope (sebaetdon)
env = box(14, 26, 86, 84).buffer(3, join_style=1)
flap = Polygon([(14, 28), (86, 28), (50, 58)])
envg = env.difference(flap.buffer(1.6)).union(flap.difference(box(0, 0, 100, 27)))
seal = unary_union([Point(50, 58).buffer(10)])
flower = unary_union([Point(50 + math.cos(math.radians(a)) * 4.4, 58 + math.sin(math.radians(a)) * 4.4).buffer(3) for a in range(0, 360, 72)])
S("12_new_year_envelope", envg.difference(seal.buffer(1.6)).union(seal.difference(flower.difference(Point(50, 58).buffer(1.8)))))
print("ok")
