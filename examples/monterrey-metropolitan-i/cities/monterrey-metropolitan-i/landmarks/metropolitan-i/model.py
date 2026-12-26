"""Metropolitan Center Torre I · San Pedro Garza García, Nuevo León."""
from art import glass, glow, metal, scale, silvered, warm, water


PLACE = dict(
    name='Metropolitan Center Torre I',
    at=[-100.3336694, 25.6501826],
    angle=-17,
    group='building',
    view=[-6.85, 0.84, 59.24, 18.05, 56, 139],
    detail=87,
    replace=[[[-48.2, 0.0], [-44.8, -19.6], [-36.8, -21.4], [-36.62, -30.51], [-16.18, -30.98],
      [-15.82, -15.68], [15.41, -14.98], [15.98, -18.66], [19.82, -18.73], [19.82, 36.28],
      [-2.64, 36.28], [-10.54, 40.53], [-17.81, 44.33], [-24.92, 39.23], [-33.01, 35.57],
      [-41.24, 26.61]]],
    lot={'ground': [[-49.58, 0.0], [-45.9, -20.5], [-38.0, -22.4], [-37.8, -31.8],
                [-15.15, -32.1], [-14.73, -16.77], [14.66, -16.04], [15.1, -19.72],
                [20.47, -19.97], [20.47, 37.13], [-2.11, 37.13], [-10.31, 41.46],
                [-17.92, 45.65], [-25.46, 40.12], [-33.72, 36.67], [-42.1, 27.32]],
     'surface': 'plaza'},
)


IVORY = metal("e4e2d8")
BLUE = glass("16517a")
DARK = glass("263b4b")
RAIL = silvered("517b90")
BRONZE = "956342"


