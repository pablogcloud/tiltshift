"""T.OP · Torres Obispado, Monterrey. Both towers meet the same stepped podium.

The local datum is 569.75 m. Constitución lies about 4.5 m below it,
Hidalgo about 4.4 m above. This recipe needs the terrain underneath it.
"""
from art import curtain, glass, glow, metal, rectangle, warm, water


PLACE = dict(
    name='T.OP · Torres Obispado',
    at=[-100.34665389, 25.67156652],
    angle=-14.4,
    group='building',
    view=[6.2, 1.82, 143.8, 16.9, 65, 44],
    detail=108,
    replace=[[[-38, -45.75], [37.9, -50.1], [37.9, 45], [15, 45], [15, 46.8], [-38, 46.8]]],
    anchor=[20.5, -20.8, 296.5],
)


SAND = "dddbcc"
BONE = "f3efe3"
REVEAL = "455362"
FRAME = metal("b9cbd0")
FLOOR = "c7cabf"
SHADE = glass("284150")
DECK = 26
CROWN = 300.8


def band(m, wall, start, end, left, right, thickness, tint, out=.19):
    m.quad(wall.pt(start, left, out), wall.pt(end, right, out),
           wall.pt(end, right+thickness, out), wall.pt(start, left+thickness, out), tint)


def office(m):
    x, y, w, d = 20.5, -20.83, 33.8, 36.4
    plate = rectangle(x, y, w, d)
    front, east, back, west = m.walls(plate)
    # Four two-storey sky lobbies cut through the front corners. The glass
    # returns form deep reveals at each terrace, behind the perimeter columns.
    levels = (80.3, 127.9, 175.5, 223.1)
    roof = 282.4
    south = y-d/2
    m.box(x, y, DECK, w-.8, d-.8, 5.5, SHADE, top=False, bottom=False)
    m.prism(plate, DECK+5.5, DECK+6.3, FRAME, bottom=True)
    for i, (low, high) in enumerate(zip((32.3, *[q+7.7 for q in levels]), (*levels, roof))):
        m.prism(plate, low, high, curtain(("38575e","335b62","3b636c","416a73","517a82")[i]),
                cap=REVEAL, bottom=i > 0)
        for j, wall in enumerate((front, east, back, west)):
            width = wall.length
            mid = width/2
            # Floor-line joints and a finer-spaced group of hotel windows.
            if m.detail:
                for k in range(1, 16 if j % 2 == 0 else 18):
                    wall.panel(width*k/(16 if j % 2 == 0 else 18), low, .115,
                               high-low, "92a7a9", .075)
                count = round((high-low)/(3.7 if i == 0 else 4.08))
                for k in range(1, count):
                    hh = low+(high-low)*k/count
                    wall.panel(mid, hh, width, .29, glass("314f59"), .115)
                wall.panel(mid, high-.47, width, .44, FRAME, .091)
            wall.panel(.26, low, .45, high-low, FRAME, .155)
            wall.panel(width-.26, low, .45, high-low, FRAME, .155)
        if i == 4:
            break
        z = high
        inset = 5.3
        m.box(x, y+inset/2, z, w, d-inset, 7.7, curtain("406669"), top=False, bottom=False)
        front.panel(w/2, z+.18, w-.25, 7.06, SHADE, -inset+.04)
        m.box(x, y, z, w+.24, d+.22, .38, FRAME, bottom=False)
        m.box(x, y, z+7.32, w+.24, d+.22, .38, FRAME, top=False)
        for k in range(6):
            xx = x-w/2+.45+(w-.9)*k/5
            m.box(xx, south+.42, z+.38, .7, .72, 6.94, BONE, top=False, bottom=False)
        if m.detail:
            for k in (1, 4):
                m.box(x-w/2+(k+.5)*w/6, south+4.3, z+.4, 3.8, 1.2, 6.9,
                      "9b5743" if (k+i) % 3 == 1 else "718286", top=False)
            front.panel(w/2, z+.42, w, 1.24, glass("708f97"), .27)
            front.panel(w/2, z+1.64, w, .14, glow("d4e7ed"), .31)
            for k in range(1, 12):
                front.panel(k*w/12, z+.4, .10, 1.28, FRAME, .33)
            m.light(x, south+1.8, z+4.5, 9.2, "f5d3a1", False)
        # Inclined shadow bands return down the east and west faces to the
        # opposite floor line. The south ends remain open at the corner.
        for j, wall in enumerate((east, west)):
            a, b = (inset, d) if not j else (0, d-inset)
            u, v = (z, z-12.4) if not j else (z-12.4, z)
            band(m, wall, a, b, u, v, 7.7, glass("31515a"), .26)
            for delta in (0, 7.12):
                band(m, wall, a, b, u+delta, v+delta, .58, glow("dfebea"), .34)
            if m.detail:
                for k in range(1, 13):
                    t = k/13
                    wall.panel(a+(b-a)*t, u+(v-u)*t+.58, .118, 6.53, "819694", .3)
                band(m, wall, a, b, u+3.7, v+3.7, .16, glass("79959c"), .32)
        back.panel(w/2, z-12.4, w, .6, FRAME, .26)
    # The north edge drops away from a real open screen. Its mechanical
    # volume is visible through the louvers from both side streets.
    m.box(x, y-5, roof, 17.8, 18.8, 6.2, "828f92", top="afbcba", bottom=False)
    m.box(x+3.3, y-6.8, roof+6.2, 7, 10.4, 2.8, "768386", bottom=False)
    for k in range(4):
        m.column(x-8.6+k*5.7, y+10.9, roof, 1.97, 2.73, REVEAL,
                 12 if m.detail else 6, cap="9ca9ac")
    m.box(x, y, roof, w+.31, d+.31, .52, FRAME, bottom=False)
    for j, (wall, h1, h2) in enumerate(((front, CROWN, CROWN), (east, CROWN, roof+1.5),
                                         (back, roof+1.5, roof+1.5), (west, roof+1.5, CROWN))):
        L = wall.length
        n = (36 if j == 0 else 28) if m.detail else 12
        if j == 2:
            n = 3
        for k in range(n):
            height = h1+(h2-h1)*(k+.5)/n
            wall.box((k+.5)*L/n, roof+.52, L/n*(.50 if m.detail else .61), .32,
                     height-roof-.89, metal("c5d2d0"), 0)
        for side in (0, 1):
            band(m, wall, 0, L, h1-.52, h2-.52, .52, glow("ccdcdc"),
                 .22 if side == 0 else -.22)
        if m.detail and j != 2:
            for k in range(3):
                a, b = L*k/3, L*(k+1)/3
                h = h1+(h2-h1)*(k+1)/3
                m.beam(wall.pt(a, roof+.5, -.36), wall.pt(b, h-.44, -.36),
                       .18, FRAME, 4)
    for xx in (x-w/2+.22, x+w/2-.22):
        m.box(xx, south+.22, roof+.51, .52, .52, CROWN-roof-.51, FRAME)
        m.light(xx, south+.22, CROWN, 3.3, "f47b65", True)


