"""Dock 72, the stepped office building on a pier at the Brooklyn Navy Yard.

Local x runs from the bay end (north-west) to the Navy Yard end, y toward the
north-east. Plan and full height follow the city footprint record. Floor and
bay counts come from looking at photographs, and their sizes are estimates.
"""
from art import clear_glass, glass, pavers, rectangle, room_window, window
from details import shrub

LONG, HALF = 162.62, 13.33          # surveyed plan, half of the 26.66 m width
TOP = 80.16                         # surveyed roof, 263 ft
SOFFIT, FLOOR = 11.0, 4.42          # estimated from 13 framed floors
IN = .45                            # depth of the frame in front of the glass
BAND, POST = .48, .42               # half widths of the frame

FRAME = "d6d5ce"
GLASS = "5288b2"
BLUE = glass(GLASS)
RED = "b8404d"
UNDER = "9c4034"
SLATE = "4c565c"
DARK = "596166"
LOUVER = "868e91"
ROOF = "cfc9bd"
DECK = pavers("bcb9b0")
MULLION = "35566f"
GREEN = "7f9459"

END = 11.5
BAY = (LONG-2*END)/15
L = [-LONG/2] + [-LONG/2+END+BAY*i for i in range(16)] + [LONG/2]
SOUTH = L[16]+7.5                   # the middle block stops short of the base


def z(row): return SOFFIT+FLOOR*row


# Glass volumes: first row, last row, start, end, framed start, framed end.
FLOORS = [
    (0, 4, L[0], L[17], True, True), (4, 5, L[2]+2.6, L[17], False, True),
    (5, 6, L[2], L[16], True, False), (6, 7, L[2], SOUTH, True, True),
    (7, 8, L[3]+2.6, SOUTH, False, True), (8, 9, L[3], SOUTH, True, True),
    (9, 10, L[3], L[16]-6.5, True, False), (10, 11, L[4]+2.6, L[16], False, True),
    (11, 12, L[4], L[16], True, True), (12, 13, L[5], L[16], False, True)]

# Bays (numbered from the bay end) inside the pale frame, floor by floor.
def bays(*spans): return {i for a, b in spans for i in range(a-1, b)}
GRID = [bays((1, 17)), bays((1, 17)), bays((1, 6), (8, 17)), bays((1, 4), (8, 17)),
        bays((6, 13), (15, 17)), bays((3, 4), (7, 13)), bays((3, 5), (8, 11), (13, 17)),
        bays((8, 11), (14, 17)), bays((4, 6), (8, 12), (15, 17)), bays((4, 5), (9, 13)),
        bays((7, 7), (9, 13), (15, 16)), bays((5, 7), (9, 12), (15, 16)),
        bays((5, 7), (9, 12), (14, 16))]

# Projecting blocks seen from each end: first row, last row, x, facing direction.
ENDS = [(0, 4, L[0], -1), (5, 7, L[2], -1), (8, 10, L[3], -1), (11, 13, L[4], -1),
        (0, 5, L[17], 1), (6, 9, SOUTH, 1), (10, 13, L[16], 1)]


def line(i, row):
    """The last frame line moves in where the middle block is shorter."""
    return SOUTH if i == 17 and row > 5 else L[i]


def runs(items):
    out = []
    for i in sorted(items):
        if out and out[-1][1] == i:
            out[-1][1] = i+1
        else:
            out.append([i, i+1])
    return out


def block(m, x0, x1, y0, y1, a, b, paint, cap=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, a, x1-x0, y1-y0, b-a, paint,
          top=cap or paint, bottom=bottom)


