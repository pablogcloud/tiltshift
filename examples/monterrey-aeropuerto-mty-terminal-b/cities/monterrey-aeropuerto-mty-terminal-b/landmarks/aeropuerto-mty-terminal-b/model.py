"""Terminal B del Aeropuerto Internacional de Monterrey · Apodaca, Nuevo León."""
from art import metal, silvered, standing_seam, warm, window


PLACE = dict(
    name='Terminal B del Aeropuerto Internacional de Monterrey',
    at=[-100.11155253, 25.77462462],
    angle=14.45,
    group='building',
    view=[-2.49, -3.12, 4.53, 18.41, 68.5, 46],
    detail=94,
    replace=[[[-30, -65.45], [43.8, -65.45], [43.8, 65.45], [-30, 65.45]]],
    lot={'ground': [[-31.04, -66.49], [44.84, -66.49], [44.84, 66.49], [-31.04, 66.49]],
     'surface': 'plaza'},
)


# Arrivals at -X, apron at +X. The two profiles bend at right angles.
# The survey elevations use 385.35 m as the local curb datum.
ALLOY = metal("b1bbc2")
FLASH = metal("e3e6e4")
RAIL = metal("788489")
SHELL = standing_seam("d4d9dc")
PANEL = metal("a4afb5")
FINS = "87929b"
TRUSS = "38424b"
REVEAL = "243242"
BASE = "43505c"
RUBY = "b93728"
DOOR = "f56f27"
GLASS = silvered("396377")
DARK = silvered("2d465c")
SKY = silvered("b3d6d7")
SOLAR = "2b3b53"
PV_EDGE = "617287"

# The airside vault accelerates near the back and returns steeply over the gates.
PROFILE = [(-8.4, 14.35), (-1, 14.6), (5, 15.2), (10, 16.0),
           (15, 16.95), (20, 18.0), (25, 18.65), (29, 18.87),
           (33, 18.45), (37, 17.55), (41, 16.25), (44.7, 14.95)]


def arc(y):
    return 15.23 - .00076*y*y


def nose(y):
    return -44.45 + .001875*y*y


def panel(m, x, a, b, za, zb, tint, base=0):
    m.quad((x, b, base), (x, a, base), (x, a, za), (x, b, zb), tint)


