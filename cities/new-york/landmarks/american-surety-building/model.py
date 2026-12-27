"""American Surety Building — banded granite, a Corinthian cap and a crested penthouse.

Plan coordinates are metres east and north of the survey anchor.
"""
from math import atan2, cos, pi, sin
from art import ashlar, brass, edges, glass, metal, room_window, window

PLACE = dict(name="American Surety Building", at=[-74.0111155, 40.7079725],
             angle=0, group="tower", detail=62, view=[-4, 1, 74, 17.95, 38, 128],
             anchor=[-3, 0, 108], replace=[[0, 0, 5, 5]])

STONE = ashlar("cdc7ba")
TRIM = "e0dacb"
PALE = "e7e1d2"
JOINT = "aaa395"
SHADE = "8e887c"
FRAME = metal("574f49")
DARK = glass("2f3c46")
STEEL = metal("8d9697")
ROOF = "c4b498"

# City footprint, reduced to its four corners. The cornice reaches this line.
SW, SE, NE, NW = (-25.78, -5.36), (4.96, -25.76), (25.86, 3.04), (-4.48, 27.01)
# Matched roof survey: a light court opens through the south wall.
COURT = [(-14.6, -12.76), (-7.9, -3.8), (.6, -10.1), (-6.1, -18.42)]
LEDGE = [COURT[0], (-13.2, -13.7), (-6.6, -4.76), COURT[1]]
PENT = [(23.9, .3), (-3.6, 20), (-19.6, -4.7), (-12.5, -9.9), COURT[1], COURT[2],
        (-2.3, -13.9), (2.4, -17.3), (10.7, -6.2), (14.2, -8.7), (16.6, -5.6), (18.6, -6.97)]
LIFT = [(2.4, -17.3), (-1.1, -21.74), SE, (18.6, -6.97), (16.6, -5.6), (14.2, -8.7), (10.7, -6.2)]
TANK = [(2.4, -17.3), (-2.3, -13.9), (-6.1, -18.42), (-1.1, -21.74)]


def pull(d):
    """Move the two street walls inward while their ends follow the party walls."""
    def cross(a, b, c, e):
        ux, uy, vx, vy = b[0]-a[0], b[1]-a[1], e[0]-c[0], e[1]-c[1]
        t = ((c[0]-a[0])*vy-(c[1]-a[1])*vx)/(ux*vy-uy*vx)
        return a[0]+t*ux, a[1]+t*uy

    def shift(a, b):
        x, y = b[0]-a[0], b[1]-a[1]
        k = d/(x*x+y*y)**.5
        return (a[0]-y*k, a[1]+x*k), (b[0]-y*k, b[1]+x*k)
    pine, broad = shift(NE, NW), shift(NW, SW)
    return cross(SW, SE, *broad), cross(SE, NE, *pine), cross(*pine, *broad)


def ring(d, court=False):
    a, b, c = pull(d)
    return [a, *(COURT if court else []), SE, b, c]


def band(m, d, z, h, out, tint=TRIM, top=None):
    """One moulding wraps the Pine and Broadway fronts and returns to the walls."""
    a, b, c = pull(d)
    e, f, g = pull(d-out)
    path, lip = [b, c, a], [f, g, e]
    full = [b, *lip, a]
    for p, q in zip(full, full[1:]):
        m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), tint)
    for i in (0, 1):
        m.quad((*path[i], z), (*path[i+1], z), (*lip[i+1], z), (*lip[i], z), SHADE)
        m.quad((*lip[i], z+h), (*lip[i+1], z+h), (*path[i+1], z+h), (*path[i], z+h), top or tint)


def sash(m, w, s, z, width, h, out=.1, arch=False, sill=True):
    """Tinted single pane below a brown metal transom, as fitted in the 1970s."""
    pane = room_window("40515d", *w.pt(s, z))
    if arch:
        w.arch(s, z, width, h, pane, out, 6)
        return
    if m.detail:
        w.panel(s, z-.1, width+.3, h+.26, TRIM, out-.03)
        w.panel(s, z, width, h*.76, pane, out)
        w.panel(s, z+h*.76, width, h*.24, FRAME, out)
        if sill:
            w.box(s, z-.34, width+.5, .3, .24, TRIM, .12)
    else:
        w.panel(s, z, width, h, pane, out)


