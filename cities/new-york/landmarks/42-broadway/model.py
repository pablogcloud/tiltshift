"""42 Broadway, a 1904 through-block office building between Broadway and New Street.

Local +X runs along the party walls towards New Street, +Y runs up Broadway.
"""
from math import hypot
from art import ashlar, brick, glass, metal, room_window, window

PLACE = dict(name="42 Broadway", at=[-74.0125828, 40.705997], angle=-30.28,
             group="tower", detail=85, replace=[[0, 0, 7, 7]],
             anchor=[-22, 0, 80], view=[-18, -2, 46, 18.45, 41, 74])

# Footprint corners, with the New Street light court cut to its survey position.
WEST, EAST_S, EAST_N = -28.08, (30.9, -14.88), (25.06, 17.93)
SOUTH, NORTH = -17.55, 17.93
COURT = [(4.3, -5.1), (29.16, -5.1), (27.15, 6.2), (4.1, 6.2)]
WELL = [(-14.7, -17.42), (-14.7, -8.5), (-12.1, -8.2), (-9.23, -13.34), (-9.23, -17.37)]
BODY = [(WEST, SOUTH), *WELL, (31.28, -16.98), EAST_S, COURT[1], COURT[0],
        COURT[3], COURT[2], EAST_N, (WEST, NORTH)]
BASE, FIRST, STOREY, ROOF = -1.3, 10.6, 3.8, 79.0   # two tall floors, then 18 equal ones

BRICK = brick("ddcdbb")
COMMON = brick("cbb9a6")
STONE = ashlar("d3c8b3")
PALE = ashlar("e6ddcb")
SOOT = "a99e8b"
GRANITE = metal("202226")
SASH = metal("35373a")
PANE = "52616b"
TAR = "77756e"
GRAVEL = "c0b9ab"
STEEL = metal("a9aca9")
COPPER = metal("9db0a2")


def level(floor):
    return FIRST + STOREY*(floor-3)


def slab(w, s, z, width, h, out, tint, ends=True):
    """A projecting band without its hidden back."""
    a, b, t = s-width/2, s+width/2, z+h
    q = w.model.quad
    q(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, t, out), w.pt(a, t, out), tint)
    q(w.pt(a, t, out), w.pt(b, t, out), w.pt(b, t), w.pt(a, t), tint)
    q(w.pt(a, z), w.pt(b, z), w.pt(b, z, out), w.pt(a, z, out), tint)
    if ends:
        q(w.pt(a, z), w.pt(a, z, out), w.pt(a, t, out), w.pt(a, t), tint)
        q(w.pt(b, z, out), w.pt(b, z), w.pt(b, t), w.pt(b, t, out), tint)


def opening(w, s, z, width, h, out=.12, arched=False):
    tint = room_window(PANE, *w.pt(s, z))
    if arched:
        n = 8 if w.model.detail else 4
        if w.model.detail:
            w.arch(s, z-.08, width+.2, h+.18, SASH, out-.05, n)
        w.arch(s, z, width, h, tint, out, n)
        return
    if w.model.detail:
        w.panel(s, z-.08, width+.18, h+.16, SASH, out-.05)
        w.panel(s, z+h*.5, width, .09, SASH, out+.03)
    w.panel(s, z, width, h, tint, out)


def pilaster(w, s, z, width, h, out, tint=PALE):
    slab(w, s, z, width, h, out, tint)
    if w.model.detail:
        slab(w, s, z, width+.16, .28, out+.09, tint)
        slab(w, s, z+h-.34, width+.2, .34, out+.12, tint)


def urn(w, s, z, out):
    x, y = w.xy(s, out)
    w.model.lathe(x, y, [(.14, z), (.3, z+.35), (.22, z+.7), (0, z+1.35)], STONE, 6)


