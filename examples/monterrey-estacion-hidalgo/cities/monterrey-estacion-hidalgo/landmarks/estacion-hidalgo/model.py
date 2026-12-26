"""Estación Hidalgo · Hidalgo, Nuevo León."""
from art import ashlar, glass, metal, warm


PLACE = dict(
    name='Estación Hidalgo',
    at=[-100.4530753, 25.97625467],
    angle=-62.2,
    group='building',
    view=[-1.44, 1.03, 2.0, 20.99, 66, -157],
    detail=83,
    replace=[[[-9.76, -2.625], [9.76, -2.625], [9.76, 2.575], [2.29, 2.575], [2.29, 3.35],
      [-0.18, 3.35], [-0.18, 2.575], [-9.76, 2.575]]],
    lot={'ground': [[-10.78, -3.54], [10.78, -3.54], [10.78, 4.38], [-10.01, 4.38],
                [-11.72, 3.77], [-11.72, 1.84], [-10.78, 1.84]],
     'surface': 'plaza'},
)


WOOD = "e0d9c6"
BOARD = "d3cfbf"
RAIL = "cbc5b1"
BATTEN = "f2ede0"
FASCIA = "b3aea0"
TRIM = "eeebdb"
FRAME = "868376"
SCUFF = "b0a99a"
APRON = "c7bfaa"
SILL = "999281"
DARK = metal("393939")
BLACK = "22211f"
RECESS = "353030"
GLASS = glass("3f4946")
STONE = ashlar("8e8172")
ROOF = ("968e80", "9e9a91", "a8a294", "aaa79e")
IRON = metal("817d73")
Z = .627
T = 2.579
L = 9.729


def apron(m):
    """Raised rubble platform and short ramp down towards the crossing."""
    m.box(.05, .728, 0, 20.319, 6.826, Z, STONE, top=APRON, bottom=False)
    m.box(.056, 4.091, Z-.142, 20.39, .129, .176, SILL)
    m.box(10.309, 2.471, 0, .623, 3.179, .199, STONE, top=APRON, bottom=False)
    m.box(10.176, 2.471, .198, .344, 3.17, .208, STONE, top=APRON, bottom=False)
    for y in (2.21, 3.61):
        m.quad((-11.592, y, .039), (-10.023, y, Z),
               (-10.023, y, 0), (-11.592, y, 0), STONE)
    m.quad((-11.592, 2.21, .039), (-11.592, 3.61, .039),
           (-10.023, 3.61, Z), (-10.023, 2.21, Z), APRON)
    m.box(-11.52, 2.91, 0, .144, 1.401, .039, STONE, bottom=False)
    if m.detail:
        for i in range(24):
            x = -9.651+i*.842
            m.box(x, 4.124, .123+.027*(i%3), .749+.025*(i%2), .104, .275,
                  ("93887a", "897d6f", "a09380")[i%3])


def battens(w, h, openings):
    """The boards continue right up to the soffit, over a horizontal skirt."""
    z = Z
    w.box(w.length/2, z+.04, w.length, .102, .42, BOARD, .022)
    w.box(w.length/2, z+.48, w.length, .079, .061, FRAME, .049)
    if not w.model.detail:
        return
    for level in (.153, .27, .394):
        w.box(w.length/2, z+level, w.length, .068, .026, SCUFF, .043)
    count = max(1, round(w.length/.292))
    for i in range(count):
        x = (i+.5)*w.length/count
        over = next((q for q in openings if abs(x-q[0])<q[1]/2+.1), None)
        low = z+.54
        if over:
            if over[2] > low+.055:
                w.box(x, low, .061, .082, over[2]-low-.04, BATTEN)
            low = over[3]+.117
        if h > low+.079:
            w.box(x, low, .051, .087, h-low, BATTEN)
    for s in (.036, w.length-.036):
        w.box(s, z+.01, .096, .111, h-z-.01, TRIM, .035)


def opening(w, s, width, low, high):
    m = w.model
    door = low<Z+.135
    cargo = door and width>1.22
    w.panel(s, low, width, high-low, RECESS, .103)
    for sign in (-1, 1):
        w.box(s+sign*(width/2+.049), low, .113, .156, high-low+.075, TRIM, .087)
    w.box(s, high-.02, width+.236, .148, .137, TRIM, .097)
    if not door:
        w.box(s, low-.076, width+.309, .203, .107, SILL, .129)
        w.panel(s, low+.048, width-.07, high-low-.133, GLASS, .133)
        if m.detail:
            for i in range(1, 7):
                w.panel(s+width*(i/7-.5), low+.041, .033, high-low-.056, DARK, .162)
            w.panel(s, low+(high-low)*.51, width, .071, BLACK, .171)
    else:
        shade = FRAME if cargo else "6e7063"
        w.panel(s, low+.017, width-.09, high-low-.44, shade, .128)
        if m.detail:
            for i in range(1, 9):
                a = s+width*(i/9-.5)
                w.panel(a, low+.043, .031, high-low-.49, SILL, .156)
                w.panel(a, high-.359, .035, .322, DARK, .156)
            w.box(s, high-.417, width+.044, .119, .089, TRIM, .102)
        if cargo:
            w.box(s, low, .049, .09, high-low-.396, DARK, .122)
            w.box(s, Z+.1, width, .159, .106, DARK, .124)


