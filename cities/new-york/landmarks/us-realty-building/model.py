"""United States Realty Building. Local east is Broadway, north is Cedar Street."""
from math import cos, pi, sin
from art import ashlar, glass, metal, rectangle, room_window, standing_seam

PLACE = dict(name="United States Realty Building", at=[-74.0114737, 40.7089471],
             angle=-30.39, group="building", detail=96, anchor=[0, 0, 98.6],
             replace=[[0, 0, 5, 5]],
             view=[0, 2, 52, 18.5, 38, 163])

STONE = ashlar("dacdb4")
PALE = "e5dac5"
TRIM = "cfc1a6"
SHADE = "8d7f69"
GRANITE = ashlar("a8968a")
BRONZE = metal("4d4a40")
COPPER = metal("3f6155")
PATINA = standing_seam("78a692")
ROOF = "8f877b"
PANE = "3b4850"

X, Y = 41.5, 9.125               # Survey rectangle, 83.0 by 18.25 m
BASE, SHAFT, ROOFLINE = 20.4, 73.05, 93.4
FLOOR = (SHAFT-BASE)/13
TOWERS = ((-33.1, 4.1), (-24.6, 3.7), (24.4, 3.7), (32.85, 4.5))
BAY = 45.4/9


def basket(w, s, z, width, h, rise, tint, out, n):
    """A window with a flattened, three-centred style head."""
    m, r = w.model, width/2
    w.panel(s, z, width, h-rise, tint, out)
    mid = w.pt(s, z+h-rise, out)
    ring = [w.pt(s+r*cos(pi*i/n), z+h-rise+rise*sin(pi*i/n), out) for i in range(n+1)]
    for a, b in zip(ring, ring[1:]):
        m.tri(mid, a, b, tint)


def gable(w, s, z, width, h, rise, depth, tint):
    """A shallow solid ending in a point, with its coping."""
    r = width/2
    front = [(s-r, z), (s+r, z), (s+r, z+h), (s, z+h+rise), (s-r, z+h)]
    f = [w.pt(a, b, depth) for a, b in front]
    k = [w.pt(a, b, 0) for a, b in front]
    for i in (1, 2, 3):
        w.model.tri(f[0], f[i], f[i+1], tint)
    for i in range(1, 5):
        j = (i+1) % 5
        w.model.quad(f[i], k[i], k[j], f[j], PALE)


def opening(w, s, z, kind, h):
    """One room. A pair of sash shares a stone sill and one light state."""
    m, wide = w.model, 2.9 if kind == "pair" else 1.3
    pane = room_window(PANE, *w.pt(s, z))
    if not m.detail:
        w.panel(s, z, wide*.93, h, pane, .09)
        return
    w.panel(s, z-.06, wide+.2, h+.2, SHADE, .05)
    if kind == "pair":
        for d in (-.8, .8):
            w.panel(s+d, z, 1.22, h, pane, .1)
    else:
        w.panel(s, z, wide-.12, h, pane, .1)
    w.panel(s, z+h*.5, wide-.1, .1, BRONZE, .14)
    w.panel(s, z-.24, wide+.5, .2, PALE, .2)


def tall(w, s, z, width, h, rise, rows, cols):
    """A traceried opening. Bronze spandrels divide its rooms."""
    m = w.model
    if m.detail:
        basket(w, s, z-.15, width+.65, h+.45, rise+.15, PALE, .08, 8)
    basket(w, s, z, width, h, rise, BRONZE, .13, 8 if m.detail else 4)
    step = (h-rise*.45)/rows
    pw = width/cols
    for j in range(rows):
        pane = room_window(PANE, *w.pt(s, z+j*step))
        for i in range(cols if m.detail else 1):
            u = s-width/2+pw*(i+.5) if m.detail else s
            wide = pw-.16 if m.detail else width*.86
            if j == rows-1:
                wide *= .9
            w.panel(u, z+j*step+.18, wide, step-.62, pane, .18)


def cornice(w, s, width, z, copper=False):
    paint = COPPER if copper else TRIM
    w.box(s, z, width, 1.5 if copper else .8, .5, paint, .55 if copper else .3)
    if w.model.detail:
        w.panel(s, z-.6, width, .55, SHADE, .1)
        n = round(width/(1.25 if copper else 1.1))
        for i in range(n):
            w.panel(s-width/2+(i+.5)*width/n, z-.55, .4, .55, paint, .45)


def balcony(w, s, z, width):
    w.box(s, z, width, .8, .85, TRIM, .3)
    if w.model.detail:
        w.panel(s, z+.22, width-.4, .38, SHADE, .73)