def gallery(m):
    # The left half of the concave arcade steps down from the pool deck.
    base = PLACE["replace"][0]
    m.prism(base, 0, 15.28, "dcd8cd", "b6ae9c")
    for j, w in enumerate(m.walls(base)):
        if j in (8, 9):
            for z in (4.22,9.22,14.22):
                w.panel(w.length/2, z, w.length, .56, "baa894", .07)
            continue
        mid = w.length/2
        if j in (3, 4, 5, 6, 7):
            for i in range(4):
                w.panel(mid, 1.08+i*3.56, w.length-.38, 1.83, DARK, .095)
            if m.detail:
                w.row(max(1, round(w.length/3.3)), .5, 14.08, .32, IVORY, out=.18)
            continue
        for i in range(3):
            z = 5*i
            # Dark shopfronts interrupted by projecting bronze balcony beams.
            w.panel(mid, z+.2, w.length-.12, 4.14, DARK, .095)
            if i:
                w.panel(mid, z+.12, w.length-.08, 1.1, RAIL, .36)
            if m.detail:
                w.box(mid, z+4.16, w.length, .63, .58, BRONZE, .33)
                w.row(round(w.length/2.51), z+.16, 4, .125, "54483b", out=.21)
            else:
                w.panel(mid, z+4.16, w.length, .61, BRONZE, .21)
            if j in (10, 11, 12, 13, 14):
                w.panel(mid, z+4.13, w.length-.21, .14, glow("f2b871"), .72)
                if (i+j) % 3 == 1:
                    w.panel(mid-.9, z+1.25, 1.94, 2.29, warm("6d6258"), .15)
        if j in (0, 10, 11, 12, 13, 14, 15):
            for a in (-1,1):
                w.box(mid+a*(mid-.41), .11, .56, .44, 14.83, "cdbfae", .31)
            if j in (11, 14):
                w.panel(mid, .14, 5.91, 4, RAIL, .36)
                w.box(mid, 4.07, 6.28, .78, .27, IVORY, .39)
                if m.detail:
                    w.row(4, .16, 3.89, .16, "a9a08b", margin=mid-2.91, out=.4)
            if m.detail:
                for z in (5.01,10.01):
                    w.box(mid, z, w.length-1.44, .38, .37, "636b40", .49, "79914e")
                w.row(max(1, round(w.length/1.28)), 14.5, .52, .26, "4c412d", out=.715)
        if j in (11, 14):
            m.light(*w.xy(mid, 1.8), 4.3, 5.5, "ffbe74")
    # The western return ends in a taller portal, opposite the older hotel.
    m.box(-42.37, 1, 0, 6.05, 18.33, 18.77, IVORY)
    m.box(-45.49, 1, .39, .18, 15.8, 16.73, BLUE)
    for z in (5, 10):
        m.box(-45.61, 1, z, .25, 15.91, .31, IVORY)
    deck = [(-46.37,-.7), (-43.33,-18.71), (-36.44,-20.47), (-35.61,-29.51),
            (-17.1,-30.11), (-16.96,-14.87), (15.61,-14.33), (19.74,-17.12),
            (19.74,15.97), (-15.92,15.97), (-39.24,16.82), (-42.55,13.73)]
    m.prism(deck, 15.25, 18.34, "d8d5c8", "d0bba1")
    # Glazed doors and covered arrival below the stone portal.
    for j in (0, 15):
        w = m.walls(base)[j]
        s = 3.82 if j == 0 else w.length-3.82
        w.panel(s, .24, 6.9, 11.32, BLUE, .57)
        w.box(s, 11.52, 7.55, .81, 2.71, IVORY, .31)
        w.panel(s, 4.14, 6.93, .39, IVORY, .65)
        w.panel(s, .19, 3.83, 3.73, RAIL, .66)
        w.panel(s, .21, .22, 3.58, IVORY, .73)
        m.light(*w.xy(s,.92), 3.91, 5.46, "ffd78d")
    # Tilted, clipped pool and its two sunning terraces.
    pool = [(-42.71,-.91), (-39.4,-12.82), (-33.8,-16.66), (-22.2,-16.45),
            (-21.61,-8.67), (-25.6,-7.42), (-25.75,9.65), (-31.5,11.68),
            (-37.28,11.83)]
    m.prism(pool, 18.31, 18.65, "f1e4cb")
    m.cap(scale(pool, .90, -31.2, -3.5), 18.72, water("3bafbe"))
    if m.detail:
        for i in range(6):
            m.box(-22.31, -5+i*2.86, 18.35, 2.23, 1.15, .33, IVORY)
    for x, y, w, d in ((-27,-24.7,16,4), (-29.7,14.31,18,2.47),
                       (-27,33.06,11,3.16), (-8.1,32.7,17,3), (12.4,32,9,3)):
        z = 18.34 if y < 16 else 15.28
        m.box(x, y, z-.01, w, d, .69, "967a57", top="6d9147")
        for k in (-1, 0, 1):
            m.tree(x+k*w*.33, y, z+.66, 5.6+k*.63, "palm")
    m.box(1.22, 19.67, 15.23, 15.7, 7.5, 5.03, DARK, top="e0dcca")
    m.box(1.22, 23.33, 19.27, 17.5, 3.02, .48, IVORY)
    m.light(2.59, 23.66, 18.86, 5.3, "ffbf81")


def frame(m, wall, start, end, w, out):
    # A shallow upward sweep connects adjacent white corner blades.
    n = 6 if m.detail else 3
    def rim(i, offset):
        t = i/n
        return wall.pt(t*wall.length, start+(end-start)*t-min(4.3,wall.length**2*.006)*t*(1-t)+offset, out)
    for i in range(n):
        m.quad(rim(i,-w), rim(i+1,-w), rim(i+1,0), rim(i,0), IVORY)


def penthouse(m, wall, a, b):
    n = 6 if m.detail else 3
    foot = 117.02
    def point(i):
        t = i/n
        return wall.pt(t*wall.length, a+(b-a)*t-min(4.3,wall.length**2*.006)*t*(1-t))
    for i in range(n):
        p, q = point(i), point(i+1)
        x, y, z = p
        u, v, h = q
        m.quad((x,y,foot), (u,v,foot), q, p, BLUE)
        m.quad(p, q, (u*.945,v*.945,h), (x*.945,y*.945,z), IVORY)
        m.quad((u*.945,v*.945,foot), (x*.945,y*.945,foot),
               (x*.945,y*.945,z), (u*.945,v*.945,h), "9facac")
    frame(m, wall, a, b, 1.22, .09)


