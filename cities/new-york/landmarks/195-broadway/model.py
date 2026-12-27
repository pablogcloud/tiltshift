"""195 Broadway: nine stacked Greek colonnades and a stepped temple tower."""
from art import ashlar, brass, glass, metal, room_window, warm, rectangle

PLACE = dict(name="195 Broadway", at=[-74.0097854, 40.7108754], angle=-31.128,
             group="building", detail=70, view=[4, 2, 62, 17.55, 54, -118],
             anchor=[-2, 0, 122], replace=[[-.5, .7, 7, 7]])

# X follows Dey and Fulton Streets, Y runs toward Fulton. Metres.
W, E, S, N = -47.38, 37.30, -21.69, 25.35
TW, TE, TS = -24.5, -13.9, 14.98          # Fulton Street tower
BASE, TIER, TIERS, RIM = 13.3, 11.35, 8, 107.4
STONE = ashlar("d8d3c7")
FACE = "d8d3c7"
TRIM = "e5e0d4"
SHADE = "aaa59b"
CREAM = "cfc6b2"
BRONZE = metal("8b6a43")
PANE = "34434f"
STEEL = metal("7c8688")
ROOF = "a9aaa5"
WELL = "6e7474"
FAN = metal("3d464a")


def plan(d):
    """The surveyed outline, with its three street walls drawn in by d."""
    return [(W, S+d), (E-d, S+d), (E-d, N-d), (TE, N-d), (TE, TS), (TW, TS),
            (TW, 1.4), (-46.7, 1.4), (-46.7, -10.23), (W, -10.23)]


def skin(m, d, z, top, tint):
    """Street walls and the west return. Fixed rear walls are built once."""
    p = plan(d)
    for i in (0, 1, 2, 9):
        a, b = p[i], p[(i+1) % len(p)]
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def band(m, d, z, top, tint, core):
    ring = plan(d)
    skin(m, d, z, top, tint)
    m.cap(ring, top, tint, holes=[plan(core)[::-1]])
    if m.detail:
        m.cap(ring[::-1], z, SHADE, holes=[plan(core)])


def lay(length, ends, piers, groups):
    """Return bay centres, column lines and piers for one street front."""
    count = sum(groups)
    w = (length-sum(ends)-sum(piers))/count
    bays, columns, solid = [], [], []
    s = ends[0]
    for g, n in enumerate(groups):
        for i in range(n):
            bays.append(s+w/2)
            s += w
            if i < n-1:
                columns.append(s)
        if g < len(piers):
            solid.append((s+piers[g]/2, piers[g]))
            s += piers[g]
    return w, bays, columns, solid


# Dey has two recessed single bays inside its broad intermediate piers.
DEY = lay(E-W, (2.6, 2.6), (6.4, 6.4), (4, 4, 4))
BROADWAY = lay(N-S, (2.6, 2.6), (3.1,), (4, 4))
FULTON = lay(E-TE, (2.6, 5.4), (), (8,))


def fronts(m, d):
    """Walls are set on the front plane so negative offsets are recesses."""
    return ((m.wall((W, S+d), (E, S+d)), DEY),
            (m.wall((E-d, S), (E-d, N)), BROADWAY),
            (m.wall((E, N-d), (TE, N-d)), FULTON))


def posts(m, d, deep, z, top, r):
    h = top-z
    # Corner piers belong to both adjoining streets.
    q = 2.6-d
    for y in (S+d+q/2, N-d-q/2):
        m.box(E-d-q/2, y, z, q, q, h, STONE, top=False, bottom=False)
    m.box(W+1.3, S+d+deep/2, z, 2.6, deep, h, STONE, top=False, bottom=False)
    for w, (_, _, columns, solid) in fronts(m, d):
        for s, width in solid:
            if width < 5:
                w.box(s, z, width, deep, h, STONE, -deep/2, False)
            else:
                for q in (-1, 1):
                    w.box(s+q*(width/2-.95), z, 1.9, deep, h, STONE, -deep/2, False)
        if w.b[0] == TE:
            w.box(w.length-4.4, z, 2, deep, h, STONE, -deep/2, False)
            w.box(w.length-.5, z, 1, deep, h, STONE, -deep/2, False)
        for s in columns:
            x, y = w.xy(s, -r-.08)
            if m.detail:
                m.column(x, y, z, r, h-.55, TRIM, 7, upper=r*.86, cap=False)
                w.box(s, top-.55, r*2.45, r*2, .55, TRIM, -r-.08, False)
            else:
                # Two faces keep the vertical rhythm in the overview.
                a, nose, b = w.pt(s-r, z, -2*r), w.pt(s, z, -.08), w.pt(s+r, z, -2*r)
                for p, q in ((a, nose), (nose, b)):
                    m.quad(p, q, (*q[:2], top), (*p[:2], top), TRIM)


