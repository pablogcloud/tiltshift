"""Brown brick slabs, pale floor bands and stacked balconies in Southbridge Towers."""
from art import brick, glass, metal, room_window

PLACE = dict(name="77 Fulton Street", at=[-74.0046648, 40.7091399], angle=-40.8,
             group="tower", detail=84, view=[0, 0, 36, 18.2, 55, 70],
             anchor=[0, 0, 80], replace=[[0, 0, 8, 8]])

ROOF, FLOOR, LEVELS = 71.7, 2.76, 26
PARAPET, CORE = 72.35, 78.1
INSET, PROJECT = .9, .95

BRICK, SHADE = brick("a1896c"), brick("8b745a")
BAND, SPANDREL, RAIL = "cbc3ae", "514c48", "3f4143"
PANE, GRAVEL, WHITE = "6f8591", "77736d", "dcdcd5"

# Each wall runs counterclockwise: start, end, balcony spans, window centres
# with widths, and the first floor clear of the attached shops.
WINGS = [
    # Fulton Street plaza
    ((-26.62, -8.86), (-4.11, -8.86), [(7.3, 11.1), (18.4, 22.1)],
     [(6.35, 1.5), (12.05, 1.5), (17.4, 1.5)], 1),
    ((-4.11, -8.86), (-4.11, -7.93), [], [], 0),
    ((-4.11, -7.93), (4.13, -7.93), [], [(.95, 1.4), (4.12, 3), (7.29, 1.4)], 0),
    ((4.13, -7.93), (4.13, -12.67), [], [], 0),
    ((4.13, -12.67), (26.43, -12.67), [(.4, 4.1), (11.4, 15.2)],
     [(5.1, 1.5), (10.4, 1.5), (16.2, 1.5)], 3),
    # Southeast end
    ((26.43, -12.67), (26.43, 8.42), [], [], 0),
    # Playground side
    ((26.43, 8.42), (4.01, 8.42), [(7.2, 11), (18.3, 22)],
     [(6.25, 1.5), (11.95, 1.5), (17.3, 1.5)], 0),
    ((4.01, 8.42), (4.01, 5.9), [], [], 0),
    ((4.01, 5.9), (-3.8, 5.9), [], [], 0),
    ((-3.8, 5.9), (-3.8, 12.41), [], [], 0),
    ((-3.8, 12.41), (-26.65, 12.41), [(.4, 4.1), (11.4, 15.2)],
     [(5.1, 1.5), (10.4, 1.5), (16.2, 1.5)], 0),
    # Gold Street end
    ((-26.65, 12.41), (-26.62, -8.86), [], [], 0),
]
# End balconies stand clear of the brick. Each is (x wall, x edge, y0, y1).
ENDS = [(26.43, 28.63, -8.41, -4.2), (26.43, 28.63, -.2, 4),
        (-26.63, -28.48, -4.4, -.2), (-26.63, -28.48, 3.9, 8.1)]


def level(k):
    return ROOF-FLOOR*(LEVELS-k)


def opening(m, w, s, width, first, sill, top, out, base=True):
    """A stack of rooms. Lit rooms sit in the same places at both scales."""
    if not m.detail:
        w.panel(s, level(first)+.4, width, ROOF-.4-level(first)-.4, glass("626f77"), out)
    for k in range(first, LEVELS):
        z = level(k)
        paint = room_window(PANE, *w.pt(s, z+sill))
        if m.detail:
            w.panel(s, z+sill, width, top-sill, paint, out)
            if base:
                w.panel(s, z, width, sill, SPANDREL, out)
            for j in range(1, max(2, round(width/1.1))):
                w.panel(s-width/2+width*j/max(2, round(width/1.1)), z+sill, .07,
                        top-sill, "b9bab5", out+.03)
        elif paint.kind == 67:
            w.panel(s, z+sill, width, top-sill, paint, out+.05)


def balcony(m, w, s, width, back, front, k):
    """Pale slab with a dark guard on its three open sides."""
    z = level(k)
    depth = front-back
    if m.detail:
        w.box(s, z-.32, width, depth, .34, BAND, (front+back)/2)
        w.box(s, z+.55, width-.04, .07, .48, RAIL, front-.05)
        for i in range(8):
            w.panel(s-width/2+.1+(width-.2)*i/7, z+.02, .06, .55, RAIL, front-.05)
        ends = ((s-width/2, 1), (s+width/2, -1))
        for at, side in ends:
            a, b = w.pt(at+.02*side, z+.1, 0), w.pt(at+.02*side, z+.1, front)
            if side < 0:
                a, b = b, a
            m.quad(b, a, (*a[:2], z+1.03), (*b[:2], z+1.03), RAIL)
        return
    # Slab and guard read as two stripes from afar.
    w.panel(s, z-.32, width, .4, BAND, front)
    w.panel(s, z+.08, width, .95, RAIL, front)
    for at, side in ((s-width/2, 1), (s+width/2, -1)):
        a, b = w.pt(at, z-.32, 0), w.pt(at, z-.32, front)
        if side < 0:
            a, b = b, a
        m.quad(b, a, (*a[:2], z+1.03), (*b[:2], z+1.03), RAIL)


