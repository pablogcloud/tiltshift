"""The former Lord's Court Building: two street fronts wrapped around a light court.

Local metres from the survey anchor, with east and north on the axes."""
from math import atan2, hypot
from art import ashlar, brick, ceramic, glass, lit, metal, room_window, warm

PLACE = dict(name="40 Exchange Place", at=[-74.0102311, 40.7057097], angle=0,
             group="building", detail=80, view=[6, 2, 56, 18.45, 43, -117],
             anchor=[8, 4, 84], replace=[[0, 0, 8, 8]])

# Survey outline, counterclockwise. The first three corners carry the street fronts.
SOUTH, CORNER, NORTH = (19.39, -13.25), (24.21, 7.99), (-6.12, 22.93)
REAR = [(-14.35, 6.22), (-12.96, 5.54), (-14.53, 2.36), (-4.52, -2.56), (-3.15, .22),
        (3.93, -3.27), (2.9, -7.42), (-35.56, -8.09), (-33.86, -16.87), (-13.16, -14.71)]
ROOF = 82.84

STONE = ashlar("dcd0b8")
TRIM = "e2d7c0"
BRICK = brick("d6c5a6")
FIELD = "cdbc9d"
SPANDREL = "d0c0a2"
TERRA = ceramic("b7a383")
COURT = brick("c3b294")
BRONZE = metal("454a43")
PATINA = metal("6d8f7e")
BLACK = "2b2a2c"
PANE = "4c5a63"
DARK = glass("46535b")
SHOP = warm("8a6d4a")


def shifted(out):
    """The two street lines moved sideways, mitred where they meet."""
    lines = []
    for a, b in ((SOUTH, CORNER), (CORNER, NORTH)):
        n = hypot(b[0]-a[0], b[1]-a[1])
        dx, dy = (b[0]-a[0])/n, (b[1]-a[1])/n
        lines.append(((a[0]+dy*out, a[1]-dx*out), (b[0]+dy*out, b[1]-dx*out), (dx, dy)))
    (a, b, d), (p, q, e) = lines
    t = ((p[0]-a[0])*e[1]-(p[1]-a[1])*e[0])/(d[0]*e[1]-d[1]*e[0])
    return a, (a[0]+t*d[0], a[1]+t*d[1]), q


INSET = .42
CORE = shifted(-INSET)


def belt(m, z, h, out, tint, under=0.):
    """A mitred course around both fronts. A positive `under` slopes its soffit."""
    back, face, foot = shifted(-INSET), shifted(out), shifted(out-under)
    for i in (0, 1):
        m.quad((*foot[i], z), (*foot[i+1], z), (*face[i+1], z+h), (*face[i], z+h), tint)
        m.quad((*face[i], z+h), (*face[i+1], z+h), (*back[i+1], z+h), (*back[i], z+h), tint)
        m.quad((*back[i], z), (*back[i+1], z), (*foot[i+1], z), (*foot[i], z), tint)
    m.quad((*back[0], z), (*foot[0], z), (*face[0], z+h), (*back[0], z+h), tint)
    m.quad((*foot[2], z), (*back[2], z), (*back[2], z+h), (*face[2], z+h), tint)


def slab(w, s, z, width, h, out, tint, top=False, bottom=False):
    """A shallow block on the facade with no hidden back."""
    a, b = s-width/2, s+width/2
    for p, q, o, r in ((a, b, out, out), (a, a, 0, out), (b, b, out, 0)):
        w.model.quad(w.pt(p, z, o), w.pt(q, z, r), w.pt(q, z+h, r), w.pt(p, z+h, o), tint)
    if top:
        w.model.quad(w.pt(a, z+h, out), w.pt(b, z+h, out), w.pt(b, z+h), w.pt(a, z+h), tint)
    if bottom:
        w.model.quad(w.pt(a, z), w.pt(b, z), w.pt(b, z, out), w.pt(a, z, out), tint)


# Sill height and glass height for each storey of the brick tower.
STOREYS = [(15.45+4*i, 2.35, 'pair') for i in range(9)]
STOREYS += [(52.45, 1.65, 'pair'), (55.75, 2.75, 'pair'), (59.15, 2.95, 'arch')]
STOREYS += [(64.95+3.75*i, 2.15, 'pair') for i in range(4)] + [(79.95, .95, 'attic')]


