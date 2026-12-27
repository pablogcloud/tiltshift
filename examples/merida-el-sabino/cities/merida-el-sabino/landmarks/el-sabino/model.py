"""El Sabino, Temozón Norte, Mérida. Local metres, street to the south."""
from art import rectangle, circle, metal, glass, clear_glass, warm, leaf, pavers

PLACE = dict(
    name="El Sabino",
    at=[-89.62020445, 21.05224565],
    angle=6.45,
    group="attraction",
    view=[0, -1.2, 6.3, 19.55, 54, 32],
    detail=105,
    replace=[
        [
            [9.85, 17.27], [-9.82, 17.26], [-9.83, 9.96], [-3.69, 9.96],
            [-3.70, -1.80], [-9.84, -1.81], [-9.85, -10.74], [-7.25, -10.73],
            [-7.25, -11.97], [-3.70, -11.97], [-3.70, -17.26], [9.82, -17.25],
        ]
    ],
    lot=dict(
        ground=[-10.5, -25.1, 10.5, 25.4],
        surface="plaza",
    ),
)

WALL = "eee8dc"
SLAB = "d5cebf"
SHADE = "b2afa1"
FRAME = metal("30343a")
MESH = metal("8a5443")
ROOT = 3.02
FLOOR = 3.0
ROOF = ROOT + 3*FLOOR


def pad(m, x, y, z, w, d, tint):
    m.cap(rectangle(x, y, w, d), z, tint)


def frame(m, x, y, z, w, d, h, tint=WALL):
    m.box(x, y, z, w, d, h, tint, bottom=False)


def foliage(m):
    # A separate shaded garden behind the street wall and a green eastern setback.
    for x, y, h in [(-8.6, -19.15, 5.4), (-7.54, -22.95, 5.67),
                     (-.58, -23.15, 5.94), (6.32, -23.16, 5.06),
                     (8.36, -12.9, 6.1), (8.41, -7.83, 5.75),
                     (8.44, .81, 6.3), (8.38, 8.6, 5.5), (8.48, 14.34, 6.8),
                     (-5.4, 23.1, 4.5), (-.5, 23.1, 4.7), (5.8, 23.27, 4.9)]:
        if y < -22:
            m.column(x, y, .048, .59, .095, "bca785", 12 if m.detail else 7)
            m.column(x, y, .15, .45, .03, "6e7446", 12 if m.detail else 7)
        m.tree(x, y, .20 if x > 8 else .15, h, "palm" if x > 8 else "tree")
    for x in [-8.1, -3.9, 4.32, 8.48]:
        m.light(x, -21.7, .43, 3.2, "ffca8b")