def bays(w, n=11, margin=1.1):
    step = (w.length-2*margin)/n
    return [margin+step*(i+.5) for i in range(n)], step


def base(m):
    body = ring(1)
    south, east, pine, broad = m.walls(body)
    lo, step, count = 2.45, 3.2, 9
    hi, deep = lo+step*count, 1.7
    notch = [broad.xy(lo), broad.xy(lo, -deep), broad.xy(hi, -deep), broad.xy(hi)]
    m.prism(body+notch, -2, 10.3, STONE, False)
    m.quad(*[(*p, 10.3) for p in notch], SHADE)
    # Eight Ionic columns stand almost flush with the wall before the shopfronts.
    for i in range(count):
        s = lo+step*(i+.5)
        shop = window("3b4a55") if i in (1, 2, 5, 7) else DARK
        broad.panel(s, .5, 2.75, 4.5, shop, .06-deep)
        broad.panel(s, 5.5, 2.75, 4.4, DARK, .06-deep)
        if m.detail:
            broad.panel(s, 5, 2.75, .5, FRAME, .07-deep)
            broad.panel(s, 5.5, .12, 4.4, FRAME, .1-deep)
        if i:
            s = lo+step*i
            x, y = broad.xy(s, -.62)
            m.column(x, y, .75, .6, 8.75, PALE, 12 if m.detail else 6, upper=.5, cap=False)
            broad.box(s, -.5, 1.55, 1.4, 1.3, STONE, -.66)
            broad.box(s, 9.72, 1.5, 1.2, .56, TRIM, -.62)
            if m.detail:
                for side in (-1, 1):
                    a, b = broad.pt(s+side*.62, 9.62, -.05), broad.pt(s+side*.62, 9.62, -1.2)
                    m.beam(a, b, .3, PALE, 8)
    # Office entrance: an oversized blank stone surround and a bronze transom.
    s = (hi+1.6+broad.length-.7)/2
    broad.panel(s, 0, 2.3, 4.1, DARK, .2)
    broad.panel(s, 4.1, 2.3, 1.4, brass("ab8742"), .2)
    broad.panel(s, 7.9, 2.5, 2, DARK, .08)
    for side in (-1, 1):
        broad.box(s+side*1.55, -.5, .75, .6, 6.9, TRIM, .2)
    broad.box(s, 5.5, 2.4, .5, .95, TRIM, .2)
    broad.box(s, 6.4, 4.5, 1.1, .5, PALE, .4)
    if m.detail:
        broad.box(s, 6.9, 3.9, .5, .55, TRIM, .28)
        broad.arch(s, 7.4, 1.5, 1.5, PALE, .5, 8)
    # Pine Street: tall glazed bays between broad piers, service door to the east.
    start, pitch = 5.3, (pine.length-5.3-3.1)/10
    for i in range(10):
        s = start+pitch*(i+.5)
        pine.panel(s, 1, 2.05, 8.7, DARK, .08)
        if i % 4 == 1:
            pine.panel(s, 1.2, 1.8, 3.6, window("3b4a55"), .13)
        if m.detail:
            pine.panel(s, 5.1, 2.05, .55, FRAME, .14)
            pine.box(s-pitch/2, 9.5, pitch-1.95, .34, .6, TRIM, .12)
    pine.panel(2.9, 0, 2, 4, FRAME, .16)
    for side in (-1, 1):
        pine.box(2.9+side*1.35, -.5, .6, .5, 5.4, TRIM, .16)
    pine.box(2.9, 4.9, 3.9, .8, .6, PALE, .3)
    if m.detail:
        for a, b in ((0, 5.3), (pine.length-3.1, pine.length)):
            pine.box((a+b)/2, 9.5, b-a, .3, .6, TRIM, .1)
        pine.box(pine.length/2, -.6, pine.length, .36, 1.45, STONE, .1)

    band(m, 1, 10.3, 1.55, .3, STONE)
    band(m, 1, 11.85, .6, .85, PALE)
    # Third floor. Plain pedestals and piers stand where carved figures appear.
    for i in range(count):
        sash(m, broad, lo+step*(i+.5), 13.2, 1.85, 3, sill=False)
        if i:
            s = lo+step*i
            broad.box(s, 12.45, .95, .75, .75, TRIM, .3)
            broad.box(s, 13.2, .62, .44, 3.1, PALE, .24)
    sash(m, broad, (hi+1.6+broad.length-.7)/2, 13.2, 1.85, 3, sill=False)
    for s in bays(pine)[0]:
        sash(m, pine, s, 13.2, 1.8, 3)
    band(m, 1, 16.75, .55, .35, STONE)
    band(m, 1, 17.3, .45, .7, PALE)