def singles(w):
    """The narrow transitional bays on Dey and Fulton."""
    if w.b[0] == TE:
        return [w.length-2.2]
    return [s for s, width in DEY[3]] if w.a[0] == W else []


def base(m):
    deep = 1.35
    skin(m, deep, -2.5, BASE-2.4, STONE)
    band(m, 0, -2.5, .75, STONE, deep)
    posts(m, .12, deep-.12, .75, BASE-2.4, .68)
    band(m, .05, BASE-2.4, BASE-.55, STONE, deep)
    band(m, -.5, BASE-.55, BASE, TRIM, deep)
    for side, (w, (bay, bays, _, _)) in enumerate(fronts(m, deep)):
        for i, s in enumerate(bays):
            door = (side == 1 and i in (1, 2, 5, 6)) or (side == 0 and 4 <= i < 8)
            g = bay-1.25
            w.panel(s, .8, g, 9.7, glass("2d3a43"), .05)
            if door or (i*7+side*3) % 5 == 1:
                w.panel(s, .85, g*.52, 3.4, warm("a47b4c"), .1)
            w.panel(s, 4.4, g, .75, BRONZE, .13)
            if m.detail:
                for q in (-.27, .27):
                    w.box(s+q*g, .8, .17, .16, 9.7, BRONZE, .1, False)
                w.panel(s, 7.6, g, .2, BRONZE, .13)
                w.panel(s, 10.05, g, .45, BRONZE, .13)
        for s in singles(w):
            w.panel(s, .8, 1.5, 9.4, glass("2d3a43"), .05)


def order(m, k):
    """One three-storey Ionic order, stepped slightly behind the last."""
    d, deep = .06*(k+1), .85
    z = BASE+k*TIER
    top = z+9.7
    skin(m, d+deep, z, top, STONE)
    posts(m, d, deep, z, top, .52)
    last = k == TIERS-1
    band(m, d, top, z+TIER-.5, STONE, d+deep)
    band(m, d-(.75 if last else .45), z+TIER-.5, z+TIER, TRIM, d+deep)
    floors = ((.75, 1.55), (3.75, 2.25), (6.95, 2.35))
    for side, (w, (bay, bays, _, _)) in enumerate(fronts(m, d+deep)):
        if m.detail:
            w.panel(w.length/2, top+1.0, w.length-.3, .16, SHADE, deep+.03)
        for i, s in enumerate(bays):
            g = bay-1.3
            pw = (g-.42)/2
            if m.detail:
                # Stone sill course over the small lower windows.
                w.box(s, z+3.35, g, .3, .22, TRIM, .15)
            for j, (sill, h) in enumerate(floors):
                for q in (-1, 1):
                    x = s+q*(pw+.42)/2
                    pane = room_window(PANE, *w.pt(x, z+sill))
                    if m.detail:
                        w.panel(x, z+sill, pw, h, pane, .05)
                    elif pane.kind == 67 and j:
                        w.panel(x, z+sill, pw, h, pane, .16)
            if m.detail:
                for q in (-1, 1):
                    w.panel(s+q*(pw+.42)/2, z+6.05, pw, .85, BRONZE, .09)
            else:
                w.panel(s, z+3.75, g, 5.55, glass("4d5353"), .06)
        for s in singles(w):
            if m.detail:
                for sill, h in floors:
                    w.panel(s, z+sill, 1.25, h,
                            room_window(PANE, *w.pt(s, z+sill)), .05)
            else:
                w.panel(s, z+3.75, 1.2, 5.55, glass("4d5353"), .06)


