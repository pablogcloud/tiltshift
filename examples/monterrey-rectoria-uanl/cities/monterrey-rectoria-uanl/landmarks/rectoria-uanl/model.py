"""Torre de Rectoría de la UANL · San Nicolás de los Garza, Nuevo León."""
from math import cos, pi, sin, tau
from art import along, glass, metal, rectangle, silvered, warm


PLACE = dict(
    name='Torre de Rectoría de la UANL',
    at=[-100.310484, 25.725344],
    angle=-0.9,
    group='building',
    view=[-7.9, 0.33, 35.74, 18.68, 58, -28],
    detail=103,
    replace=[[[-45, -26], [4, -26], [4, 8], [26.5, 8], [26.5, 29.5], [19, 29.5], [19, 22],
      [-9.5, 22], [-9.5, 8], [-4, 8], [-4, -7], [-45, -7]]],
    lot={'ground': [[-45.7, -26.7], [-44.4, -26.7], [-44.4, -29.7], [-4.4, -29.7], [-4.4, -26.7],
                [4.75, -26.7], [4.75, -11.55], [5.88, -11.55], [5.88, -6.45], [4.75, -6.45],
                [4.75, 7.25], [27.25, 7.25], [27.25, 10], [29.52, 10], [29.52, 19.8],
                [27.25, 19.8], [27.25, 30.25], [18.25, 30.25], [18.25, 22.75],
                [-10.25, 22.75], [-10.25, 7.25], [-4.75, 7.25], [-4.75, -6.25],
                [-45.7, -6.25]],
     'surface': 'plaza'},
)


# Central tower and low administration wing in their post-2001 cladding.
# Local x points nearly east, y north. Origin under the enclosed connector.
BASE = .96
GOLD = "f4c336"
ALLOY = "c7ced1"
EDGE = metal("b6c3c9")
BASEMENT = "b1afaa"
NOSING = "c7c3b9"
GREY = "9ea8ad"
VENT = "43515a"
DEEP = glass("17334a")
FRONT = silvered("103c71")
MID = silvered("184a78")
OPEN = warm("25466b")
CLEAR = warm("426278")
GLINT = "eff0ec"
CROWN = 47.08
WING = 12.7
PLANT = "8d9496"
PANEL = "52616a"
RED = "b05a4a"


def apron(m):
    # Just the raised bases and short stair flights, leaving the great
    # ceremonial plaza, flagpoles, palms and sculptures with the campus.
    m.box(-20.5, -16.5, 0, 49.72, 19.72, BASE, BASEMENT, top=NOSING, bottom=False)
    m.box(0, .5, 0, 8.64, 15.24, BASE, BASEMENT, top=NOSING, bottom=False)
    m.box(8.5, 15, 0, 36.72, 14.72, BASE, BASEMENT, top=NOSING, bottom=False)
    m.box(22.75, 25.75, 0, 8.06, 7.84, BASE, BASEMENT, top=NOSING, bottom=False)
    m.box(-24.4, -26.88, 0, 39.8, 1.52, BASE, GREY, top=NOSING, bottom=False)
    m.box(27.16, 14.9, 0, 1.43, 9.52, BASE, GREY, top=NOSING, bottom=False)
    n = 6 if m.detail else 3
    for i in range(n):
        u = i/n
        m.box(-24.4, -29.42+1.9*u+.95/n, 0, 39.67, 1.94/n, BASE*(i+1)/n, GREY, top=NOSING, bottom=False)
        m.box(29.43-1.67*u-.84/n, 14.9, 0, 1.68/n, 9.52, BASE*(i+1)/n, GREY, top=NOSING, bottom=False)
        m.box(5.79-1.64*u-.82/n, -9, 0, 1.66/n, 4.67, BASE*(i+1)/n, GREY, top=NOSING, bottom=False)
    if m.detail:
        for x in (-43.9, -37.1, -30.6, -24, -17.6, -11.6, -4.87):
            m.wire((x, -29.41, 1), (x, -27.57, 1.94), .055, VENT)
            for k in (.21, .88):
                y = -29.41+k*1.84
                m.column(x, y, .93*k, .047, 1.1, VENT, 5)


