"""CINTERMEX · Monterrey, Nuevo León."""
from math import cos, pi, sin

from art import metal, silvered, standing_seam, window


PLACE = dict(
    name='CINTERMEX',
    at=[-100.2879, 25.67816],
    angle=-6.5,
    group='building',
    view=[-38.2, -10.35, 1.7, 17.09, 56, 43],
    detail=185,
    replace=[[[-173.9, 12.1], [-146.1, 12.1], [-146.1, -18.6], [-119.5, -18.6], [-119.5, -101],
      [-124, -106], [-124, -113.5], [-112, -125.5], [-106, -125.5], [-100, -120],
      [29.3, -120], [29.3, -93], [97, -93], [104, -99.4], [111, -99.4], [115, -93],
      [125, -90], [125, 2.5], [109, 2.5], [109, 13], [105, 15], [105, 105], [32, 105],
      [32, 106], [-116, 106], [-173.8, 104]]],
    lot={'ground': [[-175.12, 10.88], [-147.32, 10.88], [-147.32, -19.82], [-120.72, -19.82],
                [-120.72, -100.53], [-125.22, -105.53], [-125.22, -114.01],
                [-112.51, -126.72], [-105.53, -126.72], [-99.53, -121.22], [30.52, -121.22],
                [30.52, -94.22], [96.53, -94.22], [103.53, -100.62], [111.68, -100.62],
                [115.79, -94.04], [126.22, -90.91], [126.22, 3.72], [110.22, 3.72],
                [110.22, 13.75], [106.22, 15.75], [106.22, 106.22], [33.22, 106.22],
                [33.22, 107.22], [-116.02, 107.22], [-175.02, 105.18]],
     'surface': 'plaza'},
)


# X follows the barrel from the street to the park. The stepped block south
# of the spine belongs to the convention center. The hotel is separate.
STONE = "d5d0bf"
PANEL = metal("d6d7d0")
RIM = "ebe7dc"
RIB = metal("a3a8a4")
GREY = "777f81"
ZINC = metal("b5bab6")
IRON = "3e474d"
DARK = "283336"
TRUSS = "ac2227"
RED = "d02d35"
GOLD = "f2ae19"
GLAZING = silvered("245e72")
LOBBY = silvered("3b7182")
BLACK = silvered("2c3a47")


def roof(m, x0, y0, x1, y1, h, n):
    # Standing seam with narrow parapets, internal drains and expansion joints.
    x, y = (x0+x1)/2, (y0+y1)/2
    w, d = x1-x0, y1-y0
    for u in (x0+.29, x1-.29):
        m.box(u, y, h, .58, d, .43, PANEL, top=RIM, bottom=False)
    for v in (y0+.29, y1-.29):
        m.box(x, v, h, w-1.16, .58, .43, PANEL, top=RIM, bottom=False)
    if m.detail:
        for i in range(1, n):
            m.box(x0+i*w/n, y, h, .34, d-1.3, .18, RIB, bottom=False)
        for v in (y0+1.5, y1-1.5):
            m.box(x, v, h, w-1.32, .33, .105, GREY, bottom=False)


def north(m):
    # A2 through F. The east halls are slightly taller. The loading dock
    # follows the north face, behind and clear of the glazed public entrances.
    for a, b, h, paint, bays in [(-120.6, 31.7, 16.9, "b9bcb8", 8),
                                  (31.7, 104.6, 19.5, "c4c3b8", 4)]:
        m.box((a+b)/2, 58.4, 0, b-a, 91.8, h, PANEL,
              top=standing_seam(paint), bottom=False)
        roof(m, a, 12.5, b, 104.3, h, bays)
        w = m.wall((b, 104.3), (a, 104.3))
        w.panel(w.length/2, .15, w.length-.12, 6.25, GREY)
        w.row(bays, .9, 4.91, 6.74, DARK, out=.12)
        for i in range(0, bays, 2):
            m.light(*w.pt((i+.5)*w.length/bays, 5.95, .72), 7.1, "ffeac4")
        if m.detail:
            for i in range(bays):
                p = (i+.5)*w.length/bays
                w.panel(p, 1.18, 6.1, 4.26, "99a29c", .16)
                w.panel(p, 3.61, 5.8, .51, IRON, .24)
                w.box(p, 6.25, 9.2, 1.42, .34, RIB, out=.72)
                w.panel(p+4.32, 1.01, .86, 2.22, TRUSS, .14)
            for i in range(1, bays*2):
                w.panel(i*w.length/(bays*2), 6.4, .16, h-6.5, RIB, .085)
    m.box(104.6, 55, 0, .29, 76.5, 4.1, GREY, bottom=False)
    if m.detail:
        w = m.wall((104.6, 15), (104.6, 104))
        w.row(7, 6.6, 6.1, .61, RIB)
        w.panel(44, 14.47, 86.7, .72, IRON, .15)