def apartments(m):
    x, y, w, d = -22.25, 22.17, 22.4, 28.5
    sides = m.walls(rectangle(x, y, w, d))
    z = 31.6
    step = 3.84
    top = z+32*step
    m.box(x, y, DECK, w-2.6, d-1.5, z-DECK, SHADE, top=False, bottom=False)
    m.box(x, y, z, w, d, top-z, "d6d4c7", top="a9aaa0", bottom=False)
    # Broad concrete fins flank two recessed shafts of balconies. The
    # opposing service ends are punctured with pairs of small openings.
    for side, wall in enumerate(sides):
        L = wall.length
        if side % 2:
            for u in (5.78, L-5.78):
                wall.panel(u, z+.08, 9.36, top-z-.1, glass("486571"), .08)
            wall.panel(L/2, z-.05, 2.12, top-z+.05, REVEAL, .16)
            for u in (.52, 11.02, L-11.02, L-.52):
                wall.box(u, DECK, 1, 1, top-DECK+1.23, BONE, .37)
            for i in range(32):
                q = z+i*step
                for j, u in enumerate((5.78, L-5.78)):
                    if m.detail:
                        wall.box(u, q, 9.52, 1.45, .36, BONE, .73)
                        wall.panel(u, q+.38, 9.26, .89, glass("789397"), 1.4)
                        wall.panel(u, q+1.3, 9.3, .114, FRAME, 1.48)
                        wall.panel(u+.22, q+1.28, .18, 2.54, BONE, .25)
                        if (i*5+j*7+side*9) % 11 < 2:
                            wall.panel(u-(1.98 if i % 2 else -1.98), q+.74, 2.5, 2.4, warm("788e94"), .26)
                    else:
                        wall.panel(u, q, 9.55, .58, BONE, .43)
        else:
            for j, u in enumerate((4.25, L-4.25)):
                wall.panel(u, z+.4, 5.18, top-z-1.07, "b9bbae", .08)
                for i in range(32 if m.detail else 16):
                    q = z+i*step*(1 if m.detail else 2)
                    t = SHADE if (j+side+7*i) % 10 > 1 else warm("7a8588")
                    wall.panel(u, q+.74, 4.26, 1.93 if m.detail else 3.85, t, .17)
                    if m.detail:
                        wall.panel(u, q+.68, .31, 2.12, BONE, .23)
                        wall.panel(u+(-3 if j else 3), q+.8, .77, 1.54, SHADE, .22)
            wall.box(L/2, DECK, 4.25, .61, top-DECK+1.34, SAND, .27)
            wall.panel(L/2, DECK+1.1, 1.12, top-DECK+.18, "9b9f97", .68)
            if m.detail:
                wall.panel(L/2, DECK+1.1, .46, top-DECK+.29, "d0cabe", .77)
                for j in range(2):
                    wall.box(.37+j*(L-.74), z, .72, .64, top-z+1.6, BONE, .34)
    m.box(x, y, top, w+.46, d+.26, .64, BONE, bottom=False)
    m.box(x, y-2.3, top+.64, 7.8, 14.6, 4.99, "9fa39e")
    for j, wall in enumerate(sides):
        L = wall.length
        for k in range(8 if m.detail else 4):
            n = 8 if m.detail else 4
            u = (k+.5)*L/n
            h = (4.93, 4.93-(u/L)*2.77, 2.16, 2.16+(u/L)*2.77)[j]
            if j == 0 and k in (0, n-1):
                h = 5.13
            wall.box(u, top+.64, L/n-.24, .48, h, BONE, .11)
            if j == 0 and m.detail:
                wall.panel(u, top+1.22, L/n-.58, 1.67, REVEAL, .44)
    m.light(x, y+3, top+5.55, 3.7, "ed8267", True)



