"""Alterna Business & Health Center · Vidal Arquitectos, Obispado, Monterrey."""
from art import ashlar, glass, metal, pavers, silvered, warm


PLACE = dict(
    name='Alterna Business & Health Center',
    at=[-100.34141, 25.670025],
    angle=-14.0,
    group='building',
    view=[0.0, -2.0, 48.0, 17.6, 58, 132],
    detail=125,
    replace=[[[-11.3, -44.8], [12.8, -44.8], [12.8, 44.8], [-11.3, 44.8]]],
    lot={'ground': [[-11.4, -45.4], [13.4, -45.4], [13.4, 45.4], [-11.4, 45.4]],
         'surface': 'plaza'},
    anchor=[0.5, -31.0, 105.0],
)


# Palette from Vidal Arquitectos photography (Alterna1, Alterna2, Alterna8):
# crisp pale cream limestone end walls & slot-punched inner faces,
# jet-black perforated metal podium screens, dark reflective blue-grey curtain wall.
STONE = ashlar("dcd6ca")
STONE_PALE = "e5e0d5"
ROOF_C = "94928c"
BLACK_SCREEN = metal("1c1f23")
DARK_TRIM = metal("2d333a")
CURTAIN = glass("21303b")
CURTAIN_TOP = silvered("354b5a")
RAIL = silvered("667e8c")
PAVE = pavers("b8b3aa")
OFFICE_LIT = (warm("455864"), warm("546874"))
LOBBY_WARM = warm("796a54")

POD_H = 33.0
X0, X1 = -11.2, 12.0   # 23.2 m E-W
XC = (X0 + X1) / 2     # +0.4 m
W = X1 - X0            # 23.2 m


def is_lit(fl, bay, salt):
    return (fl * 13 + bay * 7 + salt * 11 + fl * bay * 5) % 23 < 5


def shared_podium(m):
    # Shared 9-level parking & retail podium: X=[-11.2, +12.0], Y=[-44.2, +44.2] (88.4 m N-S), Z=-3.5..33.0 m
    # Skirt extends to -3.5 m to absorb the 3.8 m Obispado hill slope toward Av. Constitución.
    # Pale cream limestone end walls (south Constitución & north Hidalgo)
    m.box(XC, -33.5, -3.5, W, 21.4, POD_H + 3.5, STONE, top=PAVE, bottom=False)
    m.box(XC, 33.5, -3.5, W, 21.4, POD_H + 3.5, STONE, top=PAVE, bottom=False)
    # Contrasting jet-black perforated-metal central parking block bridging between the stone ends!
    m.box(XC, 0.0, -3.5, W + 0.16, 45.8, POD_H + 3.5, BLACK_SCREEN, top=PAVE, bottom=False)
    # West side black screen extends across the entire long western flank (Alterna8.jpg!)
    m.box(X0 - 0.12, -3.0, -3.5, 0.24, 72.0, POD_H + 3.5, BLACK_SCREEN, bottom=False)
    # Subtle horizontal architectural joints on the black metal screen
    if m.detail:
        for lv in range(1, 9):
            z = lv * 3.65
            m.box(X0 - 0.26, -3.0, z, 0.12, 71.6, 0.14, DARK_TRIM)
            m.box(X1 + 0.14, 0.0, z, 0.12, 45.4, 0.14, DARK_TRIM)
    # Ground-floor commercial & lobby entries at South (Constitución) and North (Hidalgo)
    m.box(XC, -44.28, -1.5, W - 4.0, 0.18, 5.4, CURTAIN, bottom=False)
    m.box(XC, -44.32, -1.0, 9.5, 0.14, 4.0, LOBBY_WARM, bottom=False)
    m.light(XC, -46.2, 2.2, 10.0, "ffd18c")
    m.box(XC, 44.28, 0.2, W - 4.0, 0.18, 5.2, CURTAIN, bottom=False)
    m.box(XC, 44.32, 0.5, 9.5, 0.14, 3.8, LOBBY_WARM, bottom=False)
    m.light(XC, 46.2, 3.2, 9.5, "ffd18c")

    # Central elevated terrace glass balustrades on podium roof (Z=33.0 m)
    m.box(X0 + 0.2, 0.0, POD_H, 0.14, 42.0, 1.2, RAIL)
    m.box(X1 - 0.2, 0.0, POD_H, 0.14, 42.0, 1.2, RAIL)
    m.light(XC, 0.0, POD_H + 2.2, 11.0, "ffdca0")