def vault(m):
    # The long steel roof is a raised half barrel. Narrow light bands run
    # transversely over its crest. The lit clerestories sit below the spring.
    x0, x1 = -118.6, 108.4
    m.box(-5.1, .1, 0, x1-x0, 24.8, 20.25, IRON, top=False, bottom=False)
    m.box(-5.1, .1, 18.52, x1-x0+.12, 25.12, 2.58, LOBBY, bottom=False)
    for y in (-12.61, 12.81):
        m.box(-5.1, y, 20.85, x1-x0+.33, .59, .57, GREY)
        for i in range(0, 34, 2 if m.detail else 6):
            m.box(x0+i*(x1-x0)/33, y, 15.43, .28, .33, 5.62, TRUSS)
    n = 14 if m.detail else 8

    def arch(x, i):
        t = pi*i/n
        return x, .1-12.47*cos(t), 21.08+10.36*sin(t)

    for i in range(n):
        for x in (x0, x1):
            m.tri((x, .1, 21.05), arch(x, i), arch(x, i+1), PANEL)
        for k in range(32):
            u = x0+(x1-x0)*k/32
            v = x0+(x1-x0)*(k+1)/32
            tint = metal("e7e6db" if k%2 else "bfc8c5")
            m.quad(arch(u, i), arch(v, i), arch(v, i+1), arch(u, i+1), tint)
            if m.detail and k%2 == 0:
                m.wire(arch(u, i), arch(u, i+1), .102, "848e8e")
    for x, side in ((x0, -1), (x1, 1)):
        for i in range(n):
            m.wire(arch(x, i), arch(x, i+1), .19, RIM)
        for i in (-1, 1):
            m.box(x+side*.11, .1+i*10, .1, .43, .44, 20.93, RED)
        if side > 0:
            m.box(x+.23, .1, 1.3, .16, 18.7, 17.4, GLAZING)
            m.box(x+.35, .1, 1.1, .2, 12.1, 3.7, window("668085"))
            m.light(x+.61, 3.6, 5.1, 9.5, "ffdfa8")