def scroll(w, s, z, run, h, out):
    """The swept shoulder beside a stepped gable. A negative run goes left."""
    steps = [(0, h), (.16, .52*h), (.45, .2*h), (1, .06*h)]
    for (a, p), (b, q) in zip(steps, steps[1:]):
        v = [w.pt(s+a*run, z, out), w.pt(s+b*run, z, out),
             w.pt(s+b*run, z+q, out), w.pt(s+a*run, z+p, out)]
        w.model.quad(*(v if run > 0 else v[::-1]), PALE)


def broadway(w):
    m = w.model
    full, mid = w.length, w.length/2
    end = 3.9
    pitch = (full-2*end)/11
    bays = [end/2] + [end+pitch*(i+.5) for i in range(11)] + [full-end/2]
    joints = [.45, *(end+pitch*i for i in range(12)), full-.45]

    # Two floor base. The arch survives inside a later black granite portal.
    door = 4*pitch
    side = mid-door/2
    for k, left in enumerate((0, full-side)):
        flip = (lambda s: left+s) if k == 0 else (lambda s: left+side-s)
        for s, width, panes in ((1.75, 2.3, 2), (5.35, 3.5, 4), (10.25, 4, 4)):
            c = flip(s)
            slab(w, c, .3, width, 3.75, .1, GRANITE)
            w.panel(c, .75, width-.4, 2.3, window("806e55") if (k, panes) == (0, 4) and s > 9
                    else glass("394852"), .14)
            w.panel(c, 5.3, width, 3.5, SASH, .07)
            for i in range(panes):
                pw = width/panes
                p = c-width/2+pw*(i+.5)
                w.panel(p, 5.42, pw-.14, 3.26, room_window(PANE, *w.pt(p, 5.4)), .13)
            if m.detail:
                w.panel(c, 6.35, width, .09, SASH, .17)
        if m.detail:
            for s, width in ((.3, .6), (3.25, .7), (7.65, 1.1)):
                for i in range(5):
                    slab(w, flip(s), 5.25+.73*i, width, .6, .24, STONE)
        slab(w, left+side/2, 4.25, side, .75, .22, STONE)
        slab(w, left+side/2, 9.55, side, .5, .2, STONE)
    slab(w, mid, BASE, door, 11.35, .55, GRANITE)
    slab(w, mid, 10.05, door+.5, .55, .95, STONE)
    w.panel(mid, 0, 6.4, 9.1, PALE, .62)
    if m.detail:
        w.arch(mid, 4.65, 5.55, 4.1, STONE, .68, 14)
    w.arch(mid, 5.35, 4.9, 3.1, SASH, .74, 14 if m.detail else 8)
    w.arch(mid, 5.5, 4.6, 2.8, window("8d7a5e"), .8, 14 if m.detail else 8)
    w.panel(mid, .2, 5.7, 3.7, SASH, .68)
    for i in range(5):
        w.panel(mid+(i-2)*1.12, .4, .98, 3.3, window("a59879") if i in (1, 2, 3) else glass("7d8b8e"), .75)
    if m.detail:
        for s in (-.8, .8):
            w.panel(mid+s, 5.4, .15, 2.6, SASH, .85)
        for s in (-2.95, 2.95):
            slab(w, mid+s, 4.3, .5, 1.05, .95, PALE)

    # Rusticated third and fourth floors on either side of a bracketed cornice.
    for floor in (3, 4):
        z = level(floor)
        for s in bays:
            opening(w, s, z+.8, 1.5, 2.2)
        if m.detail:
            for s in joints:
                if floor == 4 and abs(s-mid) < 2.6*pitch:
                    continue
                for i in range(4):
                    slab(w, s, z+.76+.58*i, .84, .46, .13, STONE)
    for s in joints[4:10]:
        slab(w, s, FIRST, .8, 3.35, .34, STONE)
    slab(w, mid, 13.95, full, .62, .85, SOOT)
    if m.detail:
        for i in range(48):
            slab(w, .4+i*(full-.8)/47, 13.62, .28, .33, .55, STONE)

    # Brick shaft, held between quoined end bays and drawn across by string courses.
    for floor in range(5, 16):
        z = level(floor)
        for i, s in enumerate(bays):
            if (floor in (5, 6) and 4 <= i <= 8) or (floor == 7 and 5 <= i <= 7) or \
                    (floor == 8 and i == 6):
                continue
            opening(w, s, z+.85, 1.55, 2.2)
        slab(w, mid, z+.58, full, .16, .2, SOOT, m.detail)
        if m.detail:
            slab(w, mid, z+3.12, full, .2, .15, SOOT, False)
            for s in (.42, end-.42, full-end+.42, full-.42):
                for i in range(3):
                    slab(w, s, z+.86+.75*i, .84 if i % 2 else .62, .55, .13, STONE)

    # Six-storey stepped frontispiece above the entrance.
    def tier(z, h, n, width):
        slab(w, mid, z, width, h, .26, STONE)
        for i in range(n):
            opening(w, mid+(i-(n-1)/2)*pitch, z+(.55 if h < 3.5 else .85), 1.42, 2.2, .38)

    wide, narrow = 5*pitch+.8, 3*pitch+.8
    tier(level(4), STOREY, 5, wide)
    tier(level(5), STOREY, 5, wide)
    tier(level(6), STOREY, 3, narrow)
    for s in joints[4:10]:
        pilaster(w, s, level(4)+.4, .82, STOREY-.4, .75, STONE)
        pilaster(w, s, level(5), .66, STOREY-.3, .62)
    slab(w, mid, level(6)-.42, wide+.4, .42, .82, STONE)
    for s in joints[5:9]:
        pilaster(w, s, level(6), .64, STOREY-.4, .62)
    slab(w, mid, level(7)-.42, narrow+.45, .42, .88, STONE)
    z = level(7)
    slab(w, mid, z, narrow-.4, STOREY, .26, STONE)
    for k in (-1, 0, 1):
        opening(w, mid+k*pitch*.97, z+.75, 1.5 if not k else .95, 2.15, .38)
    for k in (-1, 1):
        for s in ((.42, 1.0, 1.0) if not m.detail else (.41, .68, 1.29)):
            pilaster(w, mid+k*pitch*s, z, .36, STOREY-.4, .52)
    slab(w, mid, level(8)-.42, narrow+.05, .42, .8, STONE)
    z = level(8)
    slab(w, mid, z, 2.6, 3.7, .3, PALE)
    opening(w, mid, z+.95, .95, 1.95, .42, True)
    for k in (-1, 1):
        pilaster(w, mid+k*.98, z, .42, 3.4, .58)
    slab(w, mid, z+3.4, 2.95, .4, .75, STONE)
    for k in (-1, 1):
        scroll(w, mid+k*narrow/2, level(6)+.05, k*pitch*.95, 2.1, .5)
        scroll(w, mid+k*1.3, level(8)+.05, k*pitch*.95, 1.7, .5)
        if m.detail:
            scroll(w, mid+k*(narrow/2-.2), level(7)+.05, k*.7, 1.5, .5)
            urn(w, mid+k*(wide/2-.35), level(6), .45)
            urn(w, mid+k*(narrow/2-.1), level(7), .5)
            urn(w, mid+k*(narrow/2-.5), level(8), .5)
    if m.detail:
        for s in bays[4:9]:
            slab(w, s, level(5)+.12, 1.35, .42, .42, PALE)
        for s in bays[5:8]:
            slab(w, s, level(6)+.12, 1.35, .42, .42, PALE)
        slab(w, mid, z+3.8, 1.5, .45, .5, STONE)

    # Terra cotta crown. Three floors of piers, then a low floor and the attic.
    z = level(16)
    slab(w, mid, z-.35, full, .6, .6, SOOT)
    for s in joints[1:13]:
        pilaster(w, s, z+.3, .74, 10.75, .3)
    for s in (.5, full-.5):
        pilaster(w, s, z+.3, .95, 10.75, .3)
    for i, s in enumerate(bays):
        for floor in (16, 17):
            opening(w, s, level(floor)+1.05, 1.42, 2.05)
            if m.detail:
                slab(w, s, level(floor)+.42, 1.7, .5, .32, STONE)
        opening(w, s, level(18)+.75, 1.42, 2.25, arched=True)
        if m.detail:
            slab(w, s, level(18)+.12, 1.55, .5, .22, STONE)
            slab(w, joints[i+1]-pitch*.02, z-.78, .42, .44, .42, STONE)
        opening(w, s, level(19)+1.1, 1.3, 1.15)
        opening(w, s, level(20)+.85, 1.4, 1.7)
        if m.detail:
            slab(w, s, level(20)+2.62, 1.8, .24, .28, STONE)
    slab(w, mid, level(19)-.2, full, .55, .62, STONE)
    slab(w, mid, level(20)-.75, full, .8, .95, SOOT)
    if m.detail:
        for s in joints:
            slab(w, s, level(19)+.35, .5, 2.7, .5, STONE)
            slab(w, s, level(20)+.05, .7, 3.4, .16, STONE)
    slab(w, mid, ROOF-.2, full, .3, .3, STONE)


