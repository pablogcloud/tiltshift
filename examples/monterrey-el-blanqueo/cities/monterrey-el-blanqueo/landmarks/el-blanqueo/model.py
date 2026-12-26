"""Museo Industrial El Blanqueo · Santa Catarina, Nuevo León."""
from art import brass, ceramic, metal, rectangle, warm


PLACE = dict(
    name='Museo Industrial El Blanqueo',
    at=[-100.44123038, 25.6659383],
    angle=151,
    group='building',
    view=[-1.29, -0.93, 1.49, 19.91, 65.0, -119.0],
    detail=112,
    replace=[[[-21.85, -8.21], [22.78, -8.21], [22.78, 8.43], [-21.85, 8.43]]],
    lot={'ground': [[-23.31, -10.42], [24.22, -10.42], [24.22, 10.41], [-23.31, 10.41]],
     'surface': 'plaza'},
)


WHITE = "f2efe6"
SUN = "f7efdb"
BASE = "d7cdbd"
REVEAL = "ac9d87"
SHADOW = "67574b"
IRON = metal("413831")
OAK = "705140"
AGED = "513b32"
GLASS = "40505a"
FLOOR = "ae9f8a"
PARCHMENT = "e5ddcf"


def recess(w, x, z, span, height, tint):
    """Cut the bright face back to the dark sash, with a broad plaster sill."""
    left, right = x-span/2, x+span/2
    w.panel(x, z, span, height, tint, -.292)
    for k in (left, right):
        w.model.quad(w.pt(k, z), w.pt(k, z, -.292),
                     w.pt(k, z+height, -.292), w.pt(k, z+height), REVEAL)
    for at, color in ((z, SUN), (z+height, SHADOW)):
        w.model.quad(w.pt(left, at), w.pt(right, at),
                     w.pt(right, at, -.292), w.pt(left, at, -.292), color)


def sash(w, s, z, span, height, light, barred):
    m = w.model
    tint = warm("ba9457") if light else GLASS
    recess(w, s, z, span, height, tint)
    if not m.detail:
        w.panel(s, z, .076, height, IRON, -.207)
        return
    for side in (-1, 1):
        w.panel(s+side*(span-.064)/2, z, .064, height, AGED, -.279)
    for t in (0, .5, 1):
        w.panel(s, z+.029+t*(height-.114), span, .057, AGED, -.269)
    w.panel(s, z, .061, height, AGED, -.257)
    for i in (1, 3):
        w.panel(s, z+i*height/4-.018, span, .042, OAK, -.26)
    if barred:
        for j in range(11):
            m.wire(w.pt(s+(j-5)*span/11, z-.041, .087),
                   w.pt(s+(j-5)*span/11, z+height+.041, .087), .019, IRON)
        for j in range(5):
            w.box(s, z-.048+(height+.068)*j/4, span+.186, .103, .043, IRON, .047)
        for side in (-1, 1):
            w.box(s+side*(span+.11)/2, z-.07, .048, .13, height+.131, IRON, .049)
    else:
        for j in (-2, -1, 1, 2):
            m.wire(w.pt(s+span*j/5, z, -.095), w.pt(s+span*j/5, z+height, -.095), .012, IRON)


def door(w, s, height, span):
    m = w.model
    recess(w, s, .154, span, height, AGED)
    w.box(s, 0, span+.44, .89, .154, FLOOR, .159, top=BASE)
    w.panel(s, .157, .062, height, "342923", -.276)
    if m.detail:
        for side in (-1, 1):
            t = s+side*span*.25
            for z, h in ((.305, .593), (1.015, height-1.019)):
                w.panel(t, z, span*.398, h, "382c25", -.261)
                w.panel(t, z+.048, span*.348, h-.091, OAK, -.246)
            w.box(s+side*.106, 1.018, .045, .065, .305, brass("976c37"), -.211)
    m.light(*w.pt(s, 2.45, .842), 2.85, "ffdb9b")