def shaft(w, units):
    """Thirteen office floors. Projecting ornament marks alternate bays."""
    for k in range(13):
        for s, kind, mark in units:
            opening(w, s, BASE+k*FLOOR+1.1, kind, 2.05)
    if w.model.detail:
        for k in (3, 9):
            w.box(w.length/2, BASE+k*FLOOR, w.length, .36, .32, PALE, .1)
        for s, kind, mark in units:
            if not mark:
                continue
            top = 10 if mark == 1 else 9
            z = BASE+(top-1)*FLOOR
            for d in (-1.95, 1.95):
                w.box(s+d, z-FLOOR+.5, .34, .46, 2*FLOOR+2.6, PALE, .16)
            w.panel(s, BASE+top*FLOOR+3.15, 3.7, .3, SHADE, .3)
            gable(w, s, BASE+top*FLOOR+3.35, 4.3, .2, 1.05, .42, TRIM)
            balcony(w, s, z-.1, 4.2)
            balcony(w, s, BASE+3*FLOOR-.1, 4.2)
            # Arched hoods at the sixth and ninth stories.
            for story in (1, 4):
                q = BASE+story*FLOOR+3.15
                basket(w, s, q, 3.9, .95, .85, TRIM, .26, 6)
                basket(w, s, q, 3.0, .62, .55, SHADE, .32, 6)
                for d in (-1.95, 1.95):
                    w.box(s+d, q-2.3, .3, .42, 3, PALE, .14)


def great_window(w, s, low, high, width):
    """The triple-height Gothic lights at the tower bays and end fronts."""
    if w.model.detail:
        basket(w, s, low-.4, width+1.1, high-low+.9, width*.55, PALE, .16, 8)
        basket(w, s, low-.15, width+.4, high-low+.4, width*.5, SHADE, .2, 8)
    basket(w, s, low, width, high-low, width*.46, BRONZE, .24, 8 if w.model.detail else 4)
    step = (high-low)/3
    for j in range(3):
        pane = room_window(PANE, *w.pt(s, low+j*step))
        for d in (-1, 1):
            w.panel(s+d*width*.22, low+j*step+.35, width*.32, step-(.8 if j < 2 else 1.5), pane, .3)


def base_bay(w, s, width, ground=True):
    """The gabled, three-light bay that interrupts the fourth-floor cornice."""
    if ground:
        tall(w, s, 2.3, width-1.4, 4.2, .9, 1, 3)
    balcony(w, s, 7.1, width-.3)
    for d in (-1, 0, 1):
        u = s+d*(width-.9)/3
        basket(w, u, 8.5, .98, 9.4 if d == 0 else 8.5, .7, BRONZE, .14, 4)
        for j in range(2):
            w.panel(u, 8.7+j*4.2, .78, 3.5, room_window(PANE, *w.pt(s, 8.7+j*4.2)), .19)
    for d in (-width/2, width/2):
        w.box(s+d, -2.5, .6, .8, 24.1, PALE, .2)
        if w.model.detail:
            w.box(s+d, 21.6, .36, .36, .9, TRIM, .3)
    gable(w, s, 18.7, width, 1.1, 2, .62, TRIM)


def arcade(w):
    """North base and crown, nine bays between the paired towers."""
    m, c = w.model, w.length/2
    for i in range(9):
        s = c+(i-4)*BAY
        tall(w, s, 2.3, 3.3, 4.1, 1.1, 1, 3)
        tall(w, s, 7.9, 3.3, 7.4, 1.1, 2, 3)
        opening(w, s, 16.5, "pair", 2)
        opening(w, s, 75.1, "pair", 1.8)
        tall(w, s, 78.8, 3.2, 8.7, 1.3, 2, 3)
        if m.detail:
            w.panel(s, 89.2, 3.5, .9, SHADE, .08)
            for d in (-1.2, -.4, .4, 1.2):
                w.panel(s+d, 89.2, .2, .9, PALE, .13)
            # Blind granite arches follow the falling sidewalk.
            basket(w, s, -.9, 3, 2.2, .5, SHADE, .2, 5)
    for i in range(10):
        s = c+(i-4.5)*BAY
        if m.detail:
            w.box(s, 1.6, .5, .6, 16.6, PALE, .15)
            w.box(s, 78, .55, .7, 13, PALE, .2)
        # Ball finials line the parapet.
        w.box(s, 91, .62, .8, 4.1, TRIM, .1)
        x, y = w.xy(s, .1)
        m.column(x, y, 95.1, .34, .72, PALE, 6 if m.detail else 4, upper=.12)