def west(m):
    # Brace pairs repeat under the eave. The screen dips in the middle,
    # so more of the exposed steel and glass is visible from the street.
    n = 22 if m.detail else 12
    for i in range(n):
        a = 132*i/n-66
        b = 132*(i+1)/n-66
        h, k = arc(a), arc(b)
        u, v = nose(a), nose(b)
        m.quad((u, a, h), (-14, a, h), (-14, b, k), (v, b, k), SHELL)
        m.quad((u, a, h-1), (v, b, k-1), (-30, b, k-1), (-30, a, h-1), "d0d3d1")
        m.quad((v, b, k-1), (u, a, h-1), (u, a, h), (v, b, k), ALLOY)
        m.quad((-14, a, h-1.3), (-14, b, k-1.3), (-14, b, k), (-14, a, h), RAIL)
        panel(m, -28.9, a, b, h-.93, k-.93, GLASS, 3.75)
        # The hall is backlit across the curb. The recessed soffit lamps
        # follow its curved lip rather than a straight line of office bays.
        if abs(a+b) < 115:
            m.quad((u+.75, a, h-1.052), (v+.75, b, k-1.052),
                   (v+1.13, b, k-1.052), (u+1.13, a, h-1.052), warm("dfc99e"))
            if not m.detail:
                panel(m, -28.95, a, b, h-1.43, k-1.43, window("85a6b1"), 5.19)
        ya, yb = 5.45+.001*a*a, 5.45+.001*b*b
        panel(m, -30, a, b, ya, yb, FINS, .45)
        m.quad((-30, a, ya), (-28.9, a, ya), (-28.9, b, yb), (-30, b, yb), RAIL)
        m.quad((-29.94, a, h-1), (-29.94, b, k-1),
               (-28.85, b, k-1), (-28.85, a, h-1), ALLOY)
        if m.detail:
            # Narrow seams on the curved edge and the unoccupied roof panels.
            for j in (0, 1, 2):
                y = a+2*j
                x = nose(y)
                m.wire((x, y, arc(y)-1), (x, y, arc(y)+.06), .04, "777e87")
                if y > 5:
                    m.wire((x+.12, y, arc(y)+.07), (-14.1, y, arc(y)+.07), .061, "9ba8b1")
            for j in range(4):
                y = a+1.5*j+.75
                m.box(-30.07, y, .47, .15, .16, 4.91+.001*y*y, ALLOY)
                m.box(-29.02, y, 5.12, .16, .11, arc(y)-6.14, TRUSS)
                if abs(y) < 55:
                    z = 5.61+.001*y*y
                    m.box(-28.97, y, z, .08, 1.34, arc(y)-z-1.77, window("7d9ead"))
            for j in (1, 3):
                y = a+1.5*j
                m.box(-30.2, y, 2.13, .22, .2, .65, window("ffe7af"))
    m.box(-29.48, 0, 0, 1.34, 131, .48, BASE, bottom=False)
    for y in (-66, 66):
        x, z = nose(y), arc(y)
        m.box((x-14)/2, y*.998, z-.99, -14-x, .28, .98, ALLOY)
        m.light(x+.2, y*.994, z+.18, 3.3, "ff382e", True)
    for y in range(-54, 55, 12):
        z = arc(y)
        # Paired H-frames extend over the roof, tied back toward the spine.
        m.beam((-29.5, y, 6.75), (nose(y)+.25, y, z-.84), .245, TRUSS, 4)
        if m.detail:
            for x in (-29.82, -28.55):
                m.box(x, y, .46, .32, .45, z-.46, TRUSS, top=False)
                m.box(x, y, z-.12, .41, .49, 3.2, ALLOY)
            for h in (7.3, 9.6, z+1.6):
                m.box(-29.16, y, h, 1.27, .33, .26, RAIL)
            m.wire((-28.55, y, z+2.85), (-20, y, z+.16), .057, "67767f")
            m.wire((-29.82, y, z+2.85), (nose(y)+1, y, z+.16), .057, "67767f")
        else:
            m.box(-29.38, y, .42, .42, .6, z+2.49, RAIL)
        m.light(-32.6, y, 7.36, 12.85, "ffe7cb")
        if abs(y) < 51:
            m.light(nose(y)+.16, y, z-1.22, 5.6, "ffefcb")
    for y in (-47, 1, 45):
        m.box(-30.22, y, 0, .75, 6.3, 3.36, RUBY)
        m.box(-30.68, y, .12, .18, 5.63, 2.87, window("ab7b60"))
        m.box(-30.72, y, 3.12, 1.06, 6.86, .34, RUBY)
        if m.detail:
            for j in range(-4, 5):
                m.box(-30.18, y+1.47*j, 3.78, .18, .86, .9, window("c79050"))
            for k in (-1, 0, 1):
                m.box(-30.81, y+1.4*k, 0, .14, .15, 3.05, TRUSS)
            m.box(-30.48, y+3.77, 0, .62, .74, 3.78, DOOR)
        m.light(-31.51, y, 2.7, 7, "ffb67a")