def facade(m, side):
    w = m.wall((-LONG/2, -HALF), (LONG/2, -HALF)) if side < 0 else \
        m.wall((LONG/2, HALF), (-LONG/2, HALF))
    def at(x): return x+LONG/2 if side < 0 else LONG/2-x

    def strip(x0, x1, a, b, tint, out):
        s = sorted((at(x0), at(x1)))
        m.quad(w.pt(s[0], a, out), w.pt(s[1], a, out), w.pt(s[1], b, out), w.pt(s[0], b, out), tint)

    def reveal(x, a, b, turn):
        """The edge of a post. turn is +1 when it faces increasing x."""
        p, q = w.pt(at(x), a), w.pt(at(x), a, -IN)
        if turn*side > 0:
            p, q = q, p
        m.quad(p, q, (*q[:2], b), (*p[:2], b), FRAME)

    # Floor bands. Each is continuous, with the posts fitted between them.
    for k in range(14):
        above = GRID[k] if k < 13 else set()
        below = GRID[k-1] if k else set()
        for i, j in runs(above | below):
            # A line at the edge of a frame covers the whole corner post.
            row = k if (j-1) in above else k-1
            lo = L[i] if i in (0, 2, 3, 4) and (k, i) in LOWEDGE else L[i]-POST
            hi = line(j, row)
            hi += 0 if (k, j) in HIGHEDGE else POST
            a, b = z(k)-BAND, z(k)+BAND
            strip(lo, hi, a, b, FRAME, 0)
            s = sorted((at(lo), at(hi)))
            p, q = w.xy(s[0]), w.xy(s[1])
            r, t = w.xy(s[1], -IN), w.xy(s[0], -IN)
            m.quad((*p, b), (*q, b), (*r, b), (*t, b), FRAME)
            m.quad((*t, a), (*r, a), (*q, a), (*p, a), FRAME)
            if m.detail:
                reveal(lo, a, b, -1)
                reveal(hi, a, b, 1)
    for row, framed in enumerate(GRID):
        a, b = z(row)+BAND, z(row+1)-BAND
        for i in sorted({i for i in framed} | {i+1 for i in framed}):
            x = line(i, row)
            x0, x1 = x-POST, x+POST
            if (row, i) in STARTS: x0, x1 = x, x+2*POST
            if (row, i) in STOPS: x0, x1 = x-2*POST, x
            strip(x0, x1, a, b, FRAME, 0)
            if m.detail:
                reveal(x0, a, b, -1)
                reveal(x1, a, b, 1)
        # Red spandrels behind each framed opening, deeper on the top floor.
        for i, j in runs(framed - ({4} if row == 12 else set())):
            x0, x1 = L[i], line(j, row)-.05
            if (row, i) in STARTS: x0 += .5
            strip(x0, x1, a, a+.32, RED, -IN+.06)
            strip(x0, x1, b-(1.05 if row == 12 else .32), b, RED, -IN+.06)

    # Windows. Rooms are a third of a bay. Only occupied ones need their own face.
    for first, last, x0, x1, *_ in FLOORS:
        for row in range(first, last):
            for i in range(17):
                left, right = max(L[i], x0+.5), min(L[i+1], x1-.5)
                if right-left < 3:
                    continue
                framed = i in GRID[row]
                edge = .5 if framed else .06
                left, right = left+edge, right-edge
                step = (right-left)/3
                for n in range(3):
                    paint = room_window(GLASS, left+step*(n+.5), side*HALF, z(row))
                    if paint.kind != BLUE.kind:
                        strip(left+step*n+.06, left+step*(n+1)-.06, z(row)+(.86 if framed else .7),
                              z(row+1)-(1.6 if framed and row == 12 else .86), paint, -IN+.03)
                if m.detail:
                    count = 6
                    for n in range(1, count):
                        x = left+(right-left)*n/count
                        strip(x-.045, x+.045, z(row)+(.8 if framed else 0),
                              z(row+1)-(.8 if framed else 0), MULLION, -IN+.045)
            if m.detail:
                # Unframed curtain wall has a dark band at the floor line.
                for i, j in runs(set(range(17)) - GRID[row]):
                    a, b = max(L[i], x0)+.45, min(L[j], x1)-.45
                    if b > a:
                        strip(a, b, z(row)+.5, z(row)+.66, MULLION, -IN+.06)
                        strip(a, b, z(row+1)-.66, z(row+1)-.5, MULLION, -IN+.06)