def garage(m):
    pad(m, 0, 0, .022, 19.87, 49.88, "d3cdbe")
    pad(m, 0, -23.3, .041, 19.9, 3.29, pavers("ddcfae"))
    # Low garden edging keeps the planted recess visible beside the parking deck.
    frame(m, 8.57, 1.44, .052, 2.34, 38.2, .17, "8d9c65")
    frame(m, 7.37, 1.44, .041, .103, 38.2, .207, "c9b589")
    frame(m, -5.83, 22.96, .071, 7.54, 3.09, .109, "879958")
    frame(m, 4.43, 23, .071, 10.35, 3.09, .109, "7a9252")
    # Separated supports let light pass below the flats.
    for s in (-1, 1):
        frame(m, s*9.9, 1.64, .03, .16, 46.26, 2.45, "d6d0bc")
    frame(m, 0, 24.9, .03, 19.92, .19, 2.45, "d6d0bc")
    for x in (-7.43, -1.28, 6.58):
        for y in (-16.1, -10.81, -5.63, .48, 5.74, 12.29, 19.9):
            frame(m, x, y, .05, .47, .48, ROOT-.05, SLAB)
    if m.detail:
        for x in (-5.03, 4.15):
            for k in range(14):
                pad(m, x, -14.66+k*2.56, .124, 4.35, .07, "faf4d9")
        for y in (-13, -2.59, 7.88, 18.34):
            frame(m, -.27, y, ROOT-.55, 14.68, .31, .42, SHADE)
    for y in (-13, -2.59, 7.88, 18.34):
        m.box(.94, y+.11, ROOT-.64, 1.62, .09, .084, warm("ded5b9"))
    for y in (-13, -1.85, 7.5, 17.34):
        m.light(.94, y, 2.24, 6.4, "ffdbab")
    for x in (-7.43, 6.58):
        m.light(x, -16.8, 2.32, 5.15, "ffc993")
    # Offset garage entry with a small guard room and a pedestrian door.
    for x, w, h in [(-9.05, 1.78, 2.49), (-7.014, 2.278, 2.88), (-.31, .4, 2.89),
                  (2.69, 3.92, 2.9), (6.69, 1.34, 2.8)]:
        frame(m, x, -21.19, .043, w, .21, h)
    m.box(-1.93, -21.07, 2.59, 10.19, .67, .317, WALL)
    frame(m, 2.77, -20.12, .04, 3.91, 2.19, 2.88)
    low=m.wall((-9.8, -21.36), (9.8, -21.36))
    low.panel(12.45, .88, 3.19, 1.19, glass("455962"))
    low.panel(13.13, .97, 1.43, 1.02, warm("90765d"), .063)
    for x, w, n in [(-3.2, 5.43, 33), (.32, .79, 5), (5.38, 1.21, 8)]:
        f=m.wall((x-w*.5, -21.3), (x+w*.5, -21.3))
        f.panel(w*.5, .046, w, 2.56, metal("393537"), .017)
        if m.detail:
            for j in range(n):
                f.box((j+.5)*w/n, .053, .067, .07, 2.55, metal("625956"), .06)
    # The front fascia hides the shutter track.
    m.box(-3.19, -21.18, 2.91, 6.56, .46, .205, WALL)
    m.box(2.54, -21.18, 2.888, 4.98, .41, .293, WALL)
    for center in (1.67, 3.84):
        frame(m, center, -21.36, 2.37, .29, .144, .088, FRAME)
        m.light(center, -21.52, 2.28, 2.19, "ffe4a9")
    if m.detail:
        for j in range(5):
            low.panel(10.87+.79*j, .88, .06, 1.22, FRAME, .102)
        low.panel(12.45, 2.07, 3.23, .075, FRAME, .097)
        frame(m, 8.58, -19.9, .04, 2.59, .27, 2.41, "dfd9c8")
        for i in range(3):
            for j in range(5):
                frame(m, 7.75+.38*j, -20.06, .78+.38*i, .245, .12, .23, "b2ad99")
    m.box(8.44, -20.49, 2.58, 2.9, 1.91, .19, WALL)
    frame(m, 9.78, -20.51, .04, .18, 1.83, 2.56)
    frame(m, 7.09, -20.51, .04, .18, 1.83, 2.56)
    m.light(.31, -21.96, 2.25, 3.6, "ffd292", True)
    m.light(4.51, -21.91, 2.15, 3.2, "ffca90")
    foliage(m)


def sliding_panel(m, face, s, w, window_z, rail):
    # The shadow of the perforated screen stays legible at the overview level.
    face.panel(s, window_z, w, FLOOR-.28, MESH, rail)
    if m.detail:
        for i in range(5):
            face.panel(s+w*((i+.5)/5-.5), window_z+.03, .045, FLOOR-.35,
                       "533d3a", rail+.014)
        for i in range(7):
            face.panel(s, window_z+.19+i*.374, w, .04, "a4725a", rail+.021)
        for t in (-.5, .5):
            face.box(s+t*w, window_z, .057, .062, FLOOR-.21, metal("654037"), rail+.025)