def front(m, w, bays, end):
    step = (w.length-2*end)/bays
    centres = [end+step*(i+.5) for i in range(bays)]
    pier = 1.24
    # Unbroken vertical piers give the tower its rhythm.
    slab(w, (end+pier/2)/2, 14.6, end+pier/2, ROOF-15.6, INSET, BRICK)
    slab(w, w.length-(end+pier/2)/2, 14.6, end+pier/2, ROOF-15.6, INSET, BRICK)
    for i in range(1, bays):
        slab(w, end+step*i, 14.6, pier, ROOF-15.6, INSET, BRICK)
        if m.detail:
            slab(w, end+step*i, 61.0, pier+.16, 1.25, INSET+.1, TERRA, bottom=True)
    opening = step-pier
    for level, (z, h, kind) in enumerate(STOREYS):
        for s in centres:
            wide = opening/2-.24
            if not m.detail and kind != 'arch':
                w.panel(s, z, opening-.12, h, DARK, .08)
            for side in (-1, 1):
                u = s+side*(wide/2+.2)
                paint = room_window(PANE, *w.pt(u, z))
                if kind == 'arch':
                    w.arch(u, z, wide, h, paint, .1, 8 if m.detail else 4)
                elif m.detail or paint[1] == 67:
                    w.panel(u, z, wide, h, paint, .1)
                if m.detail and kind == 'pair':
                    w.panel(u, z+h*.5, wide, .09, BRONZE, .13)
            if m.detail:
                if kind != 'attic':
                    slab(w, s, z, .34, h if kind == 'pair' else h-wide/2,
                         .27, TERRA if level%2 else TRIM)
                slab(w, s, z-.24, opening, .24, .34, TRIM, top=True, bottom=True)
                if kind == 'pair':
                    below = 1.0
                    slab(w, s, z-.24-below, opening, below, .17, SPANDREL)


def street_base(m, w, bays, end, william):
    step = (w.length-2*end)/bays
    pier = 1.3
    edge = end+pier/2
    slab(w, edge/2, 0, edge, 10.1, INSET, STONE)
    slab(w, w.length-edge/2, 0, edge, 10.1, INSET, STONE)
    slab(w, edge/2, 10.1, edge, 4.5, INSET, STONE)
    slab(w, w.length-edge/2, 10.1, edge, 4.5, INSET, STONE)
    for i in range(1, bays):
        s = end+step*i
        slab(w, s, 0, pier, 14.6, INSET, STONE)
        if m.detail:
            slab(w, s, 0, pier+.16, 1.0, INSET+.1, TRIM, top=True)
            slab(w, s, 4.35, pier+.1, .95, INSET+.08, TERRA, top=True, bottom=True)
    for i in range(bays):
        s, wide = end+step*(i+.5), step-pier
        black = william and i == 2
        entry = not william and i in (4, 5)
        if black:
            # A later black stone shopfront fills the middle William Street bay.
            slab(w, s, 0, step-.1, 9.95, INSET+.09, BLACK)
            w.panel(s, .25, 1.75, 4.1, SHOP, INSET+.13)
            w.panel(s, 6.35, 1.7, 2.2, DARK, INSET+.13)
        else:
            w.panel(s, .55, wide-.1, 3.75, lit("ffe2b0") if entry else SHOP, .08)
            slab(w, s, 4.45, wide, 1.75, .3, TRIM, top=True, bottom=True)
            z = 6.4
            w.panel(s, z, wide-.2, 3.2, room_window(PANE, *w.pt(s, z)), .08)
            if m.detail:
                slab(w, s, 0, wide, .5, .22, BLACK, top=True)
                w.panel(s, 3.5, wide-.1, .1, BRONZE, .13)
                w.panel(s, .55, .1, 3.75, BRONZE, .12)
                w.panel(s, z, .13, 3.2, BRONZE, .12)
                w.panel(s, z+1.6, wide-.2, .11, BRONZE, .13)
                if not entry:
                    # Blank fascia, without shop names.
                    slab(w, s, 4.3, wide-.15, .6, .46, "3b3936", bottom=True, top=True)
        z = 11.35
        w.panel(s, z, wide-.3, 2.35, room_window(PANE, *w.pt(s, z)), .08)
        slab(w, s, 13.8, wide, .8, .3, STONE, bottom=True)
        if m.detail:
            w.panel(s, z, .13, 2.35, BRONZE, .12)
            w.panel(s, z+1.2, wide-.3, .1, BRONZE, .13)
            slab(w, s, z-.2, wide, .2, .3, TRIM, top=True)
    if not william:
        # The entrance marquee is a plain illuminated canopy.
        s = end+step*5
        slab(w, s, 4.35, step*2-.4, .5, 2.1, TRIM, top=True)
        w.model.quad(w.pt(s-step+.3, 4.34), w.pt(s+step-.3, 4.34),
                     w.pt(s+step-.3, 4.34, 2.0), w.pt(s-step+.3, 4.34, 2.0), lit("ffdca0"))