def ends(m, x, sign):
    """The short window, louvred loft vent and blank board are common to the gable end."""
    w = m.wall((x, -sign*T), (x, sign*T))
    mid = w.length/2
    wind = (mid, 1.629, 1.887, 2.712)
    battens(w, 4.02, [wind])
    opening(w, *wind)
    m.tri((x, -T, 3.988), (x, T, 3.988), (x, 0, 5.62), WOOD)
    w.box(mid, 3.006, 2.611, .087, .334, TRIM, .147)
    w.box(mid, 3.844, 1.303, .146, .796, FRAME, .101)
    if m.detail:
        for j in range(7):
            w.box(mid, 3.905+j*.095, 1.15, .097, .046, RAIL, .162)
        for i in range(-8, 9):
            s = i*.313
            low = 4.658 if abs(i)<3 else 3.968
            height = 5.627-.65*abs(s)-low
            if height>.071:
                w.box(mid+s, low, .061, .078, height, BATTEN, .031)
    for dy in (-1, 1):
        m.beam((x+sign*.258, dy*2.71, 3.914), (x+sign*.258, 0, 5.46),
               .086, FRAME, 4)


def telegraph(m):
    x = 1.05
    m.box(x, 2.904, Z, 2.438, .89, 3.221, WOOD)
    window = m.wall((2.269, 3.349), (-.169, 3.349))
    opening(window, 1.217, 1.512, 1.398, 2.947)
    window.box(1.217, 3.023, 2.216, .13, .334, TRIM, .108)
    for i in range(3):
        window.box(1.217, .684+.213*i, 2.461, .113, .134, BOARD, .041)
    for sign in (-1, 1):
        xx = x+sign*1.219
        a, b = (2.57, 3.31) if sign>0 else (3.31, 2.57)
        w = m.wall((xx, a), (xx, b))
        opening(w, .366, .478, 1.462, 2.965)
        if m.detail:
            window.box(1.219+sign*1.133, Z+.037, .11, .136, 2.913, TRIM, .062)
    m.box(x, 3.328, 3.54, 2.592, .549, .141, FASCIA)


def shelter(m):
    m.box(0, 0, Z, 2*L, 2*T, 3.41, WOOD, top=FRAME)
    front = m.wall((L, T), (-L, T))
    rear = m.wall((-L, -T), (L, -T))
    bays = [(1.488, .939, Z, 3.126), (4.179, 1.017, 1.354, 3.132),
            (6.694, .942, Z, 3.109), (10.92, 1.119, 1.33, 3.129),
            (15.962, 1.803, Z, 3.143)]
    battens(front, 4.03, bays+[(8.675, 2.419, Z, 4.012)])
    for b in bays:
        opening(front, *b)
    other = [(4.126, 1.781, Z, 3.102), (8.258, .932, 1.362, 3.089),
             (13.462, .941, Z, 3.063), (17.38, 1.132, 1.35, 3.092)]
    battens(rear, 4.03, other)
    for b in other:
        opening(rear, *b)
    ends(m, -L, -1)
    ends(m, L, 1)
    telegraph(m)


def roof(m):
    half = 3.423
    for sign in (-1, 1):
        def at(x, y, z=0):
            return x, sign*y, 5.721-1.88*y/half+z
        count = 19 if m.detail else 3
        for i in range(count):
            a, b = (-10.541+21.082*j/count for j in (i, i+1))
            tint = ROOF[(i+i//3+int(sign))%4]
            m.quad(at(a, 0), at(b, 0), at(b, half), at(a, half), tint)
            if m.detail:
                for u in range(4):
                    x = a+(b-a)*u/4
                    m.beam(at(x, 0, .019), at(x, half, .019), .028,
                           "c3baa7" if u!=0 else "7e796e", 4)
        m.quad(at(-10.54, 0, -.126), at(10.54, 0, -.126),
               at(10.54, half, -.126), at(-10.54, half, -.126), FASCIA)
        for x in (-10.54, 10.54):
            m.beam(at(x, 0, -.077), at(x, half, -.077), .128, FASCIA, n=4)
        m.box(0, sign*half, 3.699, 21.11, .087, .136, FRAME)
        if m.detail:
            for y in (1.33, 2.48):
                m.beam(at(-10.441, y, .024), at(10.441, y, .024), .036, IRON, 4)
            for i in range(12):
                x = -9.47+1.718*i
                m.beam(at(x, T, -.219), at(x, half, -.216), .066, FRAME, 4)
    m.box(0, 0, 5.67, 21.111, .218, .15, IRON)


def picket(w):
    """Trackside iron pales with diagonal weather caps and dark lower sections."""
    m = w.model
    n = max(3, round(w.length/(.209 if m.detail else .498)))
    for i in range(n):
        s = (i+.5)*w.length/n
        if m.detail:
            w.box(s, Z+.087, .092, .101, .331, DARK)
            w.box(s, Z+.413, .103, .082, 1.139, TRIM)
            m.beam(w.pt(s, Z+1.539), w.pt(s-.106, Z+1.761), .071, TRIM, 4)
        else:
            w.panel(s, Z+.126, .152, 1.466, TRIM)
    for z,tint in ((Z+.224, DARK), (Z+1.404, RAIL)):
        w.box(w.length/2, z, w.length, .092, .079, tint)


def build(m):
    apron(m)
    shelter(m)
    roof(m)
    for a,b in ((-9.281, -7.089), (-4.68, .178),
                (3.579, 7.552), (8.829, 9.573)):
        if b-a>.51:
            picket(m.wall((b, 3.967), (a, 3.967)))
    for x in (-9.184, 9.515):
        picket(m.wall((x, 2.58), (x, 3.981)))
    if m.detail:
        for x in (-8.23, 8.492):
            m.box(x, T, 3.611, .298, .602, .083, DARK)
            m.column(x, T+.267, 3.451, .097, .173, warm("dba86d"), 6)
    m.light(2.971, T+.607, 3.19, 6.04, "f4be78")
    m.light(-8.231, T+.393, 3.53, 4.373, "e2bb87")