def east(m):
    # Eleven pairs of ventilators flank independent bands of roof light.
    for (a, z), (b, h) in zip(PROFILE, PROFILE[1:]):
        m.quad((a, -66, z), (b, -66, h), (b, 66, h), (a, 66, z), SHELL)
        for s in (-1, 1):
            y = 66*s
            face = [(a, y, z-1.03), (b, y, h-1.03), (b, y, h), (a, y, z)]
            m.quad(*(face if s == -1 else face[::-1]), PANEL)
            if a < 41:
                # A very small return of the vault above the solid service end.
                m.quad((a, y, z-1.03), (a, y*.989, z-1.03),
                       (b, y*.989, h-1.03), (b, y, h-1.03), RAIL)
        if a >= 10:
            for y in range(-54, 55, 12):
                # Raised continuous ridges admit daylight between the PV tables.
                for s in (-1, 1):
                    v = y+s*1.05
                    points = [(a, v, z), (b, v, h), (b, v, h+.82), (a, v, z+.82)]
                    m.quad(*(points if s == -1 else points[::-1]), PANEL)
                m.quad((a, y-1.05, z+.82), (b, y-1.05, h+.82),
                       (b, y+1.05, h+.82), (a, y+1.05, z+.82), SKY)
                if a == 10 or b == 44.7:
                    x, k = (a, z) if a == 10 else (b, h)
                    panel(m, x, y-1.05, y+1.05, k+.82, k+.82, FLASH, k)
    for y in range(-60, 61, 12):
        for v in (y-1.45, y+1.45):
            if m.detail:
                m.column(38.68, v, 16.35, 1.03, 1.13, RAIL, 8, cap=False)
                m.column(38.68, v, 17.48, 1.09, .45, ALLOY, 8, cap=FLASH)
            else:
                m.box(38.68, v, 16.55, 1.84, 1.73, 1.12, ALLOY, bottom=False)
    m.box(-11.2, 0, 11.66, 5.62, 131.3, 1.08, RAIL, top=DARK)
    if m.detail:
        for y in range(-60, 61, 3):
            m.box(-11.2, y, 12.73, 5.48, .16, .18, ALLOY, bottom=False)
    m.box(-8.29, 0, 11.78, .36, 131.8, 2.57, RAIL)
    m.box(44.44, 0, 13.99, .52, 132, .96, ALLOY, top=False)
    if m.detail:
        for x in (-13.92, -8.56):
            m.wire((x, -65, 14.33), (x, 65, 14.33), .074, "98a1aa")
            for y in range(-64, 65, 4):
                m.wire((x, y, 12.61), (x, y, 14.33), .056, "798790")
        for y in (-39, 39):
            m.box(29, y, 18.78, .52, .25, .96, RAIL)
            m.wire((29, y, 19.6), (29, y, 21.8), .061, "788287")


def photovoltaics(m):
    # Panels follow the measured roof profiles. Group their cells in long,
    # slightly separated strips so the broad pattern survives at city scale.
    for (a, z), (b, h) in zip(PROFILE, PROFILE[1:]):
        if a >= 33:
            break
        for y in range(-60, 61, 12):
            w = 5.74 if a < 10 else 3.18
            m.quad((a, y-w, z+.1), (b, y-w, h+.1), (b, y+w, h+.1),
                   (a, y+w, z+.1), SOLAR)
            if m.detail:
                for v in (y-w*.5, y, y+w*.5):
                    m.quad((a, v, z+.13), (b, v, h+.13),
                           (b, v+.12, h+.13), (a, v+.12, z+.13), PV_EDGE)
        if m.detail:
            y = 65.74 if a < 10 else 63.18
            m.box(a, 0, z+.09, .13, 2*y, .095, PV_EDGE, bottom=False)
    for i in range(6):
        a = i*12-65.6
        b = min(a+11.34, 1)
        for k in (0, 1):
            # Southern panels step back from the bowed western fascia.
            x = max(nose(a), nose(b))+1.55 if k == 0 else -27.25
            right = -30.5 if k == 0 else -16.5
            if k == 0 and i == 5:
                continue
            for start, stop in ((a, (a+b)/2), ((a+b)/2, b)):
                z, h = arc(start)+.135, arc(stop)+.135
                m.quad((x, start, z), (right, start, z), (right, stop, h), (x, stop, h), SOLAR)
                if m.detail:
                    for j in (1, 2, 3):
                        u = x+(right-x)*j/4
                        m.quad((u, start, z+.03), (u+.13, start, z+.03),
                               (u+.13, stop, h+.03), (u, stop, h+.03), PV_EDGE)