def quiet_wall(m, a, b, bays, first=0):
    """Plain brick faces around the court and above the southern neighbour."""
    w = m.wall(a, b)
    for floor in range(first, 19):
        z = 6.4+4.02*floor
        for i in range(bays):
            s = w.length*(i+.5)/bays
            w.panel(s, z, 1.55, 2.05, room_window(PANE, *w.pt(s, z)), .06)
            if m.detail:
                w.panel(s, z-.2, 1.8, .2, TRIM, .08)
                w.panel(s, z+1.0, 1.55, .08, BRONZE, .09)


def rooftop(m):
    turn = atan2(NORTH[1]-CORNER[1], NORTH[0]-CORNER[0])
    deck = ROOF-.5
    plant = brick("b9aa90")
    m.box(-2.6, 3.9, deck, 7.4, 6.2, 4.9, plant, turn, "8f8a80", False)
    m.box(1.9, .2, deck, 4.2, 4.2, 3.4, plant, turn, "77736c", False)
    m.box(7.2, .4, deck, 3.3, 3.0, 3.1, plant, turn, "77736c", False)
    if m.detail:
        m.box(-1.3, 3.7, deck+4.9, .8, 3.4, .45, metal("a9adab"), turn)
        for x, y in ((-25, -12.5), (-13.5, -11.2), (-10.8, -11.2)):
            m.box(x, y, deck, 2.4, 1.8, 1.25, metal("9ca09d"), .02)
    # One conical tank and one flat covered tank stand beside the lift houses.
    for x, y, r, z, h, cone in ((3.6, 3.0, 1.75, 3.7, 3.3, 1.2),
                                (6.1, -5.2, 2.3, 1.3, 3.3, .25)):
        if m.detail:
            for sx in (-1, 1):
                for sy in (-1, 1):
                    m.beam((x+sx*r*.6, y+sy*r*.6, deck), (x+sx*r*.6, y+sy*r*.6, deck+z),
                           .11, BRONZE, 4)
        else:
            m.column(x, y, deck, .5, z, BRONZE, 4, cap=False)
        n = 16 if m.detail else 8
        m.column(x, y, deck+z, r, h, "8b745a", n, cap=False)
        m.column(x, y, deck+z+h, r+.1, cone, metal("b4b8b5") if cone > 1 else "b09a76",
                 n, upper=.05 if cone > 1 else r-.1)
        m.cap([(x+r*c, y+r*d) for c, d in ((1, 0), (0, 1), (-1, 0), (0, -1))][::-1],
              deck+z, BRONZE)


def build(m):
    plan = [*CORE, *REAR]
    for i, (a, b) in enumerate(zip(plan, plan[1:]+plan[:1])):
        m.quad((*a, 0), (*b, 0), (*b, ROOF), (*a, ROOF), FIELD if i < 2 else COURT)
    m.cap(plan, ROOF-.5, "c9c6bd")
    # Low parapets follow the light court and party walls.
    for a, b in zip(plan[2:], plan[3:]+plan[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, ROOF-.5, w.length, .34, .5, TRIM, -.17)

    for a, b, bays, end, william in ((SOUTH, CORNER, 5, 1.05, True),
                                     (CORNER, NORTH, 8, 1.0, False)):
        # Work from the recessed plane, so the piers finish on the survey outline.
        i = 0 if william else 1
        w = m.wall(CORE[i], CORE[i+1])
        front(m, w, bays, end)
        street_base(m, w, bays, end, william)

    belt(m, 10.05, .75, .75, TRIM, .45)
    belt(m, 14.3, .7, .55, TRIM, .35)
    for z in (26.55, 38.55):
        belt(m, z, .42, .2, TRIM, .1)
    belt(m, 50.65, .75, .5, TRIM, .3)
    belt(m, 54.45, .75, .6, TRIM, .35)
    belt(m, 62.35, .6, .15, TERRA)
    belt(m, 63.0, .85, .75, TRIM, .45)
    belt(m, 71.45, .4, .2, TRIM, .1)
    belt(m, 78.95, .4, .25, PATINA, .1)
    belt(m, 81.3, .42, .35, PATINA, .1)
    belt(m, 81.95, ROOF-81.95, 1.65, BRONZE, .35)
    if m.detail:
        for i, bays in ((0, 15), (1, 24)):
            w = m.wall(CORE[i], CORE[i+1])
            for j in range(bays):
                s = w.length*(j+.5)/bays
                slab(w, s, 81.42, .34, .55, INSET+1.05, PATINA, bottom=True)

    quiet_wall(m, REAR[2], REAR[3], 3)
    quiet_wall(m, REAR[4], REAR[5], 2)
    quiet_wall(m, REAR[6], REAR[7], 9)
    quiet_wall(m, REAR[7], REAR[8], 2)
    quiet_wall(m, REAR[8], REAR[9], 5)
    quiet_wall(m, REAR[9], SOUTH, 7)
    rooftop(m)