def west(m):
    # A1 and the silver screen wrap around a dark glazed corner. The lower
    # canopy and paired, spreading steel legs shelter the pickup area.
    m.box(-147.15, 58.2, 0, 53.1, 91.8, 18.04, STONE,
          top=standing_seam("c5c7bf"), bottom=False)
    roof(m, -173.7, 12.3, -120.6, 104.1, 18.04, 3)
    m.box(-132.34, -2.72, 0, 27.46, 30.45, 22.05, BLACK, top=ZINC, bottom=False)
    m.box(-146.58, -8.7, 5.61, 54.4, 41.9, 10.38, BLACK, top="b8b7ac")
    m.box(-146.58, -8.79, 5.2, 55.4, 42.8, .48, RIM)
    m.box(-132.77, -18.25, .14, 25.1, .16, 4.95, window("425966"))
    m.box(-132.77, -17.88, 0, 25.7, .69, 5.36, IRON, bottom=False)
    # Recessed street entry behind the projecting screen.
    front = m.wall((-146.1, 11.96), (-146.1, -17.19))
    front.panel(14.6, 0, 27.2, 4.8, DARK, .1)
    for u in (5.6, 14.6, 23.6):
        front.panel(u, .13, 7.9, 4.28, BLACK, .18)
        front.panel(u, 4.24, 7.9, .18, PANEL, .25)
        m.light(*front.pt(u, 4.75, .51), 6.21, "ffe2b2")
    for x in (-142.8, -138.6, -134.4, -130.2, -126, -121.8):
        m.box(x, -18.54, .12, .19, .13, 4.94, "819093")
    m.box(-132.6, -18.53, 3.82, 25.3, .16, .21, IRON)
    for x in (-168.1, -151.6, -134.6, -123.4):
        m.box(x, -26.45, 0, .79, .74, .44, IRON, bottom=False)
        for sign in (-1, 1):
            m.beam((x, -26.45, .112), (x+sign*1.31, -26.45, 5.38),
                   .22, IRON, 4, .34)
        m.light(x, -26.65, 4.84, 12, "ffdfa6", True)
    m.box(-173.77, 21.11, 5.61, .26, 17.7, 10.4, BLACK)
    m.box(-173.89, 66.7, 5.61, .15, 73.43, 10.4, ZINC)
    m.box(-133.5, -29.78, 5.61, 27.7, .15, 10.4, ZINC)
    for z in (5.62, 9.06, 12.46, 15.92):
        m.box(-174.08, 36.94, z, .22, 133.09, .15, PANEL)
        m.box(-146.75, -29.96, z, 54.78, .23, .15, PANEL)
    for x in (-166, -157, -127):
        m.light(x, -30.46, 5.45, 9.8, "ffdb9e")
    if m.detail:
        for i in range(50):
            m.box(-146.75+i*.53, -30.02, 5.78, .09, .14, 10.14, PANEL)
        for i in range(76):
            m.box(-174.18, 30.42+.955*i, 5.78, .12, .105, 10.14, PANEL)
        for i in range(3):
            m.box(-146.04, -14+i*11.3, 17.13, .25, .38, 4.49, RIB)
        for i in range(32):
            y = -28.3+i*4.16
            m.box(-174.05, y, 5.69, .19, .21 if i < 14 else 1.19, 10.2, RIB)
        for i in range(12):
            m.box(-172.5+i*4.4, -29.91, 5.74, .27 if i < 7 else 1.82, .19, 10.14, RIB)
        for i in range(4):
            m.box(-142+i*6.1, -18.41, .27, .27, .21, 4.76, RIM)
        for z in (6.8, 13.9):
            m.box(-122.9, -18.32, z, 8.6, 1.4, .38, GOLD)
    for x in (-160.2, -134.1):
        m.box(x, 104.16, .2, 7.17, .19, 5.6, IRON)