def north(w):
    c = w.length/2
    units = [(c+e*38.3, "pair", 0) for e in (-1, 1)]
    units += [(c-x, "single", 0) for x, _ in TOWERS]
    units += [(c-e*28.7, "pair", 2) for e in (-1, 1)]
    units += [(c+(i-4)*BAY, "pair", i % 2) for i in range(9)]
    shaft(w, units)
    arcade(w)
    for e in (-1, 1):
        s = c+e*28.75
        base_bay(w, s, 5)
        great_window(w, s, 79, 91.3, 3.1)
        opening(w, s, 75.1, "pair", 1.8)
        gable(w, s, 92, 4.8, 3.1, 1.3, .3, STONE)
        if w.model.detail:
            for i in range(5):
                w.panel(s+(i-2)*.7, 92.8, .22, 2, SHADE, .36)
        s = c+e*38.3
        for z in (2.6, 8.2, 12.2, 16.5, 75.1, 79.1, 83.1):
            opening(w, s, z, "pair", 2)
        basket(w, s, 87.3, 2.5, 3.3, 1, BRONZE, .12, 5)
        gable(w, s, 91.2, 3.7, 1.6, .9, .2, TRIM)
    for x, _ in TOWERS:
        for z in (2.6, 8.2, 12.2, 16.5, 75.1, 79.1, 83.1, 87.1, 91.1):
            opening(w, c-x, z, "single", 1.9)
    cornice(w, c, 70.4, SHAFT, True)


def south(w):
    """The plain Thames Street wall, with one dressed bay at either end."""
    n, pitch = 15, (w.length-7)/15
    units = [(3.5+(i+.5)*pitch, "pair", 0) for i in range(n)]
    units += [(s, "single", 0) for s in (2, w.length-2)]
    shaft(w, units)
    for s, kind, _ in units:
        for z in (2.6, 8.2, 12.2, 16.5, 75.1, 79.1, 83.1, 87.1):
            opening(w, s, z, kind, 2)
    for s in (2.4, w.length-2.4):
        cornice(w, s, 4.8, SHAFT, True)


def front(w, broadway):
    """Five bays, the middle one rising from the portal to a stepped crown."""
    m, c = w.model, w.length/2
    units = [(c+d, "single", 0) for d in (-7.45, -4.4, 4.4, 7.45)] + [(c, "pair", 2)]
    shaft(w, units)
    for s, kind, _ in units[:4]:
        for z in (8.2, 12.2, 16.5, 75.1, 79.1, 83.1):
            opening(w, s, z, kind, 2)
    for d in (-4.4, 4.4):
        basket(w, c+d, 87, 1.25, 3.7, .7, BRONZE, .12, 4)
    for d in (-6.05, 6.05):
        tall(w, c+d, 2.3, 3.6, 4.1, 1, 1, 3)
    base_bay(w, c, 5.4, False)
    opening(w, c, 75.1, "pair", 1.8)
    great_window(w, c, 79, 91.2, 3.6)
    cornice(w, c, w.length-3.4, SHAFT, True)
    # Rib-panelled parapet over the great window.
    w.box(c, ROOFLINE-1.6, 11.4, 1.2, 2.9, STONE, -.45)
    w.box(c, ROOFLINE+1.3, 5.4, 1.2, 2.3, STONE, -.35)
    basket(w, c, ROOFLINE+3.4, 5.8, .75, .55, TRIM, .3, 6)
    w.box(c, ROOFLINE+3.45, 5.8, 1.35, .3, TRIM, -.3)
    for d in (-5.5, -2.85, 2.85, 5.5):
        w.box(c+d, 78, .55, .7, 17.6 if abs(d) < 3 else 17.1, PALE, .12)
    if m.detail:
        for i in range(7):
            w.panel(c+(i-3)*.66, ROOFLINE+.2, .24, 2.8, SHADE, .3)
    if broadway:
        # Deep basket-arched entrance and its blank stepped pediment.
        w.box(c, 0, 5.8, .5, 7, PALE, .1)
        w.box(c, 6.5, 3, .7, 1, TRIM, .3)
        basket(w, c, 1, 4.6, 5.3, 1.7, TRIM, .39, 10 if m.detail else 5)
        basket(w, c, 1, 3.9, 4.8, 1.45, BRONZE, .44, 10 if m.detail else 5)
        w.panel(c, 1.2, 2.9, 2.5, room_window("5c5547", *w.pt(c, 1)), .5)
        if m.detail:
            for i in range(5):
                w.panel(c+(i-2)*.62, 3.9, .12, 1.1, PALE, .5)
    else:
        w.panel(c, -1.5, 3.3, 4.2, BRONZE, .32)
        w.panel(c, -1.4, 2.7, 3, glass(PANE), .38)