def portal(m, wall, center, width, grade):
    wall.panel(center, grade-.65, width+.8, 5.36, REVEAL, .18)
    wall.panel(center, grade-.35, width-.45, 4.52, glass("476875"), .27)
    for i in range(5):
        u = center + (i-2)*(width-.5)/5
        wall.panel(u, grade+.14, width/5-.34, 3.52, warm("6f8184") if i == 2 else SHADE, .37)
        wall.panel(u, grade+3.83, width/5-.15, .37, glow("b29874"), .44)
    # At the lower entrance, z near zero belongs to the middle of the
    # façade. Keep the canopy clear of the SDK's foundation snap zone.
    rise = 4.74 if grade < 0 else 4.5
    wall.box(center, grade+rise, width+1.5, 3.11, .36, metal("a9afab"), 1.43)
    wall.panel(center, grade+rise+.01, width+.95, .13, glow("dba976"), 3.02)
    for sign in (-1, 1):
        x = center+sign*(width*.5-.47)
        wall.box(x, grade-.48, .42, .42, rise+.51, BONE, 2.48)
        if m.detail:
            m.light(*wall.xy(x, 1.58), grade+3.86, 7.7, "ffc584", True)


def podium(m):
    # Nine parking floors rise above the low street, fewer on Hidalgo.
    outline = PLACE["replace"][0]
    m.prism(outline, -5.45, DECK, SAND, cap=FLOOR)
    south, east, north1, jog, north2, west = m.walls(outline)
    for face in (south, east, north1, north2, west):
        face.panel(face.length*.5, DECK-.82, face.length-.04, .76, BONE, .1)
    portal(m, south, 53.2, 14.2, -4.43)
    portal(m, north2, 37.7, 13.8, 4.48)
    portal(m, north1, 10.4, 11.52, 4.43)
    for wall, u, w in ((south, 18.9, 34.9),(south, 67.9, 12.4),
                       (north2, 14.3, 26.4)):
        grade = -4.49 if wall is south else 4.5
        wall.panel(u, grade-.4, w, 4.71, glass("344954"), .07)
        for i in range(round(w/4)):
            k = u+w*((i+.5)/round(w/4)-.5)
            wall.panel(k, grade+.23, w/round(w/4)-.51, 3.25,
                       warm("7e9698") if i in (2, 5) else SHADE, .11)
            if m.detail:
                wall.panel(k-1.71, grade-.38, .23, 4.65, BONE, .15)
    # South-facing ventilated bays contrast with the irregular two-storey
    # punches at the west end. The commercial display area stays unbranded.
    L = south.length
    for i in range(8):
        z = 1.09+3*i
        south.panel(.5*L, z, L-.48, 1.62, REVEAL, .08)
        if m.detail:
            south.panel(.5*L, z+.26, L-.48, .54, SHADE, .115)
    for i in range(15):
        k = L*(i+.5)/15
        south.panel(k, 1.02, 1.05, 23.1, BONE, .18)
        if i % 3 == 1:
            south.panel(k, .69, .32, 23.6, metal("c7bca9"), .23)
    south.box(42.7, 7.47, 34.1, .53, 9.93, "6c808a", .47)
    south.panel(42.7, 7.92, 33.35, 8.84, glass("345271"), .78)
    # The distant façade has recessed ventilation slots rather than a
    # uniform punched grid of window lights.
    for k in (3, 13):
        south.panel(L*k/15, 6.48, 7.75, 5.15, "b3b9b3", .21)
        for n in (0, 1, 2):
            south.panel(L*k/15, 6.94+n*1.26, 6.88, .71, SHADE, .26)
    for j, wall in enumerate((east, west)):
        L = wall.length
        center = .5*L
        # A strip of brighter panels is deliberately plain in place of art.
        for i in range(9):
            u = L*((i+.5)/9 if not j else 1-(i+.5)/9)
            if i in (4, 5):
                for k in range(6):
                    wall.panel(u, 7.32+k*2.95, L/9-.23, 1.08, REVEAL, .105)
                continue
            base = -.56+i*1.02
            if i in (1, 3, 6) and m.detail:
                wall.panel(u, base+.3, L/9-.29, DECK-.47-base, "d4cfbf", .065)
            for k in range(3):
                h = base+1.46+5.27*k
                for sign in (-1, 1):
                    v = u+2.29*sign
                    high = h+(1.3 if (i+j+k+sign) % 3 else -.1)
                    if high < 22.75:
                        wall.panel(v, high, 1.48 if k != 1 else 1.77,
                                   min(3.35, 24.2-high), SHADE, .157)
            if m.detail:
                wall.panel(u, base, .092, 25.05-base, "a6aaa6", .18)
        wall.panel(center, 2.72, L*.27, .68, FRAME, .14)
    for wall in (north1, north2):
        for j in range(5):
            wall.panel(.5*wall.length, 10.1+2.92*j, wall.length-.53, 1.82, glass("4d6169"), .12)
        for i in range(1, int(wall.length/3)):
            wall.panel(i*3, 9.65, .55, 15.35, SAND, .21)
    # Parapet and planted recreation deck. The consoles step around the
    # common atrium, clear of the two tower footprints.
    for wall in (south, east, west, north1, north2):
        wall.box(wall.length/2, DECK, wall.length, .33, 1.14, BONE, -.17)
    m.box(-18.7, -21.3, DECK, 27.8, 31.1, .2, "c3af93", bottom=False)
    m.box(-22.16, -24.82, DECK+.2, 13, 20.3, .23, "eeeade")
    m.box(-22.16, -24.82, DECK+.43, 11.6, 19.2, .10, water("43a1b1"))
    m.box(-7.1, -29.1, DECK, 7.5, 24, 3.74, SAND, top="b2b7af", bottom=False)
    m.box(19.21, 20.1, DECK, 25.42, 19.8, 4.74, "d0cbb8", bottom=False)
    m.box(18.22, 20.1, DECK+4.74, 15.41, 9.18, 3.15, "9ea7a3", bottom=False)
    m.box(17.63, 21.1, DECK+7.89, 8.7, 6.51, 1.54, REVEAL, bottom=False)
    for k in range(3):
        m.box(-8+12*k, 37, DECK, 9.2, 6.8, 1, "788c6e", bottom=False)
    if m.detail:
        for i in range(10):
            m.box(-22.7, -10.25+i*.58, DECK+3.3, 17.62, .24, .29, "eee7d4")
        for sign in (-1, 1):
            for u in (-10.1, -5.12):
                m.box(-22.7+8.6*sign, u, DECK+.02, .33, .37, 3.3, BONE)
            m.light(-22.16+7.46*sign, -25, DECK+1.1, 9.8, "9bdbe8", True)
        for i in range(5):
            m.box(-32, -31+3.32*i, DECK+.2, 1.76, .87, .46, BONE)
        for i in range(4):
            m.column(9.8+i*5.9, 13.41, DECK+4.74, 1.47, 1.33, FRAME, 10, cap="556365")
        for j in range(3):
            for k in range(3):
                x, y = -11+j*12+k*2.7, 36.5+(1 if k == 1 else 0)
                m.column(x, y, DECK+1, .12, 1.97, "756553", 5)
                m.column(x, y, DECK+2.23, 1.45, 1.70, "728c69", 7, upper=.81)


def build(m):
    podium(m)
    office(m)
    apartments(m)