def tower(m):
    cx, cy = (TW+TE)/2, (TS+N)/2
    ring = [(TW, TS), (TE, TS), (TE, N), (TW, N)]
    top = BASE+TIERS*TIER
    m.prism(ring, -2.5, RIM, STONE, cap=ROOF)
    north = m.wall((TE, N), (TW, N))
    west = m.wall((TW, N), (TW, TS))
    # Fulton base, loading entries and paired windows.
    for s in (3.05, 7.55):
        north.panel(s, 0, 3.5, 4.3, metal("5c6265"), .06)
        north.panel(s, 5.2, 3.3, 4.6, glass(PANE), .06)
        if m.detail:
            north.box(s, 5.2, .18, .16, 4.6, BRONZE, .12, False)
    for s in (.65, 5.3, 9.95):
        north.box(s, 0 if s != 5.3 else 4.8, .95, .5, 10.9 if s != 5.3 else 6.1,
                  TRIM, .22, False)
    for z, h, out in ((10.9, 1.2, .5), (16.6, .5, .4)):
        north.box(5.3, z, 10.6, out, h, TRIM, out/2)
    for face, w in enumerate((north, west)):
        for f in range(23):
            z = 18.2+f*3.78
            if z > top-3:
                break
            for i in range(4):
                s = 5.3+(-3.35, -1.2, 1.2, 3.35)[i]
                pane = room_window(PANE, *w.pt(s, z))
                if m.detail:
                    if face == 0 or z > 20:
                        w.panel(s, z, 1.2, 2.05, pane, .05)
                elif pane.kind == 67 and (face == 0 or z > 20):
                    w.panel(s, z, 1.2, 2.05, pane, .1)
        if not m.detail:
            for s in (2, 4.1, 6.5, 8.6):
                w.panel(s, 21, 1.1, 81, glass("7d8385"), .05)
        for s in (.5, 10.1):
            w.panel(s, 17.1, .85, top-18.5, TRIM, .07)
    # The crowning cornice turns the free-standing northwest corner.
    m.box(cx-.2, cy+.2, top-.5, TE-TW+.4, N-TS+.4, .5, TRIM)
    # Pedestal and engaged Ionic temple, four columns to a side.
    foot, temple = 107.4, 109.5
    m.box(cx, cy, foot, 9.9, 9.7, temple-foot, STONE, top=TRIM, bottom=False)
    m.box(cx, cy, temple, 7.5, 7.5, 8.5, STONE, top=False, bottom=False)
    for w in m.walls(rectangle(cx, cy, 7.5, 7.5)):
        for i in range(3):
            s = 3.75+(i-1)*2.35
            w.panel(s, temple+.5, 1.35, 3.2, room_window(PANE, *w.pt(s, temple)), .06)
            w.panel(s, temple+3.7, 1.35, .8, BRONZE, .06)
            w.panel(s, temple+4.5, 1.35, 3.2, glass(PANE), .06)
    for i in range(4):
        for j in range(4):
            if i in (0, 3) or j in (0, 3):
                x, y = cx-3.7+i*2.467, cy-3.7+j*2.467
                n = 8 if m.detail else 3
                m.column(x, y, temple, .5, 8.5, TRIM, n, upper=.44, cap=False)
                if m.detail:
                    m.box(x, y, temple+7.95, 1.12, 1.12, .54, TRIM, top=False)
    m.box(cx, cy, 118, 8.9, 8.9, 1.2, STONE)
    m.box(cx, cy, 119.2, 9.7, 9.7, .45, TRIM)
    # Stepped stone pyramid, plinth and gilded ball.
    lo, hi = 119.65, 126.9
    if m.detail:
        n = 11
        for i in range(n):
            q = 9-(9-2.1)*i/(n-1)
            r = 9-(9-2.1)*(i+1)/(n-1)
            z, h = lo+(hi-lo)*i/n, (hi-lo)/n
            a = rectangle(cx, cy, q, q)
            m.sides(a, z, a, z+h, STONE)
            m.cap(a, z+h, TRIM, holes=[rectangle(cx, cy, r, r)[::-1]] if i < n-1 else ())
    else:
        m.prism(rectangle(cx, cy, 9, 9), lo, hi, STONE, roof=rectangle(cx, cy, 2.1, 2.1))
    m.box(cx, cy, hi, 1.8, 1.8, 1.7, TRIM, bottom=False)
    m.box(cx, cy, hi+1.7, 2.2, 2.2, .3, TRIM)
    n, rows = (12, 7) if m.detail else (7, 4)
    m.ellipsoid(cx, cy, hi+2, 1.1, 1.1, 1.1, brass("d9a83f"), n, rows)