def rooftop(m):
    # Copper-clad 1912 club story, flush skylights and plant.
    for e in (-1, 1):
        m.box(e*30.4, -2.3, ROOFLINE-1.2, 15.6, 9.2, 2.6, PATINA, top=ROOF, bottom=False)
        for y in (-6.2, 6.2):
            m.box(e*39, y, 92.2, 3.6, 4.2, 1.9, PATINA, bottom=False)
        if m.detail:
            m.box(e*30.4, -4.7, 94.8, 9.6, 1.7, .45, metal("a9b5b4"), top=glass("5d7278"), bottom=False)
            m.box(e*30.4, .3, 94.8, 1.8, 1.8, .5, "d8d6cb", top=glass("5d7278"), bottom=False)
    for x, width in TOWERS:
        # Crenellated tower tops with an overhanging parapet.
        m.box(x, 7.3, 92, width, 3.65, 5, STONE, top=ROOF, bottom=False)
        m.box(x, 7.3, 96.7, width+.5, 4.1, 1.2, TRIM, top=ROOF)
        for dx in (-1, 0, 1):
            for dy in (-1, 1):
                m.box(x+dx*(width/2-.1), 7.3+dy*1.8, 97.9, .8, .5, .7, TRIM, bottom=False)
    m.box(-10, -2, ROOFLINE, 15, 3.8, 2.5, PATINA, top="a7aaa2", bottom=False)
    m.quad((-22.7, 8.6, 93.45), (-22.7, 7, 94.5), (22.5, 7, 94.5), (22.5, 8.6, 93.45), PATINA)
    m.quad((22.5, 7, 94.5), (-22.7, 7, 94.5), (-22.7, 6.9, 93.4), (22.5, 6.9, 93.4), PATINA)
    # Timber water tank and the open-topped cooling tower.
    m.box(.2, -5.1, ROOFLINE, 2.4, 2.4, .8, BRONZE, bottom=False)
    m.column(.2, -5.1, 94.2, 1.65, 2.7, "927453", 12 if m.detail else 8, cap=False)
    m.column(.2, -5.1, 96.9, 1.8, 1, "b28e61", 12 if m.detail else 8, upper=0)
    m.box(12.5, .2, ROOFLINE+.4, 7.2, 5.8, 3.2, "c9cbc4")
    for x in (10.8, 14.2):
        m.column(x, .2, 97, 1.35, .25, metal("596164"), 10 if m.detail else 6)
    if m.detail:
        for i in range(4):
            m.box(-20+i*1.6, 4.5, ROOFLINE, 1.2, 1.5, 1.1, "c6c9c4", bottom=False)
        m.box(-5, 3.5, ROOFLINE, 23, 5.4, .12, "8a7259", bottom=False)


def build(m):
    ring = rectangle(0, 0, 2*X, 2*Y)
    m.prism(rectangle(0, 0, 2*X+.3, 2*Y+.3), -4, 1.6, GRANITE)
    m.prism(ring, 1.6, 92.2, STONE, cap=ROOF)
    # The deeper middle and tower fronts carry the higher parapet.
    m.box(-.1, 0, 92.2, 70.3, 2*Y, ROOFLINE-92.2, STONE, top=ROOF, bottom=False)
    walls = m.walls(ring)
    for w in walls:
        cornice(w, w.length/2, w.length+.6, BASE-.5)
        w.box(w.length/2, 7, w.length+.2, .35, .35, PALE, .1)
        w.box(w.length/2, 91.7, w.length+.3, .5, .5, TRIM, .1)
        if m.detail:
            w.box(w.length/2, 15.6, w.length+.2, .3, .3, PALE, -.05)
            w.box(w.length/2, 77.7, w.length+.2, .3, .3, PALE, .1)
    # Thames and Cedar parapets.
    m.box(-4.3, -8.9, ROOFLINE, 34, .4, 1.2, STONE, bottom=False)
    m.box(25, -8.9, ROOFLINE, 19.2, .4, 1.2, STONE, bottom=False)
    m.box(-.1, 8.9, ROOFLINE, 45.4, .4, 1, STONE, bottom=False)
    south(walls[0])
    front(walls[1], True)
    north(walls[2])
    front(walls[3], False)
    rooftop(m)