def build(m):
    gallery(m)
    # A central slot divides each convex end. The two broad elevations have
    # a single stack of inset loggias above the white belt.
    shaft = [(-13.29,-12.87), (13.29,-12.87), (16.05,-2.83), (16.05,2.83),
             (13.29,12.87), (-13.29,12.87), (-16.05,2.83), (-16.05,-2.83)]
    peaks = [120.4,126,123,122.1,120.4,126,123,122.1,120.4]
    m.prism(shaft, 18.28, 117.04, BLUE, "9aa3a4")
    for j, w in enumerate(m.walls(shaft)):
        mid = w.length/2
        penthouse(m, w, peaks[j], peaks[j+1])
        if j in (0, 4):
            # Main façade, mirror shoulders and the slender dark balcony cut.
            for c in (-1, 1):
                w.panel(mid+7.97*c, 18.49, 8.19, 78.6, glass("1a5679"), .07)
                for row in range(25):
                    if (row*19+j*3+c*8+row*row) % 37 < 10:
                        s = mid+(6.3+(row*13+j*2)%5)*c
                        w.panel(s, 19.8+row*3.5, 1.87, 1.9, warm("4c6e7d"), .16)
            w.panel(mid, 18.42, 5.78, 94.91, DARK, .105)
            for i in range(27):
                z = 18.7+i*3.5
                w.panel(mid, z+.25, 5.47, 1.06, RAIL, .28)
                if m.detail:
                    w.box(mid, z, 5.91, .75, .24, "829698", .22)
                    w.panel(mid, z+1.37, .125, 1.94, "192e40", .2)
                if (i+j*2) % 11 == 3:
                    w.panel(mid+1.1, z+1.46, 1.91, 1.75, warm("5b6868"), .21)
            frame(m, w, 97.9, 97.9, 1.85, .69)
            if m.detail:
                for d in (-1,1):
                    w.panel(mid+3.42*d, 18.46, .21, 96.8, "4a768d", .17)
        elif j in (2, 6):
            w.panel(mid, 18.43, w.length, 94.91, DARK, .105)
            for i in range(27):
                z = 18.7+3.5*i
                w.panel(mid, z+.1, 5.65, .93, RAIL, .33)
                if m.detail:
                    w.box(mid, z, 5.68, .74, .19, "c6c4b8", .17)
                if (i+j) % 9 == 5:
                    w.panel(mid-.89, z+1.32, 2.27, 1.89, warm("606964"), .21)
        else:
            w.panel(mid, 18.4, w.length-.5, 94.9, glass("185577"), .055)
            for row in range(26):
                for bay in range(4):
                    if (row*29+bay*7+j*13+row*bay*3) % 43 < 5:
                        w.panel((bay+.5)*w.length/4, 19.8+row*3.5, 1.81, 1.9,
                                warm("4b6872"), .15)
            for i in range(6):
                z = 28.04+i*14
                w.panel(mid, z, w.length+.04, 1.2 if i < 5 else 1.72, IVORY, .19)
        if m.detail:
            for i in range(28):
                w.panel(mid, 21.89+i*3.5, w.length, .085, "1a4761", .082)
            w.row(round(w.length/1.85), 18.46, 98.39, .075, "51788b", out=.094)
    for j in (0, 1, 4, 5):
        x,y = shaft[j]
        m.box(x, y, 17.8, 1.23, 1.26, peaks[j]-17.8, IVORY)
    # Recessed service roof. Only the edge of the equipment enclosure
    # projects above the short end of the parapet.
    m.box(1.3, -.9, 117, 11.4, 10.2, 4.73, "a4adab", top="dedccf")
    if m.detail:
        for x in (-8.8, 9.71):
            for y in (-5.66, 0, 5.66):
                m.box(x,y,117,3.8,4.63,2.03,"bdc0bb")
                m.column(x,y,119,1.38,.32,"667375",10)
    for x,y in (shaft[1],shaft[5]):
        m.light(x,y,125.97,1.27,"ff734c",bulb=True)