def shaft(m):
    body = ring(1)
    m.prism(body, 10.3, 76.4, STONE, "a59d8e")
    for w in m.walls(body)[2:]:
        centres, step = bays(w)
        floors = [(18.6, 2.45)]+[(22.95+3.95*i, 2.35) for i in range(10)]
        if m.detail:
            # Continuous shadow joints pass behind the panes and band every pier.
            for z, _ in floors:
                for k in range(5):
                    w.panel(w.length/2, z+.03+k*.55, w.length, .15, JOINT, .025)
        for z, h in floors:
            for s in centres:
                sash(m, w, s, z, 1.72, h)
        for i, s in enumerate(centres):
            sash(m, w, s, 62.6, 1.7, 2.6, arch=True)
            if m.detail:
                w.box(s, 64.95, .4, .34, .5, PALE, .14)
        if w.angle < 0:
            # Simple brackets preserve the two emphatic Broadway bays.
            for i in (3, 7):
                for side in (-1, 1):
                    w.box(centres[i]+side*1.42, 58.9, .55, .7, 5.2, PALE, .28)
                w.box(centres[i], 62.05, 3.4, .5, .35, TRIM, .2)
    band(m, 1, 21.65, .4, .22, TRIM)
    if m.detail:
        band(m, 1, 61.75, .3, .25, TRIM)
    band(m, 1, 65.5, .6, .6, PALE)


def cap(m):
    body = ring(1, True)
    m.prism(body, 76.4, 84.4, STONE, "b5ac9b")
    m.prism(LEDGE, 76.4, 88.8, STONE, ROOF)
    m.prism(ring(1.55, True), 84.4, 91.9, STONE, ROOF)
    for w in m.walls(body)[-2:]:
        centres, step = bays(w)
        for s in centres:
            sash(m, w, s, 67, 1.6, 1.8, sill=False)
            sash(m, w, s, 70.8, 1.7, 2.7, sill=False)
            sash(m, w, s, 75.05, 1.6, 2.3, sill=False)
            sash(m, w, s, 79.55, 1.6, 1.8, sill=False)
            if m.detail:
                w.arch(s, 73.45, 2.1, 1.05, PALE, .16, 6)
                w.box(s, 73.5, 2.2, .4, .22, TRIM, .16)
        for i in range(12):
            s = centres[0]-step/2+i*step
            if m.detail:
                w.box(s, 70.2, .72, .55, 7.2, PALE, .2)
                w.box(s, 77.35, 1.05, .75, .65, TRIM, .25)
                w.box(s, 78.95, .5, .36, 2.7, TRIM, .14)
                w.box(s, 66.3, .6, .3, 3.1, TRIM, .1)
            else:
                w.panel(s, 70.2, .8, 7.8, PALE, .25)
        if m.detail:
            n = round(w.length/1.05)
            for i in range(n):
                w.box((i+.5)*w.length/n, 82.75, .42, .75, .8, TRIM, .42)
    band(m, 1, 69.55, .5, .5, TRIM)
    band(m, 1, 78, .7, .45, TRIM)
    band(m, 1, 82, .75, .3, STONE)
    band(m, 1, 83.55, .85, 1, PALE)
    # Two set-back floors above the great cornice.
    for w in m.walls(ring(1.55, True))[-2:]:
        centres, step = bays(w)
        for s in centres:
            for z in (85.2, 88.55):
                sash(m, w, s, z, 2.1, 1.75, sill=False)
        for i in range(12):
            s = centres[0]-step/2+i*step
            if m.detail:
                w.box(s, 84.4, .7, .4, 6.3, PALE, .16)
                w.box(s, 90.1, .9, .7, .5, TRIM, .22)
            else:
                w.panel(s, 84.4, .7, 6.3, PALE, .2)
    band(m, 1.55, 90.75, .45, .3, TRIM)
    band(m, 1.55, 91.2, .7, .75, PALE, ROOF)
    # Quiet party walls and light court.
    for w in m.walls(body)[:-2]:
        n = max(1, round(w.length/4.3))
        for z in (77.8, 81.4, 85.4, 88.6):
            for s in bays(w, n, .5)[0]:
                sash(m, w, s, z, 1.5, 1.8, .07, sill=False)