def rear(m):
    """Secondary brick windows above the low wing of the neighboring hotel."""
    p = plan(0)
    for a, b in zip(p[5:9], p[6:10]):
        m.quad((*a, -2.5), (*b, -2.5), (*b, BASE+TIERS*TIER), (*a, BASE+TIERS*TIER), STONE)
    flank = m.wall((TW, TS), (TW, 1.4))
    for f in range(23):
        z = 18.2+f*3.78
        if z > 101:
            break
        for s in (3.2, 7.3):
            pane = room_window(PANE, *flank.pt(s, z))
            if m.detail or pane.kind == 67:
                flank.panel(s, z, 1.2, 2.05, pane, .05)
    flank.panel(flank.length/2, 12.5, flank.length-.2, 91, CREAM, .025)
    court = m.wall((TW, 1.4), (-46.7, 1.4))
    court.panel(court.length/2, 15, court.length-.2, 88.5, CREAM, .025)
    court.panel(11, 15, 9.6, 88.5, metal("9ba09f"), .06)
    if m.detail:
        for i in range(9):
            court.panel(6.8+i*1.05, 15, .1, 88.5, STEEL, .1)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .7, STEEL, 14 if m.detail else 6, cap=FAN)
    if m.detail:
        m.column(x, y, z+.7, r*.22, .14, STEEL, 6)
        for a in range(3):
            m.box(x, y, z+.72, r*1.8, .14, .06, STEEL, a*1.0472, bottom=False)