def glazing(m, a, b, bays, floors, foot, cap, start_ground=True, rear=False):
    # Keep the blue reflective surface dark at night. Only a subset of
    # room panes glows. A silver metal sleeve covers each structural post.
    wall = m.wall(a, b)
    pitch = wall.length/bays
    spacing = (cap-foot-.98)/(floors-1)
    for j in range(floors):
        z = foot+j*spacing
        wall.panel(wall.length/2, z, wall.length, .78, GOLD, .068)
        if j == floors-1:
            break
        wall.panel(wall.length/2, z+.77, wall.length, spacing-.75, FRONT if j%4<2 else MID)
        for k in range(bays):
            if m.detail and not rear and floors > 6 and k == 0 and j in (7, 9, 10):
                wall.panel((k+.48)*pitch, z+1.39, pitch*.73, .53, "1e2b38", .075)
            light = (j*37+k*7+j*k*17+5*bays+3*int(rear))%23
            if light in (0, 1, 5, 7, 11, 13, 16, 20):
                center = (k+(.4 if light%2 else .6))*pitch
                width = (.36 if light<10 else .57)*pitch
                if width > .5*pitch:
                    center = (k+.5)*pitch
                wall.panel(center, z+1, width, spacing-1.24, OPEN, .064)
        if m.detail:
            for t in (.79, 1.66, 2.65):
                m.wire(wall.pt(0, z+t, .092), wall.pt(wall.length, z+t, .092), .018, "152f4d")
    wall.panel(wall.length/2, cap-.22, wall.length, .22, ALLOY)
    if m.detail:
        for i in range(1, 5*bays):
            if i%5:
                u = pitch*i/5
                m.wire(wall.pt(u, foot, .091), wall.pt(u, cap, .091), .019, "2c4352")
    z = BASE if start_ground else foot-.05
    for k in range(bays+1):
        x, y = wall.xy(k*pitch, .12)
        m.column(x, y, z, .292, cap-z+.035, ALLOY, 10 if m.detail else 5)
        if m.detail:
            for j in range(1, floors, 2):
                m.column(x, y, foot+spacing*j, .303, .08, GREY, 10)
            m.box(x, y, cap+.005, .36, .33, .18, VENT)
            if floors > 3:
                m.beam(wall.pt(k*pitch, cap+.12), wall.pt(k*pitch, cap+.78, .29), .055, EDGE)


def hall(m):
    # The low wing has an entrance facing east, a long service counter
    # facing south and an enclosed junction with the upper bridge.
    block = [(-45, -26), (4, -26), (4, 8), (-4, 8), (-4, -7), (-45, -7)]
    m.prism(block, BASE, WING, DEEP, cap=PLANT)
    for a,b,n in [(block[0], block[1], 9), (block[1], block[2], 5),
                  (block[3], block[4], 2), (block[4], block[5], 7),
                  (block[5], block[0], 3)]:
        glazing(m, a, b, n, 3, 4.05, WING)
        if m.detail:
            wall = m.wall(a, b)
            for j in range(1, 4*n):
                m.wire(wall.pt(j*wall.length/(4*n), BASE, .06),
                       wall.pt(j*wall.length/(4*n), 4.1, .06), .034, EDGE)
    for x in (-44.16, -40.42, -36.27, -31.96, -27.88, -23.73, -19.48, -15.2, -10.8, -6.26):
        m.column(x, -27.4, BASE, .111, 2.72, EDGE, 7)
    m.box(-24.89, -26.81, 3.51, 38.75, 1.79, .32, ALLOY)
    m.beam((-44.31, -27.65, 3.67), (-5.55, -27.65, 3.67), .273, ALLOY, 9 if m.detail else 5)
    m.box(-25.3, -26.11, BASE, 39.18, .28, .81, ALLOY)
    m.box(-3.44, -26.09, BASE, 4.02, .2, 3.12, ALLOY)
    if m.detail:
        for k in range(18):
            x = -43.64 + 2.1*k
            m.box(x, -26.12, BASE+.86, 2.04, .18, 1.39, CLEAR if k%4 == 3 else DEEP)
            m.box(x, -26.29, BASE+.81, 2.05, .65, .092, NOSING)
        for x in (-41, -33, -25, -17, -9):
            m.light(x, -27.25, 3.31, 5.36, "ffddaa")
    m.box(4.19, -9, 3.87, .93, 6.51, .19, ALLOY)
    m.box(4.21, -9, 3.08, .11, 6.28, .11, EDGE)
    m.box(4.12, -9, BASE, .25, 6.26, 2.89, CLEAR)
    m.box(4.12, -9, 4.97, .26, 6.26, 2.81, ALLOY)
    if m.detail:
        for v in range(-12, -5):
            m.box(4.3, v, BASE, .1, .102, 2.96, EDGE)
        m.box(4.27, -9, 5.38, .12, 5.3, 1.99, "849a9a")
        m.light(4.57, -9, 3.61, 6.94, "ffd599")
    m.edge(block, WING+.055, .116, ALLOY, 4)