def ends(m):
    # Solid end walls close off the separate vaults at the ends of the hall.
    for s in (-1, 1):
        y = s*65.45
        m.box(-22, s*65.03, 0, 16, .84, 11.15, PANEL)
        m.box(-11.2, s*65.04, 0, 5.6, .82, 12.44, DARK)
        for (a, z), (b, h) in zip(PROFILE, PROFILE[1:]):
            edge = [(a, y, 0), (b, y, 0), (b, y, h-.94), (a, y, z-.94)]
            m.quad(*(edge if s == -1 else edge[::-1]), PANEL)
        m.box(7.1, y+s*.06, 0, 73.9, .22, .66, BASE, bottom=False)
        if not m.detail:
            continue
        for x in range(-26, 44, 6):
            m.box(x, y+s*.09, .65, .17, .15, 10.15, ALLOY)
        for z in (3.7, 7.3, 10.9):
            m.box(7.07, y+s*.12, z, 73.85, .12, .11, "92a1a9")
        # The elevated access door at the north end meets a separate walkway.
        if s > 0:
            m.box(-24, y+.22, 4.7, 7.4, .58, 5, BASE)
            m.box(-24, y+.58, 5.2, 6.1, .28, 3.8, DARK)
            m.box(6, y+.23, 0, 13, .61, 4.45, RAIL)
        else:
            for x in (-18, 16, 34):
                m.box(x, y-.22, .03, 2.85, .38, 3.01, TRUSS)
                m.box(x, y-.52, 3.04, 3.44, .98, .21, ALLOY)
            m.box(34, y-.44, 4.83, 3.6, .96, .34, RAIL)
            for i in range(20):
                m.box(25.75+.33*i, y-.52, .24*i, .36, .91, .26, ALLOY)
            m.beam((25.56, y-.95, .88), (32.4, y-.95, 5.87), .07, RAIL, 4)
            for x in (32.6, 35.41):
                m.box(x, y-.85, 0, .2, .2, 5.83, RAIL)
                m.box(x, y-.64, 4.99, .21, .81, .17, ALLOY)


def apron(m):
    # The three feeder passages leave the terminal at mezzanine level.
    # Stop at the structural threshold before each independent air bridge.
    m.box(43.38, 0, 0, .84, 130.9, 4.7, BASE)
    m.box(43.21, 0, 4.7, .8, 130.83, 9.42, DARK)
    m.box(44.26, 0, 4.22, 2.72, 130.97, .49, ALLOY)
    m.box(43.88, 0, 7.74, .72, 131, .35, ALLOY)
    m.box(43.81, 0, 10.26, .51, 131, .2, TRUSS)
    m.box(43.81, 0, 13.94, 1.18, 131, .67, ALLOY)
    for i in range(11):
        y = -60+i*12
        m.box(43.93, y, .4, .3, 8.88, 3.52, PANEL)
        if m.detail:
            for j in (-4, 0, 4):
                m.box(43.69, y+j, 4.62, .21, .18, 9.52, TRUSS)
            m.box(43.77, y-5.91, 4.62, .35, .29, 9.52, RAIL)
            m.box(44.12, y+4.7, .2, .22, 1.43, 2.26, REVEAL)
            if i in (1, 3, 5, 6, 9):
                m.box(43.74, y, 5.3, .19, 3.81, 1.69, window("a8b5bc"))
                m.light(44.52, y, 4.03, 4.5, "ffdda4")
    for y in (-60, 24, 60):
        m.box(47.12, y, 5.85, 7.16, 8.05, 4.03, DARK)
        m.box(47.22, y, 5.65, 7.11, 8.32, .54, RAIL)
        m.box(47.17, y, 9.73, 7.22, 8.3, .55, ALLOY, top=FLASH)
        m.box(50.81, y, 6.17, .31, 7.67, 3.68, TRUSS)
        if m.detail:
            for s in (-1, 1):
                v = y+s*4.1
                m.beam((44.12, v, 3.35), (48.66, v, 5.88), .25, RAIL, 4)
                m.beam((43.79, v, 6.08), (47.31, v, 9.77), .155, ALLOY, 4)
                m.beam((47.31, v, 9.77), (50.68, v, 6.08), .155, ALLOY, 4)
                m.box(50.99, y+s*2.06, 6.1, .21, 3.14, 3.51, REVEAL)
        m.light(47.17, y, 5.55, 4.55, "ffce94")


def build(m):
    west(m)
    east(m)
    photovoltaics(m)
    ends(m)
    apron(m)
