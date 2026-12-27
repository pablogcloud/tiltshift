"""Wall Street Plaza, 88 Pine Street. A white 7 by 3 bay frame around wide glass,
with an open cooling tower well behind the blank band at the southwest end.

Local +X runs along Water Street to Maiden Lane. Local +Y faces Water Street.
"""
from math import cos, pi, sin
from art import glass, metal, room_window, warm, window

PLACE = dict(name="Wall Street Plaza", at=[-74.00608325, 40.70569302],
             angle=42.321, group="tower", detail=60,
             view=[-4, 0, 66, 17.75, 56, 84], anchor=[0, 0, 128],
             replace=[[0, 0, 8, 8]])

X, Y = 29.93, 12.95                 # surveyed half length and half width
TOP, ROOF, WELL = 127.92, 127.4, 119.3
SPLIT = -5.9                        # surveyed edge between roof and well
BASE, STOREY, FLOORS = 9.5, 3.66, 30
BEAM, COLUMN = 1.25, .95
SKIN = .6                           # glass sits this far behind the frame
RING = [(-X, -Y), (X, -Y), (X, Y), (-X, Y)]

WHITE = "e7e6e1"
SHADE = "cfcfca"
DARK = "343a3e"
PANE = "466577"
LOBBY = "2f4148"

# City cooling tower outlines as center x, y and size, in the local frame.
LARGE = [(-18, -4, 5.4, 7.4), (-18.1, 5.1, 5.3, 7.3)]
SMALL = [(-23.3, -10.5, 2.3, 1.6), (-12.6, -5, 1.9, 2.2), (-12.8, 3.2, 1.8, 2.4),
         (-24.7, -1, 2.5, 1.9), (-25, 1.8, 2.6, 1.7), (-18, -10.4, 2.5, 1.7)]


def strip(w, s, t, z, top, front, back, paint, lid=True, base=True):
    """A horizontal member with just the faces seen from outside."""
    m = w.model
    m.quad(w.pt(s, z, front), w.pt(t, z, front), w.pt(t, top, front), w.pt(s, top, front), paint)
    if lid:
        m.quad(w.pt(s, top, front), w.pt(t, top, front), w.pt(t, top, back), w.pt(s, top, back), paint)
    if base:
        m.quad(w.pt(s, z, back), w.pt(t, z, back), w.pt(t, z, front), w.pt(s, z, front), SHADE)


def upright(w, s, width, z, top, front, back, paint):
    m = w.model
    a, b = s-width/2, s+width/2
    m.quad(w.pt(a, z, front), w.pt(b, z, front), w.pt(b, top, front), w.pt(a, top, front), paint)
    m.quad(w.pt(a, z, back), w.pt(a, z, front), w.pt(a, top, front), w.pt(a, top, back), paint)
    m.quad(w.pt(b, z, front), w.pt(b, z, back), w.pt(b, top, back), w.pt(b, top, front), paint)


def facade(m, w, bays, special):
    step = w.length/bays
    beams = [BASE+i*STOREY for i in range(FLOORS+1)]
    for z in beams:
        strip(w, .5, w.length-.5, z-BEAM, z, -.14, -SKIN, WHITE)
    # The blank mechanical band sits between the last beam and a slim coping.
    strip(w, .5, w.length-.5, WELL, TOP-.75, -.32, -SKIN, WHITE, False, False)
    strip(w, .5, w.length-.5, TOP-.75, TOP-.2, -.14, -SKIN, WHITE)

    for i in range(1, bays):
        s = i*step
        if m.detail:                # paired flanges with a shadow slot between
            for side in (-1, 1):
                upright(w, s+side*.32, .31, .0, TOP, 0, -SKIN, WHITE)
            w.panel(s, 0, .33, TOP-.1, SHADE, -.2)
        else:
            upright(w, s, COLUMN, 0, TOP, 0, -SKIN, WHITE)
        w.box(s, TOP-.6, COLUMN, SKIN, .6, WHITE, -SKIN/2)

    for i in range(bays):
        a, b = i*step+COLUMN/2, (i+1)*step-COLUMN/2
        mid, pane = (a+b)/2, (b-a)/3
        for z in beams[:-1]:
            sill = z+.04
            paint = room_window(PANE, *w.pt(mid+1.5, sill))  # offset keeps lit rooms apart
            if paint == window(PANE):
                # Curtains leave one, two or all three panes of a room bright.
                n = 1+(i*5+round(z)*3) % 3
                w.panel(a+pane*n/2, sill, pane*n-.1, STOREY-BEAM-.1, paint, -SKIN+.1)
        if m.detail:
            for j in (1, 2):
                w.panel(a+j*pane, BASE, .07, WELL-BASE-BEAM, DARK, -SKIN+.14)
                w.panel(a+j*pane, WELL, .05, TOP-.75-WELL, SHADE, -.28)
            for z in beams:
                for s in (a+.85, b-.85):     # web stiffeners near each column
                    upright(w, s, .09, z-BEAM+.12, z-.1, -.02, -.14, SHADE)
        entrance(m, w, i, a, b, special.get(i))