def new_street(w, bays, top, trim):
    """The narrow rear wings follow the same floors in plainer brick."""
    m, mid, pitch = w.model, w.length/2, w.length/bays
    for i in range(bays):
        s = pitch*(i+.5)
        slab(w, s, .2, pitch*.74, 3.8, .1, GRANITE)
        w.panel(s, .7, pitch*.6, 2.7, glass("46545b"), .14)
        w.panel(s, 5.2, pitch*.7, 3.6, SASH, .06)
        for k in (-1, 1):
            p = s+k*pitch*.175
            w.panel(p, 5.35, pitch*.31, 3.3, room_window(PANE, *w.pt(p, 5.3)), .1)
        for floor in range(3, 21 if top < 80 else 22):
            opening(w, s, level(floor)+.85, 1.6, 2.1)
    for z in (4.3, 9.7, level(5)-.3, level(16)-.3, level(19)-.3):
        slab(w, mid, z, w.length, .5, .35, STONE)
    if m.detail:
        for floor in range(5, 21):
            slab(w, mid, level(floor)+.6, w.length, .15, .14, SOOT, False)
    slab(w, mid, top-.6, w.length, .7, .8, trim)


def court_side(w, bays, first, last):
    pitch = w.length/bays
    for floor in range(first, last+1):
        for i in range(bays):
            opening(w, pitch*(i+.5), level(floor)+.95, 1.35, 1.95)