def terrace(m, a, b, index, front):
    f=m.wall(a, b)
    w=f.length
    projection=1.01 if front else .79
    pal=["7894a2", "597585", "446373", "526e79"]
    baseglass=glass(pal[index%4])
    for k in range(3):
        z=ROOT+k*FLOOR
        lit=(index+k*3+(0 if front else 1))%5 in (0, 2)
        f.panel(w/2, z+.055, w-.15, 2.79, baseglass, .035)
        if lit:
            f.panel(w*(.36 if (k+index)%2 else .64), z+.165, w*.53, 2.55,
                    warm("967b62"), .055)
        if m.detail:
            for j in range(3):
                f.panel(.18+j*(w-.36)/2, z+.10, .075, 2.76, FRAME, .08)
        # Deep balconies, floor edges and a continuous blue glass guard.
        f.box(w/2, z-.145, w+.11, projection+.09, .22, SLAB, projection*.5)
        f.panel(w/2, z+.12, w-.13, .92, clear_glass("628796"), projection+.013)
        f.panel(w/2, z+1.012, w-.09, .055, FRAME, projection+.04)
        f.panel(w/2, z+.025, w-.02, .09, FRAME, projection+.064)
        if front:
            pos=[.73, .27, .37, .71, .33, .61, .69, .25, .28, .72, .24, .62]
            s=w*pos[3*index+k]
            sliding_panel(m, f, s, w*.313, z+.135, .25)
            if (k, index) in [(0, 3), (2, 3), (2, 0), (1, 2)]:
                extra=.817 if s<w*.5 else .183
                sliding_panel(m, f, extra*w, w*.175, z+.135, .223)
            if m.detail:
                f.panel(w*.5, z+.095, w-.07, .051, FRAME, .21)
                f.panel(w*.5, z+2.81, w-.07, .044, FRAME, .21)
                f.panel(w*.5, z+.07, .046, .981, FRAME, projection+.035)
                f.panel(w-.112, z+.07, .044, .99, FRAME, projection+.035)
        if lit and (index+k)%2==0:
            m.light(*f.xy(w/2, projection*.71), z+1.9, 2.46, "ffcc88")
    f.box(w/2, ROOF-.184, w+.1, projection+.16, .212, SLAB, projection/2)
    f.panel(w/2, ROOF-.176, w, .08, FRAME, projection+.099)
    for s in ([0, w] if front or index==3 else [0]):
        f.box(s, ROOT-.205, .148, projection+.12, 3*FLOOR+.29, WALL, projection/2)


def south(m):
    # Each bay projects farther south and has a successively higher roof upstand.
    for i in range(4):
        x=-5.16+3.04*i
        y=-15.9-i*1.26
        top=12.61+.43*i
        m.box(x+1.52, (y-4.31)*.5, ROOT-.186, 3.04, -4.31-y,
              ROOF-ROOT+.186, WALL, top="e0dbd0")
        terrace(m, (x, y), (x+3.04, y), i, True)
        lip=y-1.1
        frame(m, x+1.52, lip, ROOF-.025, 3.12, .23, top-ROOF)
        frame(m, x+.045, y-.51, ROOF, .186, 1.24, top-ROOF-.018)
        if i==3:
            frame(m, x+3.002, y-.53, ROOF, .18, 1.24, top-ROOF-.018)
        if i>0:
            frame(m, x+.045, y+.056, ROOF, .186, .31, top-ROOF-.023)
        pad(m, x+1.52, y-.46, ROOF+.038, 2.97, 1.19, "ded7cc")
        if i>0:
            frame(m, x+.045, y-1.214, top-.057, .177, .075, .058, "eee8dc")
    # Taller west parapet with a punched opening on the street elevation.
    m.box(-6.39, -10.92, ROOT-.2, 2.46, 13.22, ROOF-ROOT+.203, WALL, top="d9d6c6")
    frame(m, -7.53, -10.92, ROOF, .18, 13.22, 1.70)
    frame(m, -6.39, -17.434, ROOF, 2.46, .192, 1.70)
    frame(m, -6.39, -4.408, ROOF, 2.46, .195, 1.70)
    frame(m, -5.22, -16.903, ROOF, .17, 1.25, 1.7)
    f=m.wall((-7.62, -17.53), (-5.16, -17.53))
    for k in range(3):
        f.panel(2.014, ROOT+.44+k*FLOOR, .34, 2.28, glass("48525b"))
    f.panel(1.42, 12.25, .44, .86, glass("475a68"))
    frame(m, -7.53, -10.92, 13.72, .209, 13.21, .076, SLAB)
    frame(m, -6.39, -17.45, 13.72, 2.46, .191, .076, SLAB)
    f.panel(1.23, 13.124, 2.46, .083, FRAME)