def crest(m, w):
    """A blank palmette silhouette lines the penthouse parapet."""
    z = 100.4
    if not m.detail:
        for sign in (-1, 1):
            p, q = (w.length, 0) if sign < 0 else (0, w.length)
            m.quad(w.pt(p, z, .3), w.pt(q, z, .3), w.pt(q, z+.85, .3), w.pt(p, z+.85, .3), PALE)
        return
    n = round(w.length/1.15)
    for i in range(n):
        s, r = (i+.5)*w.length/n, .5*w.length/n
        shape = [w.pt(s+r*x, z+y, .3) for x, y in
                 ((-.55, 0), (.55, 0), (.98, .55), (.55, .98), (0, 1.12), (-.55, .98), (-.98, .55))]
        for a, b in zip(shape[1:], shape[2:]):
            m.tri(shape[0], a, b, PALE)
            m.tri(shape[0], b, a, TRIM)


def penthouse(m):
    m.prism(PENT, 91.9, 100.4, "d6cebd", ROOF)
    walls = m.walls(PENT)
    for w, n in zip(walls[:3], (10, 8, 2)):
        for z in (93, 96.6):
            for s in bays(w, n, .8)[0]:
                sash(m, w, s, z, 1.8, 2, sill=False)
        w.box(w.length/2, 99.3, w.length+.5, .5, 1.1, TRIM, .2)
        crest(m, w)
    m.prism(LIFT, 91.9, 103.7, "c9bda7", ROOF)
    m.prism(TANK, 91.9, 101.3, "c9bda7", ROOF)
    x, y = -1.75, -17.85
    m.column(x, y, 101.3, 2.6, 5.1, STEEL, 20 if m.detail else 10, cap=False)
    m.column(x, y, 106.4, 2.75, 1.2, metal("a4acac"), 20 if m.detail else 10, upper=.12)
    # Surveyed positions of the three cooling cells beside the court.
    angle = atan2(4.5, 3.45)
    for x, y in ((.8, -6.43), (-1.95, -3.98), (-4.76, -1.67)):
        m.box(x, y, 100.9, 5.5, 2.75, 3, STEEL, angle, bottom=False)
        if m.detail:
            for z in (101.2, 101.9, 102.6):
                m.box(x, y, z, 5.56, 2.81, .18, metal("7f8788"), angle, bottom=False)
        u, v = x+.7*cos(angle), y+.7*sin(angle)
        m.column(u, v, 103.9, 1.18, .4, metal("a4acac"), 14 if m.detail else 8, cap=metal("4a5154"))
        if m.detail:
            for k in range(3):
                m.box(u, v, 104.31, 2.1, .16, .05, STEEL, angle+k*pi/3, bottom=False)
    for x, y, a, b, h in ((4, 3.6, 2.7, 1.5, 2.2), (10.5, .8, 3.2, 1.1, 1.5)):
        m.box(x, y, 100.4, a, b, h, "d8d1c1", angle, bottom=False)
    if m.detail:
        # Low equipment frame and two aerial dishes seen on the open roof.
        for k in (-1.7, 0, 1.7):
            m.box(.4+k*cos(angle), 6.5+k*sin(angle), 100.8, .2, 3.8, .22, FRAME, angle)
            m.box(.4-k*sin(angle), 6.5+k*cos(angle), 101.03, 3.8, .2, .2, FRAME, angle)
        for x, y, r in ((-13.4, -3.2, 1.6), (-6.5, 9.7, 1.1)):
            m.column(x, y, 100.4, .14, 1.2, FRAME, 6)
            m.column(x, y, 101.6, .25, .6, STEEL, 12, upper=r, cap=metal("7d8280"))


def build(m):
    base(m)
    shaft(m)
    cap(m)
    penthouse(m)