def parapet(m, a, b, z, h=.9, tint=STONE):
    dx, dy = b[0]-a[0], b[1]-a[1]
    d = hypot(dx, dy)
    x, y = -dy/d*.32, dx/d*.32
    ring = [a, b, (b[0]+x, b[1]+y), (a[0]+x, a[1]+y)]
    m.prism(ring, z, z+h, tint)


def cooler(m, x, y, z, w, d, h, fans):
    """A bank of condensers on dunnage. Dark square fan openings on top."""
    m.box(x, y, z+.7, w, d, h-.7, metal("7d6a5c"), top="77695e")
    if m.detail:
        for i in (-1, 1):
            m.box(x+i*w*.42, y, z, .25, d*.9, .7, STEEL, top=False, bottom=False)
    for i in range(fans):
        px = x-w/2+w*(i+.5)/fans
        m.box(px, y, z+h, w/fans*.72, d*.6, .3, STEEL, top="292c2e", bottom=False)


def roof(m):
    west = -14.7
    # Raised centre, concrete lift house and the taller New Street wing.
    centre = [(west, -8.5), WELL[2], WELL[3], WELL[4], (4.5, -17.23), COURT[0], COURT[3],
              (4.1, NORTH), (-9.56, NORTH), (-9.56, 13.2), (-11.9, 8.1), (west, 8.1)]
    m.prism(centre, ROOF, 81.4, COMMON, cap=GRAVEL)
    m.prism([(west, -8.5), WELL[2], WELL[3], (-6.4, -11.6), (-4.35, -11.6), (-4.4, -1.8), (west, -1.9)],
            81.4, 88.2, "b5afa3", cap="c2bdb0")
    m.prism([COURT[3], (15.05, 6.2), (15.05, NORTH), (4.1, NORTH)], ROOF, 89.6, COMMON, cap="b9b2a4")
    m.prism([(15.05, 6.2), COURT[2], EAST_N, (15.05, NORTH)], ROOF, 83.5, BRICK, cap="c5bfb1")

    # Pale steel cooling tower with an open louvred top.
    x, y = -.8, 2.8
    m.box(x, y, 81.4, 4.2, 9.2, 5.8, "393b39", top="24282a", bottom=False)
    frame = metal("d9c58f")
    for z in (81.9, 84.4, 87.1):
        for sx in (-1, 1):
            m.box(x+sx*2.1, y, z, .28, 9.5, .4, frame, bottom=False)
        for sy in (-1, 1):
            m.box(x, y+sy*4.6, z, 4.2, .28, .4, frame, bottom=False)
    for sx in (-1, 1):
        for sy in (-1, 0, 1):
            m.box(x+sx*2.1, y+sy*4.6, 81.4, .3, .3, 6.1, frame, bottom=False)
    for i in range(1, 7 if m.detail else 3):
        m.box(x, y-4.6+9.2*i/(7 if m.detail else 3), 87.2, 4.2, .2, .22, frame, bottom=False)
    if m.detail:
        for sx in (-.7, .7):
            m.box(x+sx, y, 87.2, .18, 9.2, .24, frame, bottom=False)

    # Timber drinking water tank on a steel stand.
    x, y, n = -11.4, 3.6, 16 if m.detail else 10
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(x+sx*1.25, y+sy*1.25, 81.4, .22, .22, 2.6, SASH, top=False, bottom=False)
    m.column(x, y, 83.9, 2.25, .2, SASH, n)
    m.column(x, y, 84.1, 2.05, 3.9, "8b6c4d", n, upper=1.95, cap=False)
    m.column(x, y, 88, 2.2, 1.3, "b99a73", n, upper=0)
    if m.detail:
        for z in (84.6, 85.5, 86.4, 87.3):
            m.column(x, y, z, 2.08, .08, SASH, n, cap=False)

    # Front roof sheds, condensers and pipe runs.
    cooler(m, -21.4, 11.4, ROOF, 12.4, 4, 4.9, 4)
    cooler(m, 17.6, -11.2, ROOF, 19, 3.8, 2.7, 6)
    cooler(m, -4.2, 14.4, 81.4, 4.4, 4.2, 2.3, 1)
    a, b, c, d = -21.3, -14.85, -13.2, -8.9
    shed = metal("93877f")
    m.prism([(a, c), (b, c), (b, d), (a, d)], ROOF, 83.6, shed, cap=False)
    ridge = (c+d)/2
    m.quad((a, c, 83.6), (b, c, 83.6), (b, ridge, 84.5), (a, ridge, 84.5), shed)
    m.quad((a, ridge, 84.5), (b, ridge, 84.5), (b, d, 83.6), (a, d, 83.6), shed)
    m.tri((a, d, 83.6), (a, c, 83.6), (a, ridge, 84.5), shed)
    m.tri((b, c, 83.6), (b, d, 83.6), (b, ridge, 84.5), shed)
    for y in (-14.4, -10.9):
        m.box(-25.3, y, ROOF, 2.6, 2.9, 2.1, metal("94866f"), bottom=False)
    m.box(11, 13, 89.6, 3, 3, .5, STONE, bottom=False)
    m.box(11, 8.6, 89.6, 2, 2, .3, STONE, top="33383a", bottom=False)
    m.box(18.6, 10.6, 83.5, 2.6, 3.4, 1.7, STEEL, bottom=False)
    if m.detail:
        for y in (-3.6, -2.7, 7):
            m.beam((-19.5, y, 80.2), (west, y, 80.2), .16, STEEL)
        m.beam((-19.5, -8, 80.2), (-19.5, 9, 80.2), .2, STEEL)
        for x in (-2.4, -1.4, .3):
            m.beam((x, -13.5, 82), (x, -2.1, 82), .16, STEEL)
        for y in (-13.8, -8.6):
            m.beam((8, y, 80.1), (27, y, 80.1), .15, STEEL)