def tower(m):
    # A shared datum aligns the gold bands on the tower and the bridge.
    ground_floor = [(-9.45, 8), (24.31, 8), (24.31, 20.48),
                    (19.13, 20.48), (-9.45, 20.48)]
    m.prism(ground_floor, BASE, 4.06, DEEP)
    for x in (-4.79, 4.63, 14.09):
        # Rounded ground offices behind the north colonnade.
        apse = [(x+4.29*cos(i*pi/10), 20.21+1.8*sin(i*pi/10)) for i in range(11)]
        m.prism(apse, BASE, 4.06, MID)
        if m.detail:
            for u,v in apse:
                m.column(u, v, BASE, .059, 3.08, EDGE, 5)
    m.box(8.5, 15, 4.04, 36, 14, CROWN-4.04, ALLOY, top=PLANT)
    glazing(m, (-9.5, 8), (26.5, 8), 6, 12, 4.05, 45.94)
    glazing(m, (26.5, 22), (-9.5, 22), 6, 12, 4.05, 45.94, rear=True)
    for y in (7.96, 22.04):
        m.box(8.5, y, 45.82, 36, .095, 1.26, ALLOY)
        for i in range(7):
            m.column(-9.5+i*6, y, 45.8, .28, 1.36, ALLOY, 8)
    # The cool opaque ends and emergency stair have no automatic windows.
    m.box(22.75, 25.75, BASE, 7.5, 7.5, 43.3, ALLOY, top=GREY)
    m.box(22.75, 25.75, 44.18, 7.78, 7.78, .58, PANEL, top=GREY)
    m.box(19.02, 25.53, 3.6, .17, 1.97, 40.59, FRONT)
    if m.detail:
        for i in range(11):
            m.box(19.01, 25.53, 4.05+i*3.64, .23, 2.01, .35, GREY)
        for x in (-9.53, 26.53):
            for i in range(12):
                z = 4.05+i*3.72
                m.wire((x, 8, z), (x, 29.51 if x>0 and i<11 else 22, z), .022, GREY)
            for i in range(1, 12):
                y = 8+i*1.8
                if y>22 and x<0:
                    break
                m.wire((x, y, 4.06), (x, y, 47.02 if y<22 else 44.18), .017, GREY)
        for j in range(11):
            z = 4.05+j*3.64
            m.wire((19.02, 29.54, z), (26.48, 29.54, z), .023, GREY)
        for j in range(1, 5):
            x = 19 + j*1.5
            m.wire((x, 29.54, BASE), (x, 29.54, 44.2), .021, GREY)
        for x in (-7.5, -2.26, 4.22, 7.73, 11.21, 15.12, 18.37, 22.5, 24.27):
            m.box(x, 7.85, BASE, .095, .17, 3.13, EDGE)
        for y in (9.93, 12.42, 17.4, 20):
            m.column(26.21, y, BASE, .244, 3.18, ALLOY, 9)
        for x in (-9.5, 8.5, 26.5):
            m.light(x, 7.43, 4.3, 6.98, "f4d7ad")
    m.box(24.43, 15, BASE, .27, 6.1, 2.98, CLEAR)
    for y in range(12, 19):
        m.box(24.58, y, BASE, .16, .093, 3.05, EDGE)
    m.light(25.69, 14.9, 3.88, 5.28, "ffddab")


def equipment(m, x, y, z, n, angle=0):
    w = n*1.37
    m.box(x, y, z, w+.31, 1.97, .28, PANEL, angle)
    m.box(x, y, z+.26, w, 1.69, 1.28, "b6bdba", angle)
    if m.detail:
        for i in range(n):
            dx = (i-(n-1)/2)*1.37
            u,v = x+dx*cos(angle), y+dx*sin(angle)
            m.column(u, v, z+1.54, .53, .075, VENT, 9)
            m.column(u, v, z+1.61, .14, .084, GREY, 7)
            for t in (-1, 1):
                p = u-.858*t*sin(angle)
                q = v+.858*t*cos(angle)
                m.box(p, q, z+.41, 1.16, .052, .81, PANEL, angle)