def south_business_tower(m):
    # South Business Center Tower (Constitución 1965):
    # Open recessed pilotis + glazed transfer level (Z=33.0..39.0 m)
    y_s = -43.4
    y_n0 = -21.8   # north face at base of main tower (Z=39.0 m)
    y_n1 = -13.2   # north face leans 8.6 m NORTHWARD by the top (Z=103.5 m)!
    z_tr = 39.0
    z_main = 98.0
    z_top = 103.5

    # Diagonal glazed podium-to-tower triangular transition wedge on north side (Alterna2.jpg!)
    wedge_b = [(X0 + 0.6, y_n0 - 1.5), (X1 - 0.6, y_n0 - 1.5), (X1 - 0.6, y_n0 + 4.2), (X0 + 0.6, y_n0 + 4.2)]
    wedge_t = [(X0 + 0.6, y_n0 - 1.5), (X1 - 0.6, y_n0 - 1.5), (X1 - 0.6, y_n0), (X0 + 0.6, y_n0)]
    m.prism(wedge_b, POD_H, z_tr, CURTAIN_TOP, cap=ROOF_C, roof=wedge_t)

    # Recessed transfer floor core & exposed structural columns (Alterna1.jpg!)
    m.box(XC, -33.2, POD_H, W - 4.2, 15.8, z_tr - POD_H, CURTAIN, bottom=False)
    for cx in (X0 + 1.2, XC - 3.6, XC + 3.6, X1 - 1.2):
        for cy in (y_s + 1.4, y_s + 7.5):
            m.column(cx, cy, POD_H, 0.58, z_tr - POD_H, DARK_TRIM, n=8)
    m.light(XC, -33.0, POD_H + 3.2, 10.0, "ffd896")

    # Main slanted curtain-wall prism (Z=39.0..98.0 m):
    # Base ring at Z=39.0 m, top ring at Z=98.0 m (north edge leans from y_n0 to y_n_mid!)
    frac = (z_main - z_tr) / (z_top - z_tr)
    y_n_mid = y_n0 + frac * (y_n1 - y_n0)
    ring_b = [(X0 + 0.2, y_s), (X1 - 0.2, y_s), (X1 - 0.2, y_n0), (X0 + 0.2, y_n0)]
    ring_t = [(X0 + 0.2, y_s), (X1 - 0.2, y_s), (X1 - 0.2, y_n_mid), (X0 + 0.2, y_n_mid)]
    m.prism(ring_b, z_tr, z_main, CURTAIN, cap=ROOF_C, roof=ring_t, bottom=True)

    # Upper penthouse sky-glass collar (Z=98.0..103.5 m) continuing the dramatic slant on the north face!
    ring_pb = [(X0 + 1.8, y_s + 1.8), (X1 - 1.8, y_s + 1.8), (X1 - 0.2, y_n_mid), (X0 + 0.2, y_n_mid)]
    ring_pt = [(X0 + 1.8, y_s + 1.8), (X1 - 1.8, y_s + 1.8), (X1 - 0.2, y_n1), (X0 + 0.2, y_n1)]
    m.prism(ring_pb, z_main, z_top, CURTAIN_TOP, cap=ROOF_C, roof=ring_pt)

    # Signature slanted PALE CREAM LIMESTONE north facade (Alterna8.jpg!) spanning Z=39.0..104.2 m
    # Slightly proud of the prism's north face so it reads crisp and bright!
    dy_n = 0.28
    m.quad(
        (X0 + 0.1, y_n0 + dy_n, z_tr),
        (X1 - 0.1, y_n0 + dy_n, z_tr),
        (X1 - 0.1, y_n1 + dy_n, z_top + 0.7),
        (X0 + 0.1, y_n1 + dy_n, z_top + 0.7),
        STONE,
    )
    # Crisp side thickness edges for the slanted limestone blade
    for sx_e in (X0 + 0.1, X1 - 0.1):
        m.beam((sx_e, y_n0 + dy_n, z_tr), (sx_e, y_n1 + dy_n, z_top + 0.7), 0.32, STONE_PALE, n=4)

    # Randomized vertical dark slot windows punched across the slanted limestone north face!
    n_floors = 15
    step = (z_main - z_tr) / n_floors
    for fl in range(n_floors):
        za = z_tr + fl * step + 0.45
        zb = za + step - 0.85
        ta = (za - z_tr) / (z_top - z_tr)
        tb = (zb - z_tr) / (z_top - z_tr)
        ya = y_n0 + ta * (y_n1 - y_n0) + dy_n + 0.08
        yb = y_n0 + tb * (y_n1 - y_n0) + dy_n + 0.08
        for col in range(8):
            if (fl * 7 + col * 5 + (fl // 2) * 3) % 11 in (0, 3, 6):
                cx = X0 + 1.8 + col * (W - 3.6) / 7
                tint = OFFICE_LIT[fl % 2] if is_lit(fl, col, 3) else CURTAIN
                m.quad((cx - 0.36, ya, za), (cx + 0.36, ya, za),
                       (cx + 0.36, yb, zb), (cx - 0.36, yb, zb), tint)

    # Curtain-wall horizontal mullions & sparse warm office lights on South, East, West faces
    for fl in range(n_floors):
        z = z_tr + fl * step
        tf_z = (z - z_tr) / (z_top - z_tr)
        y_nf = y_n0 + tf_z * (y_n1 - y_n0)
        if m.detail or fl % 3 == 0:
            m.box(XC, y_s - 0.06, z, W - 0.2, 0.14, 0.22, DARK_TRIM)
            m.box(X0 + 0.14, (y_s + y_nf) / 2, z, 0.14, y_nf - y_s, 0.22, DARK_TRIM)
            m.box(X1 - 0.14, (y_s + y_nf) / 2, z, 0.14, y_nf - y_s, 0.22, DARK_TRIM)
        # Sparse lit office windows (south, east, west)
        for b in range(5):
            if is_lit(fl, b, 1):
                wx = X0 + 2.4 + b * (W - 4.8) / 4
                m.box(wx, y_s - 0.08, z + 0.35, 3.2, 0.08, step - 0.7, OFFICE_LIT[b % 2], bottom=False)
            if is_lit(fl, b, 2):
                wy = y_s + 2.8 + b * (y_nf - y_s - 5.6) / 4
                m.box(X1 - 0.12, wy, z + 0.35, 0.08, 2.8, step - 0.7, OFFICE_LIT[(fl + b) % 2], bottom=False)
            if is_lit(fl, b, 4):
                wy = y_s + 2.8 + b * (y_nf - y_s - 5.6) / 4
                m.box(X0 + 0.12, wy, z + 0.35, 0.08, 2.8, step - 0.7, OFFICE_LIT[(fl + b) % 2], bottom=False)

    # Floating crisp thin concrete/metal canopy lid crowning the south tower (Z=103.5..105.0 m, Alterna2.jpg!)
    m.box(XC, (y_s + y_n1) / 2, z_top, W + 0.6, (y_n1 - y_s) + 0.8, 0.75, STONE_PALE)
    # Slanted top prow crest linking to the slanted limestone wall
    m.box(XC, y_n1 - 0.4, z_top + 0.75, W + 0.2, 1.2, 0.75, STONE_PALE)
    m.light(XC, (y_s + y_n1) / 2, z_top - 1.5, 9.5, "d8ecff")


def north_health_tower(m):
    # North Health/Medical Center Tower (Hidalgo 1910):
    # Recessed glazed transfer level (Z=33.0..37.6 m)
    y_s, y_n = 19.6, 43.2   # 23.6 m N-S
    yc = (y_s + y_n) / 2
    d = y_n - y_s
    z_tr = 37.6
    z_main = 79.0
    z_top = 84.8

    m.box(XC, yc, POD_H, W - 2.6, d - 2.2, z_tr - POD_H, CURTAIN_TOP, bottom=False)
    m.light(XC, yc, POD_H + 2.5, 9.0, "ffd896")

    # Main 10-story dark reflective curtain-wall volume (Z=37.6..79.0 m)
    m.box(XC, yc, z_tr, W - 0.4, d - 0.4, z_main - z_tr, CURTAIN, top=ROOF_C, bottom=True)

    # Signature PALE CREAM LIMESTONE south face (Alterna1.jpg & Alterna2.jpg!)
    # Wrapping slightly around the upper west/east frame edges to match Alterna8.jpg!
    m.box(XC, y_s - 0.1, z_tr, W + 0.1, 0.45, z_main - z_tr + 1.0, STONE, bottom=False)
    # Pale limestone C-frame rim wrapping top & side of south/west edge (Alterna8.jpg!)
    m.box(X0 + 0.1, yc, z_main - 0.6, 0.55, d, 1.4, STONE_PALE)
    m.box(X1 - 0.1, yc, z_main - 0.6, 0.55, d, 1.4, STONE_PALE)

    # Randomized vertical dark slot windows punched across the limestone south face!
    n_floors = 10
    step = (z_main - z_tr) / n_floors
    for fl in range(n_floors):
        z = z_tr + fl * step
        for col in range(8):
            if (fl * 5 + col * 7 + (fl // 2) * 2) % 11 in (1, 4, 8):
                cx = X0 + 1.8 + col * (W - 3.6) / 7
                tint = OFFICE_LIT[(fl + col) % 2] if is_lit(fl, col, 7) else CURTAIN
                m.box(cx, y_s - 0.36, z + 0.4, 0.72, 0.08, step - 0.8, tint, bottom=False)

        # Horizontal curtain-wall mullions & sparse warm lights on North, East, West faces
        if m.detail or fl % 2 == 0:
            m.box(XC, y_n - 0.1, z, W - 0.2, 0.16, 0.22, DARK_TRIM)
            m.box(X0 + 0.14, yc, z, 0.14, d - 0.2, 0.22, DARK_TRIM)
            m.box(X1 - 0.14, yc, z, 0.14, d - 0.2, 0.22, DARK_TRIM)
        for b in range(5):
            if is_lit(fl, b, 8):
                wx = X0 + 2.4 + b * (W - 4.8) / 4
                m.box(wx, y_n - 0.12, z + 0.35, 3.0, 0.08, step - 0.7, OFFICE_LIT[b % 2], bottom=False)
            if is_lit(fl, b, 9):
                wy = y_s + 2.6 + b * (d - 5.2) / 4
                m.box(X1 - 0.12, wy, z + 0.35, 0.08, 2.8, step - 0.7, OFFICE_LIT[(fl + b) % 2], bottom=False)
            if is_lit(fl, b, 10):
                wy = y_s + 2.6 + b * (d - 5.2) / 4
                m.box(X0 + 0.12, wy, z + 0.35, 0.08, 2.8, step - 0.7, OFFICE_LIT[(fl + b) % 2], bottom=False)

    # Recessed glass rooftop penthouse (Z=79.0..84.8 m) + floating thin roof canopy & triangular fin (87.0 m)
    m.box(XC, yc + 1.0, z_main, W - 3.2, d - 4.0, z_top - z_main, CURTAIN_TOP, top=ROOF_C, bottom=False)
    m.box(XC, yc + 0.6, z_top, W - 1.2, d - 1.6, 0.7, STONE_PALE)
    # Distinctive small triangular architectural fin on the north canopy (Alterna2.jpg!)
    m.tri((XC - 1.6, y_n - 4.0, z_top + 0.7), (XC + 1.6, y_n - 4.0, z_top + 0.7),
          (XC + 0.8, y_n - 4.0, z_top + 2.4), DARK_TRIM)
    m.light(XC, yc, z_top - 1.4, 8.5, "d8ecff")


def build(m):
    shared_podium(m)
    south_business_tower(m)
    north_health_tower(m)