def north(m):
    m.box(-.31, 12.97, ROOT-.21, 14.62, 14.2, ROOF-ROOT+.21, WALL, top="ddd7cc")
    for j in range(4):
        a=6.91-3.52*j
        terrace(m, (a, 20.07), (a-3.52, 20.07), j, False)
    frame(m, -.30, 20.89, ROOF-.05, 14.68, .18, .83)
    for x, w in [(-3.66, 7.92), (4.63, 4.74)]:
        frame(m, x, 5.96, ROOF, w, .18, .65)
    for x in [-7.53, 6.91]:
        frame(m, x, 13.43, ROOF, .18, 14.9, .69)


def ends(m):
    # Solid garden returns with thin horizontal joints and staggered vents.
    left=[((-7.62, -4.31), (-7.62, -17.53)), ((-7.62, 20.07), (-7.62, 5.87))]
    right=[((7, -19.68), (7, -4.31)), ((7, 5.87), (7, 20.07))]
    for j, (a, b) in enumerate(left+right):
        f=m.wall(a, b)
        for k in range(3):
            z=ROOT+k*FLOOR
            f.panel(f.length/2, z-.034, f.length, .087, metal("534f50"))
            s=f.length*(.42 if j==1 else .51)+(1.68 if j==0 and k%2 else 0)
            if j<2:
                f.panel(s, z+.08, .62, 2.84, warm("8b7564") if (k+j)%3==0 else glass("566673"))
                if m.detail:
                    f.panel(s, z+1.8, .63, .07, FRAME, .049)
            else:
                for t in range(3):
                    pos=f.length*(t+.62)/3.34
                    lit=(t+2*k+j)%6==0
                    f.panel(pos, z+.96, .98, 1.17, warm("977e60") if lit else glass("425967"))
                    if m.detail:
                        f.panel(pos, z+.98, .064, 1.16, FRAME, .065)
                        f.box(pos, z+.82, 1.1, .29, .113, SLAB, .12)
        f.panel(f.length/2, ROOF-.029, f.length, .087, FRAME)
    front=m.wall((-7.62, -4.31), (-7.62, -17.53))
    front.panel(6.61, 13.121, 13.22, .079, FRAME)
    front.panel(6.57, 12.10, .59, 1.01, glass("4a5a62"))
    frame(m, 6.91, -11.98, ROOF, .18, 15.32, .77)
    frame(m, -4.16, -4.37, ROOF, 6.87, .185, .75)
    frame(m, -5.09, -12.91, ROOF, .16, 4.45, .42)
    frame(m, -5.09, -6.28, ROOF, .16, 3.82, .42)
    frame(m, 5.39, -4.39, ROOF, 3.12, .16, .72)
    if m.detail:
        # Condensers near the service garden, separate from the open deck.
        for k in range(3):
            y=-10.1+2.2*k
            for level in (1.15, 2.39):
                frame(m, 7.37, y, level, .64, .81, .67, "e3e0d2")
                frame(m, 7.694, y, level+.15, .048, .53, .39, "86877f")
                frame(m, 7.37, y, level-.074, .78, .88, .073, FRAME)