def roof(m):
    top = BASE+TIERS*TIER
    # High masonry parapet around a sunken walk.
    outer = plan(.65)
    inner = [(W+.7, S+1.5), (E-1.5, S+1.5), (E-1.5, N-1.5), (TE+.7, N-1.5),
             (TE+.7, TS-.7), (TW+.7, TS-.7), (TW+.7, .7), (-46, .7),
             (-46, -10.9), (W+.7, -10.9)]
    m.prism(outer, top, RIM, STONE, cap=False)
    m.cap(outer, RIM, TRIM, holes=[inner[::-1]])
    m.sides(inner[::-1], 105.2, inner[::-1], RIM, SHADE)
    m.cap(inner, 105.2, ROOF)
    if m.detail:
        for w, (_, _, _, solid) in fronts(m, .65):
            for s in [1.4]+[p[0] for p in solid]+[w.length-1.4]:
                w.box(s, top, 2.4, .3, RIM-top-.05, TRIM, .1)
    # South roof shelf.
    m.box(3.5, -18, 105.2, 41, 2.05, 6.4, FACE, top=ROOF, bottom=False)

    # Broad 1959-61 mechanical attic with its surveyed equipment well.
    attic = [(-4.15, -16.96), (33.8, -16.96), (33.8, 21), (-12.4, 21),
             (-12.4, 11.9), (-10.5, 11.9), (-10.5, 8.7), (-.45, 8.7), (-4.15, 8.7)]
    attic = attic[:7]+[(-4.15, 8.7)]
    well = [(-.4, -4.8), (19.2, -4.8), (19.2, 8.4), (-.4, 8.4)]
    m.prism(attic, 105.2, 118.8, STEEL, cap=False)
    m.cap(attic, 118.8, "b9b8b0", holes=[well[::-1]])
    m.sides(well[::-1], 112.4, well[::-1], 118.8, STEEL)
    m.cap(well, 112.4, WELL)
    for w in m.walls(attic)[:3]:
        w.panel(w.length/2, 118.3, w.length, .5, TRIM, .05)
        if m.detail:
            n = round(w.length/1.9)
            for i in range(n):
                w.panel((i+.5)*w.length/n, 107.2, .16, 11, metal("667173"), .05)
    if m.detail:
        rail = [(-11.9, 20.5), (33.3, 20.5), (33.3, -16.4), (-3.6, -16.4)]
        for a, b in zip(rail, rail[1:]):
            m.wire((*a, 119.85), (*b, 119.85), .035, "cbd0cf")
            w = m.wall(a, b)
            n = round(w.length/4)
            for i in range(n+1):
                m.wire(w.pt(i*w.length/n, 118.8), w.pt(i*w.length/n, 119.85), .03, "cbd0cf")
        for x, y in ((-8, 17), (2, 16.5), (13, 16), (23, 16), (30, 9), (30, -4),
                     (27, -12), (16, -11), (6, -12)):
            m.box(x, y, 118.8, .9, .9, .35, TRIM, bottom=False)
    # East well: louver screen, fans, ducts and lift penthouse.
    m.box(16, 8.25, 118.8, 5.8, .5, 5.7, STEEL)
    m.box(19.05, 1.6, 118.8, .5, 12.8, 5.7, STEEL)
    m.box(16, -4.65, 118.8, 5.8, .5, 5.7, STEEL)
    m.box(10.6, 1.0, 112.4, 3.8, 5.1, 9.7, "b7b6ae", bottom=False)
    m.box(15.9, .8, 112.4, 4.4, 7.4, 5.3, STEEL, bottom=False)
    for y in (-1, 2.6):
        fan(m, 15.9, y, 117.7, 1.45)
    for x in (1.4, 3.9):
        m.box(x, 1.8, 112.4, 1.8, 11.4, 6.6, metal("a2aaa9"), bottom=False)
    m.box(6.9, 3, 112.4, 1.8, 6, 5.2, metal("c3c5be"), bottom=False)

    # West cooling court with 119 m screen, platforms and large fans.
    court = [(-30.7, -16.96), (-4.15, -16.96), (-4.15, 8.7), (-10.5, 8.7),
             (-10.5, 11.9), (-15.3, 11.9), (-15.3, .5), (-30.7, .5)]
    m.prism(court, 105.2, 112.4, CREAM, cap=WELL)
    screen = m.walls(court)
    for i in (0, 6, 7):
        w = screen[i]
        w.box(w.length/2, 112.4, w.length-(0 if i == 0 else .7), .45, 6.6, STEEL, -.23)
    m.box(-12.9, 6.25, 112.4, 4.75, 11.2, 8.4, STEEL, top=ROOF, bottom=False)
    m.box(-7.3, 4.6, 112.4, 5.6, 7.4, 4, STEEL, top=ROOF, bottom=False)
    m.box(-10.4, -12.6, 112.4, 12.3, 7.4, 3.5, metal("596365"), bottom=False)
    m.box(-23.5, -7.3, 112.4, 8.2, 12.8, 5, metal("b5afa0"), bottom=False)
    for y in (-10.4, -4.2):
        fan(m, -23.5, y, 117.4, 2.6)
    m.box(-11.5, -4.9, 112.4, 6.5, 6.4, 5, metal("b5afa0"), bottom=False)
    fan(m, -11.5, -4.9, 117.4, 2.5)

    # Far west platform and its two rows of small condensers.
    m.box(-36.4, -9.9, 105.2, 10.6, 12.8, 7, CREAM, top=ROOF, bottom=False)
    for x in (-38.1, -35.6):
        if not m.detail:
            m.box(x, -10.35, 112.2, 2, 8.8, 1.5, STEEL, bottom=False)
            continue
        for i in range(4):
            y = -13.8+i*2.3
            m.box(x, y, 112.2, 2, 1.9, 1.5, STEEL, bottom=False)
            m.column(x, y, 113.7, .68, .15, STEEL, 8, cap=FAN)


def build(m):
    base(m)
    for k in range(TIERS):
        order(m, k)
    tower(m)
    rear(m)
    roof(m)
    # Two bare staffs above the central Broadway bays.
    face = m.wall((E, S), (E, N))
    for s in (17.5, 29.5):
        m.beam(face.pt(s, 14.1, .2), face.pt(s, 18.6, 5.2), .09, metal("c7c8c2"), 4)