def lattice(m, wall):
    # The signature space frame is open in front and behind. Large chords
    # get their own geometry, finer transverse bracing uses the wire shader.
    mid = wall.length/2
    wall.panel(mid, .94, 14.85, 3.6, DARK, .11)
    for i in range(8):
        x = mid+(i-3.5)*1.817
        wall.panel(x, .98, 1.71, 2.78, window("446a71") if i%4 in (1, 2) else LOBBY, .18)
        wall.panel(x, 3.85, 1.72, .49, window("5e8185"), .19)
        if m.detail:
            wall.box(x+.86, .95, .073, .24, 3.54, IRON, out=.23)
            if i%4 in (1, 2):
                wall.box(x+(.72 if i%4 == 1 else -.72), 1.82, .048, .16, .66, PANEL, out=.31)
    wall.box(mid, 4.42, 15.03, .76, .21, RIM, out=.31)
    wall.panel(mid, 6.2, 15.7, 8.3, GLAZING, .14)
    for i in range(9):
        wall.panel(mid+(i-4)*1.96, 6.14, .146, 8.45, TRUSS, .22)
    for z in (6.15, 8.9, 11.6, 14.38):
        wall.panel(mid, z, 15.8, .15, TRUSS, .25)
    for i in range(4):
        wall.box(mid, .015+i*.236, 22, 7.61-i*.84, .246, "c0b7a9", 3.44-i*.42)
    wall.box(mid, 17.62, 21.9, 6.5, 2.9, PANEL, out=3.06)

    def pt(x, z, front=True):
        return wall.pt(mid+x, z, 6.47 if front else 4.34)

    for sign in (-1, 1):
        for x in (6.83*sign, 10.61*sign):
            for f in (True, False):
                m.beam(pt(x, .8, f), pt(x, 18.52, f), .205, TRUSS, 4)
        for f in (True, False):
            for z in (14.63, 18.49):
                m.beam(pt(0, z, f), pt(sign*10.61, z, f), .181, RED, 4)
            p = 2 if m.detail else 1
            for i in range(p):
                a, b = sign*(6.83+3.78*i/p), sign*(6.83+3.78*(i+1)/p)
                for j in range(7):
                    h = .97+j*2.5
                    m.wire(pt(a, h, f), pt(b, h+2.5, f), .112, RED)
                    m.wire(pt(b, h, f), pt(a, h+2.5, f), .105, TRUSS)
                    if m.detail:
                        m.wire(pt(a, h, f), pt(b, h, f), .079, RED)
                        m.wire(pt(b, h, f), pt(b, h+2.5, f), .08, TRUSS)
                if m.detail:
                    for j in (1, 3, 5, 7):
                        h = .97+j*2.5
                        m.wire(pt(b, h, f), pt(b, h-2.5, not f), .102, TRUSS)
            for i in range(6):
                a, b = sign*10.61*i/6, sign*10.61*(i+1)/6
                m.wire(pt(a, 14.63, f), pt(b, 18.49, f), .107, TRUSS)
                m.wire(pt(a, 18.49, f), pt(b, 14.63, f), .104, RED)
                if m.detail:
                    m.wire(pt(a, 16.4, f), pt(b, 16.4, f), .114, RED)
                    m.wire(pt(a, 14.63, f), pt(a, 18.49, f), .1, RED)
        m.light(*pt(sign*8.66, 1.39), 6.8, "ffad6c", True)
        m.light(*pt(sign*9.22, 17.33), 9.67, "ffe4ba", True)
    m.light(*wall.pt(mid, 2.63, 1.2), 8.2, "ffe5b9")


def offices(m):
    ring = [(-119, -103.5), (-103, -119.5), (-8.2, -119.5),
            (-8.2, -11.5), (-108.3, -11.5), (-108.3, -31.7), (-119, -31.7)]
    m.prism(ring, 0, 20.43, PANEL, standing_seam("bfc1bc"))
    lattice(m, m.wall(*ring[:2]))
    for w, start in ((m.wall(ring[1], ring[2]), 1), (m.wall(ring[-1], ring[0]), -1)):
        def loc(k):
            return k if start == 1 else w.length-k

        # Recesses on both sides of the diagonal entrance carry projecting
        # round glass bays, yellow sun screens and red metal balcony rails.
        w.panel(loc(36), 2.8, 22, 15.04, BLACK)
        w.panel(loc(31.9), 9.02, 13.1, 7.83, GOLD, .17)
        x, y = w.xy(loc(43.82), -.98)
        m.column(x, y, .21, 2.4, 17.65, LOBBY, 14 if m.detail else 8, cap=ZINC)
        for z in (5.09, 10.1, 15.2):
            m.column(x, y, z, 2.53, .18, IRON, 14 if m.detail else 8)
            w.panel(loc(35.7), z, 21.52, .17, RED, .25)
        w.box(loc(36.4), 0, 21.9, .15, 2.98, TRUSS, out=.09)
        if m.detail:
            for i in range(11):
                w.panel(loc(26+i*1.19), 9.17, .16, 7.56, GREY, .22)
            for z in (4.89, 6.19, 8.86, 12.39, 17.02):
                w.panel(loc(31.83), z, 13.08, .093, RED, .285)
            for i in range(1, 9):
                z = i*2.23
                w.panel(loc(12.44), z, 24.65, .082, RIB)
                w.panel(loc((w.length+48)/2), z, w.length-48, .082, RIB)
            for i in range(1, 6):
                w.panel(loc(i*4.22), .4, .114, 19.89, RIB)
        w.panel(loc(57), 1.25, 9.56, 3.59, BLACK)
        w.box(loc(57), 4.89, 10.57, 1.06, .23, GOLD, .53)
        m.light(*w.pt(loc(43), 3.84, 1.2), 9.53, "ffdeba")
    m.box(-113.5, -22, 6.67, 10.65, 18.1, .55, GOLD)
    for z in (8.34, 15.14):
        m.box(-118.77, -22, z, .16, 18, .16, TRUSS)
        m.box(-118.77, -22, z-.56, .16, 18, .11, TRUSS)
        if m.detail:
            for i in range(10):
                m.box(-118.77, -30.85+i*1.96, z-1.15, .084, .073, 1.24, RED)
    m.box(-113.5, -22, 13.47, 10.65, 18.1, .55, GOLD)
    m.light(-119.16, -22, 12.25, 9.6, "ffd49a")
    m.box(-113.2, -22, 0, 10.1, 19.18, 5.95, IRON, bottom=False)
    m.box(-69.4, -67.5, 20.43, 14.92, 14.75, 5.65, RIB, top=PANEL, bottom=False)
    m.box(-28.16, -112.3, 20.43, 17.13, 7.46, 4.52, ZINC, top=PANEL, bottom=False)
    if m.detail:
        for x in (-73, -65.8):
            for y in (-71, -64):
                m.column(x, y, 26.08, 2.31, .56, GREY, 10, cap=IRON)
        for x in (-96, -80, -63, -47, -30, -14):
            m.box(x, -65, 20.43, .34, 103.2, .24, RIB, bottom=False)
        for v in (-108, -81, -54, -27):
            m.box(-69.35, v, 20.43, 14.5, 1.21, .39, ZINC, bottom=False)