def tower(m):
    notched = []
    for a, b, spans, _, _ in WINGS:
        w = m.wall(a, b)
        notched.append(a)
        for s0, s1 in spans:
            notched += [w.xy(s0), w.xy(s0, -INSET), w.xy(s1, -INSET), w.xy(s1)]
    m.prism(notched, -1.2, ROOF-.4, BRICK, cap=False)
    outline = [v[0] for v in WINGS]
    # The roof slab closes the balcony bays and overhangs both ends.
    m.prism(outline, ROOF-.4, PARAPET, BAND, cap=False)
    m.cap(outline, ROOF, GRAVEL)

    for a, b, spans, windows, first in WINGS:
        w = m.wall(a, b)
        for s, width in windows:
            opening(m, w, s, width, max(first, 1), .92, 2.4, .04)
        start = max(first+1, 1)
        for s0, s1 in spans:
            s, width = (s0+s1)/2, s1-s0
            opening(m, w, s, width-.9, max(first, 1), .05, 2.25, -INSET+.04, False)
            for k in range(start, LEVELS):
                balcony(m, w, s, width, -INSET, PROJECT, k)
            m.quad(w.pt(s1, ROOF-.4, -INSET), w.pt(s0, ROOF-.4, -INSET),
                   w.pt(s0, ROOF-.4), w.pt(s1, ROOF-.4), BAND)
        # Solid lengths of wall between balcony bays carry the pale floor bands.
        marks = [0]+[v for span in spans for v in span]+[w.length]
        for k in range(max(first, 1), LEVELS):
            for s0, s1 in zip(marks[::2], marks[1::2]):
                if s1-s0 < 1 and not m.detail:
                    continue
                w.panel((s0+s1)/2, level(k)-.32, s1-s0, .34, BAND, .08)
        # Inner face of the parapet.
        m.quad(w.pt(w.length, ROOF, -.25), w.pt(0, ROOF, -.25),
               w.pt(0, PARAPET, -.25), w.pt(w.length, PARAPET, -.25), BAND)
        m.quad(w.pt(0, PARAPET), w.pt(w.length, PARAPET),
               w.pt(w.length, PARAPET, -.25), w.pt(0, PARAPET, -.25), WHITE)
        if m.detail and w.length > 2:
            n = max(2, round(w.length/2.4))
            path = [w.pt(w.length*i/n, PARAPET, -.12) for i in range(n+1)]
            for x, y, z in path:
                m.beam((x, y, z), (x, y, z+.95), .03, WHITE, 3)
            for h in (.5, .95):
                m.beam(w.pt(0, PARAPET+h, -.12), w.pt(w.length, PARAPET+h, -.12), .03, WHITE, 3)

    for x, edge, y0, y1 in ENDS:
        east = edge > 0
        w = m.wall((x, y0), (x, y1)) if east else m.wall((x, y1), (x, y0))
        opening(m, w, w.length/2, w.length-.8, 1, .05, 2.25, .1, False)
        for k in range(1, LEVELS):
            balcony(m, w, w.length/2, w.length, 0, abs(edge-x), k)
    for x, edge, y0, y1 in ((26.43, 28.63, -8.41, 4), (-28.48, -26.63, -4.4, 8.1)):
        m.box((x+edge)/2, (y0+y1)/2, ROOF-.4, edge-x, y1-y0, PARAPET-ROOF+.4, BAND, top=GRAVEL)


def rooftop(m):
    """Bulkheads at their lidar positions, with pipes seen from above."""
    m.box(.05, -1, ROOF, 7.9, 13.8, CORE-ROOF-.35, BRICK, top=GRAVEL, bottom=False)
    m.box(.05, -1, CORE-.35, 8.1, 14, .35, BAND, top=GRAVEL)
    m.box(7.3, .5, ROOF, 6.6, 3.3, 2.9, SHADE, top=BAND, bottom=False)
    m.box(7.3, .5, ROOF+2.9, 5.9, 2.6, .05, "494744", bottom=False)
    pipes = [(-20.4, -5), (-20.4, 4.8), (-12.8, 4.5), (-11, 1.2), (-10, -.4), (-8.3, 4.5),
             (9, -3.6), (11.3, -4.4), (13.2, -2.6), (14.6, .3), (21.3, -8.6), (21.4, 1.2)]
    # The bulkhead carries lower vents, so its lidar height stays the maximum.
    for x, y in ((-1.6, .5), (.6, -2.2), (1.2, -5)):
        m.box(x, y, CORE, .7, .7, .3, metal("a0a3a1"), bottom=False)
    for x, y in pipes:
        if m.detail:
            for dx in (-.4, .4):
                m.column(x+dx, y, ROOF, .24, 1.2, metal("8c8f8e"), 8)
                m.column(x+dx, y, ROOF+1.2, .36, .25, metal("b4b6b3"), 8)
        else:
            m.box(x, y, ROOF, 1.3, .6, 1.45, metal("a0a3a1"), bottom=False)
    if m.detail:
        for x, y in ((-24, -5.6), (-24, 9), (-7, -5.6), (7.5, -9.6), (23.5, -3), (17, 5)):
            m.box(x, y, ROOF, .95, .95, .35, "c9c8c0", top="8f9698", bottom=False)


def street(m):
    """Low joins to the neighbouring blocks and a glazed plaza entrance."""
    for x0, x1, y0, y1, top in ((-26.02, -22.2, 12.41, 14.96, 14.2),
                                (21.89, 25.96, 8.42, 11.55, 16.7)):
        x, y = (x0+x1)/2, (y0+y1)/2
        m.box(x, y, -1.2, x1-x0, y1-y0, top+.8, BRICK, top=GRAVEL, bottom=False)
        m.box(x, y, top-.4, x1-x0, y1-y0, .4, BAND, top=GRAVEL, bottom=False)
    w = m.wall((-4.11, -7.93), (4.13, -7.93))
    w.panel(w.length/2, .1, 5.6, 2.15, glass("5b6b70"), .06)
    w.box(w.length/2, 2.5, 6.4, 1.6, .24, BAND, .85)
    if m.detail:
        for i in range(6):
            w.panel(w.length/2-2.8+5.6*i/5, .1, .09, 2.15, metal("a6a9a7"), .1)


def build(m):
    tower(m)
    rooftop(m)
    street(m)