def roofs(m):
    # Plant groups and the long duct returning over the narrow link.
    for x, y, n in [(-40, -11.5, 3), (-37.7, -17.21, 3), (-33.4, -22.4, 2),
                    (-27, -13, 4), (-18.7, -19.5, 2), (-7.5, -17.1, 2)]:
        equipment(m, x, y, WING, n)
    m.box(-17.7, -9, WING, 33.03, .73, .51, ALLOY)
    m.box(-1.67, -.77, WING, .87, 17.05, .51, ALLOY)
    m.box(-23, -15.24, WING, 11.31, .39, .4, GREY)
    m.box(-18.81, -15.43, WING, .44, 6.61, .4, ALLOY)
    for a in [(-.84, 19.51, 2), (8, 18.69, 4), (17.5, 19.7, 3)]:
        equipment(m, *a[:2], CROWN, a[2])
    m.box(8.5, 18.36, CROWN, 32.4, 1.39, .78, GREY)
    m.box(2.54, 17.13, CROWN, 3.94, 4.9, 1.61, PANEL, top=ALLOY)
    ring = rectangle(8.5, 15, 36, 14)
    m.edge(ring, CROWN+.12, .18, ALLOY, 4)
    if m.detail:
        # The south screen folds out from a shared rear rail.
        for i in range(6):
            x = -9.5+i*6
            for k in range(6):
                m.wire((x+k+.39, 8.14, CROWN+.34), (x+3, 15.04, CROWN+.26), .087, VENT)
            m.wire((x+3, 8.14, CROWN+.34), (x+3, 19, CROWN+.28), .114, PANEL)
        for side in (-9.5, 26.5):
            m.wire((side, 8, CROWN+.93), (side, 22, CROWN+.93), .092, VENT)
            for i in range(8):
                y = 8.74+1.78*i
                m.column(side, y, CROWN, .054, .97, VENT, 5)
                m.box(side, y, CROWN+.98, .35, .48, .27, VENT)
        for x in (-6.5, -.5, 5.5, 11.5, 17.5, 23.5):
            m.box(x, 7.89, CROWN+.14, .48, .39, .36, VENT)
    for x in (-9.45, 26.45):
        for y in (8.1, 21.9):
            m.light(x, y, CROWN+.83, 2.31, "ff7862", True)


def antenna(m):
    # The surveys return the roof, but miss the thin lattice above it.
    # Taper and total mast height are estimates.
    x,y = -2.75, 11.36
    m.box(x, y, CROWN, 3.55, 3.55, .61, PANEL)
    def corner(j, k):
        t = j/11
        r = 1.57 - 1.15*t
        return (x+r*cos(k*tau/3), y+r*sin(k*tau/3), CROWN+.6+25.7*t)
    for k in range(3):
        m.beam(corner(0, k), corner(11, k), .122, VENT, 6, .066)
        for j in range(11):
            a,b = corner(j, k),corner(j, (k+1)%3)
            c,d = corner(j+1, k),corner(j+1, (k+1)%3)
            m.wire(a, b, .065, VENT)
            m.wire(a, d, .052, VENT)
            if m.detail:
                m.wire(b, c, .042, VENT)
                if j%2==1:
                    mid = along(c, d, .5)
                    m.wire(along(a, b, .5), mid, .055, RED)
        m.wire(corner(11, k), (x, y, CROWN+26.52), .067, EDGE)
    if m.detail:
        for j in (2, 5, 8):
            u,v,z = corner(j, 2)
            m.beam((u, v, z), (u-.28, v-.69, z), .44 if j==2 else .32, EDGE, 10)
            m.wire((u, v, z), (u+.22, v-.38, z+1.88), .044, VENT)
    z = CROWN+26.16
    m.column(x,y,z,.137, 8.31, RED, 6, upper=.073)
    for i in range(4):
        m.column(x, y, z+i*2+.72, .169, .93, ALLOY, 6)
    m.light(x,y,z+8.33, 3.9, "ff4a29", True)


def build(m):
    apron(m)
    hall(m)
    tower(m)
    roofs(m)
    antenna(m)