def atrium(m):
    # One open elevated court, with a bridge and cross-ventilated galleries.
    # The three retained trunks pass through openings in the parking slab.
    grove=[(-5.15, -2.32, 9.12), (-2.77, .53, 10.7), (-5.31, 3.68, 8.96)]
    n=16 if m.detail else 8
    court=rectangle(-3.708, .78, 7.824, 10.18)
    cutouts=[circle(x, y, .657, n) for x, y, _ in grove]
    m.cap(court, ROOT, "e2cfae", cutouts)
    m.cap(court, ROOT-.221, SLAB, cutouts)
    m.sides(court, ROOT-.221, court, ROOT, SLAB)
    for ring in cutouts:
        rev=ring[::-1]
        m.sides(rev, ROOT-.221, rev, ROOT, "c2b3a1")
    # A narrow east-facing opening separates the service rooms.
    notch=[(2.3, -4.31), (7, -4.31), (7, -2.66), (4.62, -2.66),
           (4.62, 1.72), (7, 1.72), (7, 5.87), (2.3, 5.87)]
    m.prism(notch, ROOT-.23, ROOF, WALL, cap="dcd7cc", bottom=True)
    f=m.wall((4.62, -2.66), (4.62, 1.72))
    for k in range(3):
        z=ROOT+k*FLOOR
        f.panel(1.07, z+.35, 1.56, 2.46, glass("5a7580"))
        f.panel(2.99, z+.45, 1.53, 2.36, warm("977457") if k==1 else glass("566a73"))
        m.box(5.78, -.47, z-.192, 2.34, 4.4, .192, SLAB, top="ddd2bc")
        frame(m, 6.9, -.47, z, .11, 4.36, .861, clear_glass("698998"))
        frame(m, 6.9, -.47, z+.861, .133, 4.36, .053, FRAME)
        if m.detail:
            for i in range(4):
                frame(m, 6.927, -2.57+i*1.42, z, .071, .07, .892, FRAME)
    for y in (-2.566, 1.81):
        frame(m, 5.82, y, ROOF, 2.35, .177, .616)
    frame(m, 4.54, -.50, ROOF, .155, 4.46, .619)
    walk=m.wall((2.3, 5.87), (2.3, -4.31))
    for k in range(3):
        z=ROOT+FLOOR*k
        if k==0:
            m.box(1.26, .78, z-.19, 2.12, 10.17, .19, SLAB, top="d8c8ae")
        frame(m, .265, .78, z, .133, 10.12, .86)
        for i in range(4):
            walk.panel(1.14+2.54*i, z+.24, 1.41, 2.28,
                       warm("997c5a") if (i+2*k)%3==1 else glass("445766"))
        # The slot in the gallery roof lets daylight reach the corridor.
        if m.detail:
            for j in range(11):
                m.box(1.88, -4+j*.947, z+FLOOR-.259, .944, .126, .245, WALL)
            frame(m, .254, .78, z+.87, .105, 10.15, .063, FRAME)
        m.box(.805, .78, z+FLOOR-.227, 1.197, 10.18, .227, SLAB)
        for side, y in enumerate([-4.31, 5.87]):
            for i in range(3):
                x=-6.58+2.52*i
                tint=warm("957c63") if (i+side+2*k)%5==0 else glass("516975")
                frame(m, x, y+(.035 if y<0 else -.035), z+.42, 1.37, .092, 2.10, tint)
                if m.detail:
                    frame(m, x, y+(.088 if y<0 else -.088), z+.42, .071, .047, 2.13, FRAME)
        for y in [-2.9, 4.5]:
            m.light(1.37, y, z+2.51, 3.31, "ffce92")
    for y in [-4.17, -.7, 2.53, 5.72]:
        frame(m, .255, y, ROOT, .204, .23, ROOF-ROOT, WALL)
    frame(m, .26, .78, ROOF-.07, .183, 10.18, .68)
    for y, length in [(-3.485, 1.65), (3.795, 4.15)]:
        frame(m, 6.91, y, ROOF-.07, .183, length, .68)
    frame(m, 2.24, .78, ROOF-.13, .17, 10.18, .64)

    # A dark metal rail and planted perimeter leave the west side open.
    if not m.detail:
        frame(m, -7.568, .78, ROOT, .108, 10.16, .916, metal("56544d"))
    if m.detail:
        for j in range(31):
            frame(m, -7.648, -4.19+j*.327, ROOT, .064, .056, 1.05, FRAME)
        frame(m, -7.62, .78, ROOT+1.02, .102, 10.18, .082, FRAME)
    for (x, y, h), opening in zip(grove, cutouts):
        outer=circle(x, y, 1.067, n)
        m.sides(outer, ROOT, outer, ROOT+.41, "d0ac85")
        m.sides(opening[::-1], ROOT, opening[::-1], ROOT+.41, "a48e6b")
        m.cap(outer, ROOT+.41, "ddbe95", [opening])
        m.column(x, y, .062, .82, .067, "776c4a", n)
        m.tree(x, y, .121, h, "tree")
        m.light(x-.32, y+.53, ROOT+.79, 4.3, "ffe3ae")
    frame(m, -.37, .81, ROOT, 1, 9.79, .35, "b49d80")
    frame(m, -.41, .81, ROOT+.346, .83, 9.2, .51, leaf("69834b"))