def south(m):
    # Meeting rooms and garage beside a recessed strip of lower roof. The
    # broad eastern volume houses the pair of later G and H halls.
    m.box(10.51, -65.2, 0, 37.43, 108.6, 12.27, GREY, bottom=False)
    m.box(10.1, -18.27, 12.27, 37, 12.49, 8.22, STONE, top=ZINC)
    m.box(10.51, -83, 12.27, 37.42, 72.94, 5.72, RIB, top="bdb9ad", bottom=False)
    m.box(10.72, -119.49, .08, 37, .49, 17.65, IRON, bottom=False)
    for i in range(7):
        m.box(10.72, -119.85, .34+i*2.52, 37.1, .44, .66, PANEL)
    for x in (-6.4, .34, 11.22, 20.06, 28.27):
        m.box(x, -119.82, 0, .84, .88, 17.85, RIM, bottom=False)
    if m.detail:
        for i in range(9):
            m.box(8, -27.7-i*1.89, 12.27, 19.1, .71, 1.22, ZINC, bottom=False)
        for u in (1, 16):
            m.box(u, -87, 18, 8, 29, .28, "a2a6a4", bottom=False)
            for v in range(6):
                m.box(u, -99+v*4.6, 18.28, 7.76, .1, .21, PANEL)
    m.box(70.4, -51.6, 0, 80.13, 81.63, 27.67, PANEL,
          top=standing_seam("ccc8bb"), bottom=False)
    roof(m, 30.34, -92.41, 110.46, -10.78, 27.67, 6)
    m.box(117.47, -45.06, 0, 14.84, 92.26, 23.92, ZINC,
          top=standing_seam("b5b7ad"), bottom=False)
    m.box(107.15, -95.19, 0, 7.02, 7.28, 27.74, RIB, top=PANEL, bottom=False)
    a = m.wall((31.1, -92.42), (103.53, -92.42))
    b = m.wall((124.9, -89.9), (124.9, .66))
    for w in (a, b):
        h = 22.5 if w == a else 18.3
        w.panel(w.length/2, h-4.3, w.length-2.7, 4.58, LOBBY, .094)
        w.box(w.length/2, h+.24, w.length-1.84, .59, .38, PANEL, out=.27)
        w.row(4, .64, 5.76, 6.4, GREY, out=.22)
        if m.detail:
            w.row(11, h-4.49, 4.82, .33, PANEL, margin=1.14, out=.21)
            for i in range(5):
                w.panel(1.56+(w.length-3.12)*i/4, 1.02, .24, h-5.36, RIB, .14)
            w.row(4, 3.2, .63, 5.66, IRON, out=.28)
        for i in (.22, .73):
            m.light(*w.pt(i*w.length, h-2.5, .45), 10.9, "ffddac")


def build(m):
    north(m)
    west(m)
    offices(m)
    south(m)
    vault(m)