def entrance(m, w, i, a, b, kind):
    mid, width = (a+b)/2, b-a
    pane = width/3
    head = BASE-BEAM
    if kind is None:
        w.panel(mid, 4.25, width, .28, DARK, -SKIN+.16)
        if i % 3 == 1:
            w.panel(a+pane*.5, 4.7, pane*.5, head-5.1, warm("5b625b"), -SKIN+.1)
    else:
        strip(w, a, b, 3.75, 5, -.14, -SKIN, WHITE)
        if m.detail:
            for s in (a+.85, b-.85):
                upright(w, s, .09, 3.87, 4.9, -.02, -.14, SHADE)
    if kind == "door":
        w.panel(mid, .3, width-.3, 3.3, warm("66675b"), -SKIN+.1)
        w.box(mid, 0, 3, .5, 2.95, DARK, -.42)
        w.panel(mid, .1, 2.4, 2.5, warm("8a7a5c"), -.12)
        if m.detail:
            for s in (-.4, .4):
                w.panel(mid+s, .1, .07, 2.5, metal("b9bdbd"), -.08)
            for s in (-1, 1):
                w.panel(mid+s*pane, .75, pane-.6, .45, DARK, -SKIN+.16)
    elif kind == "louver":
        w.panel(mid, .3, width, 3.45, "8d8f8d", -SKIN+.1)
        if m.detail:
            for j in range(8):
                w.panel(mid+.8, .6+j*.38, width-2.2, .15, "5f6362", -SKIN+.15)
    elif kind == "garage":
        w.panel(mid, .05, width, 3.7, "a9a8a1", -SKIN+.1)
        w.panel(a+1.1, .05, 2, 3.5, "393d3e", -SKIN+.15)
    if kind is None and m.detail:
        w.panel(mid, .75, width, .5, DARK, -SKIN+.16)
        for j in (1, 2):
            w.panel(a+j*pane, .4, .07, head-.4, DARK, -SKIN+.14)


def corner(m, x, y):
    """The heavier corner post, notched on its outer edge."""
    sx, sy = (1 if x > 0 else -1), (1 if y > 0 else -1)
    c = 1.05
    ring = [(0, 0), (c, 0), (c, c), (0, c)] if not m.detail else \
        [(.22, .22), (.22, 0), (c, 0), (c, c), (0, c), (0, .22)]
    ring = [(x-sx*u, y-sy*v) for u, v in ring]
    if sx*sy < 0:
        ring = ring[::-1]
    m.prism(ring, 0, TOP, WHITE)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .45, "bdbfba", 16 if m.detail else 8, cap="30373b")
    if m.detail:
        for i in range(6):
            t = pi*i/3
            u, v = cos(t), sin(t)
            p, q = .16*r, .92*r
            k = .13*r
            m.quad((x+u*p+v*k, y+v*p-u*k, z+.5), (x+u*q+v*k, y+v*q-u*k, z+.5),
                   (x+u*q-v*k, y+v*q+u*k, z+.5), (x+u*p-v*k, y+v*p+u*k, z+.5), "8e9596")
        m.column(x, y, z+.45, .2*r, .12, "b7bcbb", 8)