def build(m):
    bands = {
        (WEST, NORTH): [(level(5), STONE), (level(16), BRICK), (ROOF, PALE)],
        (31.28, -16.98): [(FIRST, STONE), (ROOF, BRICK)],
        EAST_S: [(FIRST, STONE), (ROOF, BRICK)],
        COURT[2]: [(FIRST, STONE), (ROOF, BRICK)],
    }
    for w in m.walls(BODY):
        z = BASE
        for top, tint in bands.get(w.a, [(ROOF, COMMON)]):
            w.panel(w.length/2, z, w.length, top-z, tint, 0)
            z = top
    m.cap(BODY, ROOF, TAR)
    m.cap(WELL[::-1], 69.7, TAR)
    a, b = WELL[-1], WELL[0]
    m.quad((*b, BASE), (*a, BASE), (*a, 69.7), (*b, 69.7), COMMON)
    m.cap(COURT, 16, GRAVEL)

    broadway(m.wall((WEST, NORTH), (WEST, SOUTH)))
    new_street(m.wall(EAST_S, COURT[1]), 4, ROOF, STONE)
    new_street(m.wall(COURT[2], EAST_N), 4, 83.5, COPPER)

    # Low building across the light court, then the windows above its roof.
    w = m.wall(COURT[1], COURT[2])
    w.panel(w.length/2, BASE, w.length, 16.9-BASE, STONE, 0)
    w.model.quad(w.pt(w.length, 16), w.pt(0, 16), w.pt(0, 16.9), w.pt(w.length, 16.9), STONE)
    for i in range(4):
        s = w.length*(i+.5)/4
        slab(w, s, .2, 2.1, 3.8, .1, GRANITE)
        w.panel(s, .7, 1.7, 2.7, glass("46545b"), .14)
        for z, h in ((5.3, 3.3), (level(3)+.85, 2.1)):
            opening(w, s, z, 1.7, h)
    for z in (4.3, 9.7, 16.5):
        slab(w, w.length/2, z, w.length, .4, .35, STONE)
    court_side(m.wall(COURT[1], COURT[0]), 8, 5, 20)
    court_side(m.wall(COURT[0], COURT[3]), 4, 5, 20)
    court_side(m.wall(COURT[3], COURT[2]), 8, 5, 20)
    court_side(m.wall(WELL[0], WELL[1]), 3, 19, 20)
    court_side(m.wall(WELL[3], WELL[4]), 1, 19, 20)

    parapet(m, (WEST, NORTH), (WEST, SOUTH), ROOF)
    parapet(m, (WEST, SOUTH), WELL[0], ROOF, tint=COMMON)
    parapet(m, (4.5, -17.23), (31.28, -16.98), ROOF, tint=COMMON)
    parapet(m, EAST_S, COURT[1], ROOF)
    parapet(m, COURT[1], COURT[0], ROOF, .7, COMMON)
    parapet(m, (-14.7, NORTH), (WEST, NORTH), ROOF, tint=COMMON)
    parapet(m, COURT[2], EAST_N, 83.5, .7, COPPER)
    parapet(m, (15.05, 6.2), COURT[2], 83.5, .7, COPPER)
    roof(m)