def roof(m):
    # Roof lounge and bar on the front block. Flat service roof at the rear.
    pad(m, .83, -10.42, ROOF+.022, 11.55, 10.75, pavers("d6bc9e"))
    # The terrace follows the four projecting bays.
    for i in range(4):
        lip=-15.9-1.26*i
        pad(m, -3.64+3.04*i, (-15.80+lip)/2, ROOF+.024, 3.031, -15.80-lip, pavers("d6bc9e"))
    frame(m, 1.66, -5.98, ROOF+.019, 4.63, 3.36, 2.62)
    frame(m, 1.66, -5.98, 14.661, 4.83, 3.49, .13, SLAB)
    frame(m, 3.24, -7.706, ROOF+.038, .91, .096, 2.21, FRAME)
    for end in (-1, 1):
        for side in (-1, 1):
            frame(m, .33+side*2.67, -10.87+end*1.47, ROOF, .117, .115, 2.82, FRAME)
        m.box(.33, -10.87+1.52*end, 14.78, 5.61, .14, .21, FRAME)
        m.box(.33+end*2.75, -10.87, 14.78, .14, 3.08, .21, FRAME)
    m.box(.33, -10.87, 14.816, 5.42, 2.91, .094, "b78c5e")
    if m.detail:
        for j in range(15):
            frame(m, -2.23+.36*j, -10.87, 14.91, .063, 2.96, .064, "78543e")
    frame(m, .38, -11.62, ROOF+.033, 4.64, .79, .91, WALL)
    m.box(.38, -11.62, ROOF+1, 4.99, .98, .092, FRAME)
    # Concealed under-counter lighting and the sheltered return of the bar.
    m.box(.37, -12.042, ROOF+.897, 4.37, .049, .054, warm("b18e67"))
    frame(m, 2.44, -10.81, ROOF+.033, .52, 1.06, .91, WALL)
    m.box(2.44, -10.81, ROOF+1, .74, 1, .092, FRAME)
    for i in range(3):
        x=-3.39+3.57*i
        y=-15.08-i*1.17
        frame(m, x, y, ROOF+.041, 1.76, 1.42, .43, "ceaa7d")
        pad(m, x, y, ROOF+.48, 1.51, 1.18, "847555")
        m.tree(x, y, ROOF+.5, 2.34+i*.162, "tree")
        m.light(x, y+.68, ROOF+.64, 2.23, "ffcb87")
    for x in (-1.91, 2.62):
        m.light(x, -11.21, 14.21, 5.44, "ffd696", True)
        frame(m, x, -11.21, 14.515, .173, .174, .27, metal("403a33"))
        m.box(x, -11.21, 14.47, .154, .157, .048, warm("ffcc87"))
    m.light(-4.43, -7.34, 12.81, 4.6, "ffc689")
    m.light(5.49, -13.67, 12.85, 4.31, "ffd48b")
    for x, y, count in [(-2.47, 9.05, 3), (3.56, 14.32, 3), (-4.56, 17.31, 2)]:
        if not m.detail:
            frame(m, x, y, ROOF, 1.18*count, .91, .72, "b3b0a5")
            continue
        for i in range(count):
            xx=x+(i-(count-1)/2)*1.32
            frame(m, xx, y, ROOF, .96, .63, .84, "d7d4c5")
            m.column(xx, y, 12.872, .249, .039, metal("666866"), 10)
            frame(m, xx, y-.329, ROOF+.15, .76, .093, .54, "98978e")
            for j in range(3):
                frame(m, xx, y-.39, ROOF+.21+.132*j, .72, .045, .036, "525758")
    frame(m, .45, 10.37, ROOF, 1.48, 1.36, .63, SLAB)


def build(m):
    garage(m)
    south(m)
    north(m)
    ends(m)
    atrium(m)
    roof(m)