def wall(w, height, openings):
    """Build the plaster in bays, leaving real holes down to each reveal."""
    m = w.model
    last = 0
    for s, kind, lintel in openings:
        is_door, is_end = kind == "door", kind == "bar"
        z = .154 if is_door else .431 if is_end else 1.311
        span = 1.732 if is_door else 1.629 if is_end else 1.015
        h = 2.336 if is_door else 3.12 if is_end else 1.847
        start = s-span/2
        w.panel((last+start)/2, 0, start-last, height, WHITE, 0)
        w.panel(s, 0, span, z, BASE if is_door else WHITE, 0)
        w.panel(s, z+h, span, height-z-h, WHITE, 0)
        if is_door:
            door(w, s, h, span)
        else:
            sash(w, s, z, span, h, kind == "lamp", is_end)
        if lintel:
            w.box(s, z+h-.041, span+.886, .216, .146, AGED, .035, top=OAK)
            if m.detail:
                w.panel(s, z+h-.011, span+.757, .069, OAK, .152)
        if m.detail and not is_door:
            w.box(s, z-.049, span+.039, .302, .051, PARCHMENT, -.106)
        last = s+span/2
    w.panel((w.length+last)/2, 0, w.length-last, height, WHITE, 0)
    w.panel(w.length/2, 0, w.length, .125, BASE, .006)


def drain(w, s, height):
    """Timber scupper with a recessed mouth."""
    w.box(s, height-.812, .191, .685, .143, OAK, .326, top=AGED)
    if w.model.detail:
        w.panel(s, height-.797, .127, .082, "352920", .673)
        w.box(s, height-.879, .243, .22, .081, AGED, .079)
        for side in (-1, 1):
            w.box(s+side*.082, height-.675, .034, .598, .053, OAK, .332)


def chimney(m):
    """Square tapered stack with a hollow terracotta flue."""
    x, y = -7.18, 6.776
    m.prism(rectangle(x, y, 2.94, 2.94), 5.101, 9.58, WHITE, cap=SUN,
            roof=rectangle(x, y, 2.519, 2.519))
    n = 22 if m.detail else 9
    m.column(x, y, 9.578, .752, .119, "9c6c56", n=n, upper=.701)
    m.column(x, y, 9.68, .708, 1.054, ceramic("b06644"), n=n, upper=.637, cap=False)
    m.column(x, y, 10.724, .683, .126, "955438", n=n, upper=.676, cap=False)
    m.column(x, y, 10.618, .478, .082, "302423", n=n)
    m.column(x, y, 10.8, .48, .05, "bd7b59", n=n, upper=.676, cap=False)
    m.column(x, y, 10.7, .478, .1, "653d2a", n=n, cap=False)
    if m.detail:
        m.column(x, y, 10.69, .693, .042, "734331", n=n)
        m.box(x, y, 5.149, 3.188, 3.181, .218, BASE)
        m.box(x, y, 9.529, 2.578, 2.578, .068, "e9dec9")


def parapet(m, x, length, z, h):
    m.box(x, .11, z, length, 16.64, .153, "cbbfad", top="dbccb6")
    for w in m.walls(rectangle(x, .11, length, 16.64)):
        w.box(w.length/2, z+.153, w.length, .241, h-z-.153, WHITE, -.1205, top=SUN)


def build(m):
    a, b, c, d = m.walls(rectangle(.465, .11, 44.63, 16.64))
    # The lower parapet to the west breaks just beyond the fifth window.
    wall(a, 5.02, [(3.36, "sash", False), (6.986, "sash", True), (11.19, "door", True),
                   (15.30, "sash", True), (19.14, "lamp", True), (23.47, "sash", False),
                   (28.72, "sash", True), (32.98, "door", True), (37.13, "lamp", True),
                   (41.31, "sash", True)])
    wall(b, 5.02, [(3.16, "sash", True), (7.71, "sash", False),
                   (10.45, "lamp", False), (13.92, "sash", True)])
    wall(c, 5.02, [(3.32, "sash", False), (7.61, "sash", True), (14.1, "sash", True),
                   (19.68, "lamp", True), (23.44, "sash", True),
                   (33.576, "sash", False), (37.52, "sash", True), (41.23, "sash", True)])
    wall(d, 5.02, [(2.50, "sash", False), (5.632, "sash", False),
                   (10.55, "bar", False), (14.14, "bar", False)])
    for w in (a, c):
        for s in (1.612, 8.526, 16.701, 24.513, 32.167, 38.667, 43.194):
            pos = s if w is a else w.length-s
            drain(w, pos, 5.59 if s < 26 else 5.32)
    parapet(m, -8.81, 26.08, 5.02, 5.59)
    parapet(m, 13.505, 18.55, 5.02, 5.32)
    chimney(m)