STARTS = {(r, i) for a, b, i in ((0, 4, 0), (5, 7, 2), (8, 10, 3), (11, 13, 4)) for r in range(a, b)}
STOPS = {(r, 17) for r in (0, 1, 2, 3, 4, 6, 7, 8)} | {(r, 16) for r in (10, 11, 12)}
LOWEDGE = {(k, i) for a, b, i in ((0, 4, 0), (5, 7, 2), (8, 10, 3), (11, 13, 4)) for k in range(a, b+1)}
HIGHEDGE = {(k, 17) for k in range(10)} | {(k, 16) for k in range(10, 14)}


def end_wall(m, first, last, x, face):
    """A single glazed picture frame across the full width of each block."""
    inner = HALF-IN
    x0, x1 = sorted((x, x-face*IN))
    a, b = z(first), z(last)
    for v in (a, b):
        block(m, x0, x1, -inner, inner, v-BAND, v+BAND, FRAME, bottom=True)
    for s in (-1, 1):
        y0, y1 = sorted((s*inner, s*(inner-.5)))
        block(m, x0, x1, y0, y1, a+BAND, b-BAND, FRAME)
        # Return of the corner post, flush with the outer frame.
        p, q = (x, s*inner), (x, s*HALF)
        if face*s < 0: p, q = q, p
        m.quad((*p, a-BAND), (*q, a-BAND), (*q, b+BAND), (*p, b+BAND), FRAME)
    w = m.wall((x, inner), (x, -inner)) if face < 0 else m.wall((x, -inner), (x, inner))
    n = 15
    step = (w.length-1)/n
    for row in range(first, last):
        if first == 11 and row == 12:
            continue
        for i in range(n):
            s = .5+step*(i+.5)
            # Rooms are three panes wide.
            px, py, pz = w.pt(.5+step*(i//3*3+1.5), z(row))
            paint = room_window(GLASS, px, py, pz)
            if paint.kind != BLUE.kind and i % 3 == 0:
                w.panel(s+step, z(row)+.75, step*3-.1, FLOOR-1.6, paint, -IN+.03)
        if m.detail:
            for i in range(1, n):
                w.panel(.5+step*i, z(row)+(BAND if row == first else 0), .09,
                        FLOOR-(BAND if row == first else 0)-(BAND if row == last-1 else 0), MULLION, -IN+.05)
            for v in ([z(row)+.6] if row > first else [])+([z(row+1)-.6] if row < last-1 else []):
                w.panel(w.length/2, v-.05, w.length-1, .1, MULLION, -IN+.07)


def strut(m, x0, x1, y, top):
    """A leaning concrete leg, square in section."""
    r, d = .52, .55
    b = [(x0-r, y-d), (x0+r, y-d), (x0+r, y+d), (x0-r, y+d)]
    m.prism(b, 0, top, "b4b4ae", cap=False, roof=[(x+x1-x0, v) for x, v in b])


def guard(m, x0, x1, y, a):
    m.quad((x0, y, a), (x1, y, a), (x1, y, a+1), (x0, y, a+1), clear_glass("a9cbd8"))
    m.beam((x0, y, a+1), (x1, y, a+1), .05, SLATE, 3)


def terrace(m, x0, x1, level, seed):
    """Planting on the setbacks."""
    x, w = (x0+x1)/2, min(3.2, (x1-x0)*.42)
    for s in (-1, 1):
        y = s*5.0
        m.box(x, y, level, w, 7.4, .55, DARK, top=GREEN, bottom=False)
        if m.detail:
            for i in range(5):
                shrub(m, x+(.5 if (i+seed) % 2 else -.5), y-2.8+1.4*i, level+.5,
                      .5+.12*((i*7+seed) % 3), ("7d9450", "92a35c", "a08d57")[(i+seed) % 3], 6)


def build(m):
    inner = HALF-IN
    # Raised ground floor and lobby, set behind the leaning columns.
    x0, x1 = L[1]+1.5, L[16]+1
    block(m, L[0]+4, L[17]-2, -11.4, 11.4, 0, .9, "aaa9a2", DECK)
    mid = L[9]
    block(m, x0, mid, -10, 10, .9, SOFFIT-BAND, glass("4a7087"), cap=False)
    block(m, mid, x1, -10, 10, .9, SOFFIT-BAND, LOUVER, cap=False)
    for s in (-1, 1):
        w = m.wall((x0, -10), (mid, -10)) if s < 0 else m.wall((mid, 10), (x0, 10))
        n = 24
        for i in range(n):
            c = w.length*(i+.5)/n
            for v, h in ((1.2, 4.1), (5.8, 4.1)):
                paint = room_window("4a7087", *w.pt(c, v))
                if paint.kind != BLUE.kind:
                    w.panel(c, v, w.length/n-.25, h, paint, .03)
            if m.detail:
                w.panel(w.length*(i+1)/n-.06, .9, .12, SOFFIT-BAND-.9, MULLION, .05)
        if m.detail:
            w.panel(w.length/2, 5.4, w.length, .28, MULLION, .07)
            v = m.wall((mid, -10), (x1, -10)) if s < 0 else m.wall((x1, 10), (mid, 10))
            for k in range(8):
                v.panel(v.length/2, 1.6+k*1.05, v.length-.6, .3, "6d767a", .05)
        for i in range(0, 17, 2):
            c = (L[i]+L[i+1])/2
            lo = L[i]+(1.8 if i == 0 else .1)
            hi = L[i+1]-(1.8 if i == 16 else .1)
            strut(m, c-1.15, lo, s*(HALF-.8), SOFFIT-BAND)
            strut(m, c+1.15, hi, s*(HALF-.8), SOFFIT-BAND)
    # Steps and glazed entry facing the Navy Yard.
    w = m.wall((x1, -10), (x1, 10))
    w.panel(10, 1.1, 12, 7.6, glass("4a7087"), .06)
    w.panel(7, 1.3, 2.6, 3.2, window("4a7087"), .1)
    if m.detail:
        for i in range(3):
            block(m, L[17]-2+i*.7, L[17]-1.3+i*.7, -7, 7, 0, .68-.22*i, "b9b8b1")
        for i in range(9):
            w.panel(4+1.5*i, 1.1, .1, 7.6, MULLION, .12)

    # Glass volumes, terraces and undersides.
    under = None
    for a, b, x0, x1, f0, f1 in FLOORS:
        x0, x1 = x0+(IN if f0 else 0), x1-(IN if f1 else 0)
        ring = rectangle((x0+x1)/2, 0, x1-x0, 2*inner)
        m.sides(ring, z(a), ring, z(b), BLUE)
        if under is None:
            m.quad(*[(*p, z(0)-BAND+.03) for p in ring[::-1]], DARK)
        else:
            for u, v in ((under[0], x0), (x1, under[1])):
                if v-u > .01:
                    m.quad((u, -inner, z(a)+.12), (v, -inner, z(a)+.12),
                           (v, inner, z(a)+.12), (u, inner, z(a)+.12), DECK)
            for u, v in ((x0, under[0]), (under[1], x1)):
                if v-u > .01:
                    m.quad((u, inner, z(a)-.1), (v, inner, z(a)-.1),
                           (v, -inner, z(a)-.1), (u, -inner, z(a)-.1), UNDER)
        under = x0, x1
    roof = z(13)+.12
    m.quad((under[0], -inner, roof), (under[1], -inner, roof), (under[1], inner, roof),
           (under[0], inner, roof), ROOF)
    # Slim columns in the open recesses below the overhangs.
    for row, xs in ((4, L[2]), (7, L[3]), (10, L[4]), (5, SOUTH), (9, L[16])):
        x = xs+(1.0 if xs < 0 else -1.0)
        for y in (-inner+.7, 0, inner-.7):
            m.box(x, y, z(row)+.12, .55, .55, FLOOR-.24, DARK, top=False, bottom=False)

    for side in (-1, 1):
        facade(m, side)
    for data in ENDS:
        end_wall(m, *data)
    # Back of the open frame on the highest bay terrace.
    block(m, L[4]+IN, L[4]+.95, -inner, inner, z(13)-BAND, z(13)+BAND, FRAME, bottom=True)
    for s in (-1, 1):
        y0, y1 = sorted((s*inner, s*(inner-.5)))
        block(m, L[4]+IN, L[5], y0, y1, z(13)-BAND, z(13)+BAND, FRAME, bottom=True)

    terrace(m, L[0]+4, L[2]-2, z(4)+.12, 0)
    terrace(m, L[2]+1, L[3], z(7)+.12, 1)
    terrace(m, L[3]+1, L[4], z(10)+.12, 2)
    terrace(m, L[4]+1, L[5], z(12)+.12, 3)
    terrace(m, L[16]+.5, SOUTH, z(9)+.12, 1)

    # Penthouse, rooftop plant and the tall dark enclosure at the Yard end.
    p0, p1, p2, p3 = L[5]+4, L[9]+3, L[13]+3, L[16]-2.8
    head = z(13)+4.7
    block(m, p0, p1, -9.9, 8.9, roof, head, BLUE, ROOF)
    block(m, p1, p2, -10.9, 10.4, roof, head, SLATE, ROOF)
    block(m, p2+2, p3, -11.2, 10.6, roof, TOP, SLATE, "c3b9a7")
    block(m, p1+7, p1+26, -4.6, 5.2, head, head+3.4, SLATE, ROOF)      # bulkhead
    c = p1+30.6
    m.box(c, .3, head, 6.4, 12.4, 2.5, LOUVER, top="8f9695", bottom=False)
    for y in (-3.8, .3, 4.4):
        m.column(c, y, head+2.5, 1.75, .55, "aeb4b3", 14 if m.detail else 8, cap="4d5557")
    m.box(p1+3, -.6, head, 3.6, 4.4, 2.2, "d2d3cf", bottom=False)
    m.box(p2+6, 1.6, TOP-.55, 2.6, 3.4, .5, "d2d3cf", bottom=False)
    if m.detail:
        w = m.wall((p2+2, -11.2), (p3, -11.2)), m.wall((p3, -11.2), (p3, 10.6)), m.wall((p3, 10.6), (p2+2, 10.6))
        for v in w:
            for k in range(1, 6):
                v.panel(v.length/2, roof+k*1.95, v.length-.3, .09, "3d464b", .04)
        w[0].panel(w[0].length*.68, TOP-4.2, 5, 1.5, "343c41", .07)
        for v in (m.wall((p0, -9.9), (p1, -9.9)), m.wall((p1, 8.9), (p0, 8.9)), m.wall((p0, 8.9), (p0, -9.9))):
            n = round(v.length/2.4)
            v.row(n-1, roof, head-roof, .1, MULLION, v.length/n/2, .05)
        for x, y in ((p0+9, -1), (p0+13, 5)):
            m.box(x, y, head, 1.6, 1.3, 1.1, "aab0ae", bottom=False)
        for s in (-1, 1):
            y = s*(HALF-.25)
            for a, b, k in ((L[0]+.3, L[2]+2, 4), (L[2]+.3, L[3]+2, 7), (L[3]+.3, L[4]+2, 10),
                            (L[5], L[16]-.3, 13), (L[16]+.2, SOUTH-.3, 9)):
                guard(m, a, b, y, z(k)+BAND)
        for x, k in ((L[0]+.25, 4), (L[2]+.25, 7), (L[3]+.25, 10), (SOUTH-.25, 9), (L[17]-.25, 5)):
            a = z(k)+BAND
            m.quad((x, -HALF+.3, a), (x, HALF-.3, a), (x, HALF-.3, a+1), (x, -HALF+.3, a+1), clear_glass("a9cbd8"))
            m.beam((x, -HALF+.3, a+1), (x, HALF-.3, a+1), .05, SLATE, 3)


AT = [-73.97253959, 40.70078391]
PLACE = dict(name="Dock 72", at=AT, angle=-49.09, group="attraction", detail=52,
             view=[-6, 0, 34, 17.55, 62, 74],
             replace=[rectangle(0, 0, LONG-1, 2*HALF-1)],
             area=rectangle(0, 0, LONG, 2*HALF))