def rooftop(m):
    ix, iy = X-SKIN, Y-SKIN
    roof = [(SPLIT, -iy), (ix, -iy), (ix, iy), (SPLIT, iy)]
    well = [(-ix, -iy), (SPLIT, -iy), (SPLIT, iy), (-ix, iy)]
    m.cap(roof, ROOF, "b7ac9b")
    m.cap(well, WELL, "8f8778")
    # Inside faces of the screen and the end wall of the enclosed plant.
    m.sides(well[::-1], WELL, well[::-1], ROOF, "a9aaa5")
    for path in ([(-ix, iy), (-ix, -iy)], [(-ix, -iy), (ix, -iy)],
                 [(ix, -iy), (ix, iy)], [(ix, iy), (-ix, iy)]):
        (a, b), (c, d) = path
        m.quad((c, d, ROOF), (a, b, ROOF), (a, b, TOP-.2), (c, d, TOP-.2), SHADE)

    # Window washing track carried around the three open sides of the well.
    r = 2.35
    steel = metal("a8adad")
    rail = [(SPLIT, -Y+r), (-X+r, -Y+r), (-X+r, Y-r), (SPLIT, Y-r)]
    for a, b in zip(rail, rail[1:]):
        m.beam((*a, ROOF-.25), (*b, ROOF-.25), .16, steel, 4)
    n = 7 if m.detail else 3
    for i in range(n):
        x = SPLIT-1.5-(X-r+SPLIT-1.5)*i/(n-1)
        for s in (-1, 1):
            m.beam((x, s*iy, ROOF-.25), (x, s*(Y-r), ROOF-.25), .11, steel, 4)
        y = (Y-r)*(2*i/(n-1)-1)
        m.beam((-ix, y, ROOF-.25), (-X+r, y, ROOF-.25), .11, steel, 4)

    for x, y, w, d in LARGE:
        m.box(x, y, WELL, w, d, 4.5, "c4c2b8", bottom=False)
        for s in (-1, 1):
            fan(m, x, y+s*d*.235, WELL+4.5, 1.55)
        if m.detail:
            for s in (-1, 1):
                m.box(x+s*w/2, y, WELL+.5, .12, d-.8, 2.6, "676e6e", bottom=False)
    for x, y, w, d in SMALL:
        m.box(x, y, WELL, w, d, 2.8, "b5b6af", bottom=False)
        fan(m, x, y, WELL+2.8, .64)

    # Low roof slab, hatches and access rig on the enclosed northeast part.
    m.box(12, 0, ROOF, 17.5, 9, .75, "a59c8d", top="c5bbab", bottom=False)
    for x, y, w, d in [(17.5, 8, 3.6, 2.9), (18.4, -8, 1.6, 1.6),
                       (15.3, -8.1, 1.5, 1.5), (12, -8.1, 3, 2)]:
        m.box(x, y, ROOF, w, d, .28, "5c6264", bottom=False)
    m.box(-2.8, 5.6, ROOF, 1.6, 6.2, 1, "7d8484", bottom=False)
    m.box(-2.8, 7.2, ROOF+1, 1.2, 1.7, .8, "9aa09f", bottom=False)
    m.beam((-2.8, 7, ROOF+1.7), (-2.8, 1.2, ROOF+1.5), .16, steel, 4)
    m.column(5, -5.7, ROOF, .75, .75, metal("c5c9c8"), 10 if m.detail else 6)
    for x, y in [(6, 5.2), (19.8, 5.1), (21.3, -2.4), (5, -4.9 + 1)]:
        m.beam((x, y, ROOF), (x, y, ROOF+2.2), .06, steel, 4)
    if m.detail:
        # Curb and paired track around the perimeter of the main roof.
        for inset in (1.35, 2.35):
            a, b, c = SPLIT+.6, X-inset, Y-inset
            k = 1.6
            path = [(a+k, -c), (b-k, -c), (b, -c+k), (b, c-k), (b-k, c), (a+k, c), (a, c-k), (a, -c+k)]
            for p, q in zip(path, path[1:]+path[:1]):
                m.beam((*p, ROOF+.08), (*q, ROOF+.08), .09, "6d6961", 4)


def build(m):
    # One dark glass volume runs behind the frame. Lit rooms sit just in front.
    inner = [(-X+SKIN, -Y+SKIN), (X-SKIN, -Y+SKIN), (X-SKIN, Y-SKIN), (-X+SKIN, Y-SKIN)]
    m.prism(inner, 0, BASE-.5, glass(LOBBY), cap=False)
    m.prism(inner, BASE-.5, WELL-.4, glass(PANE), cap=False)
    m.prism([(x*.997, y*.993) for x, y in RING], -.5, .32, "77787a")
    front, maiden, water, pine = m.walls(RING)
    facade(m, front, 7, {3: "louver", 4: "garage", 5: "louver"})
    facade(m, maiden, 3, {})
    facade(m, water, 7, {1: "lobby", 2: "door", 3: "door"})
    facade(m, pine, 3, {})
    for x, y in RING:
        corner(m, x, y)
    rooftop(m)
