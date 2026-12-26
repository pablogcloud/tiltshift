"""Hotel Sheraton Ambassador (Wyndham Monterrey Ambassador Centro), Monterrey."""
from art import ashlar, glass, metal, pavers, silvered, turf, warm, water


PLACE = dict(
    name='Hotel Sheraton Ambassador',
    at=[-100.313805, 25.666345],
    angle=-17.5,
    group='building',
    view=[4.0, -6.0, 24.0, 17.8, 56, 202],
    detail=120,
    replace=[[[-33.2, -38.8], [33.2, -35.6], [33.2, 12.8], [-33.2, 12.8]]],
    lot={'ground': [[-33.6, -39.4], [33.6, -36.2], [33.6, 13.2], [-33.6, 13.2]],
         'surface': 'plaza'},
    anchor=[0.0, 1.0, 53.5],
)


# Palette from Wyndham Monterrey Ambassador Centro NE corner photograph (58663-exterior-day-1.jpg):
# warm pinkish-tan / rose-travertine granite ashlar, signature seafoam/teal reflective glass,
# deep bronze-brown stone base & western annex, dark charcoal louvered core.
ROSE = ashlar("cba591")
ROSE_DARK = ashlar("a37b67")
ROSE_PALE = "d9b9a6"
BRONZE_WING = ashlar("6b5649")
BRONZE_TRIM = metal("4a3d36")
LOUVER_DARK = metal("2a3136")
ROOF_C = "948e88"
TEAL_GLASS = silvered("66afa5")
TEAL_DEEP = glass("3d7a74")
DARK_GLASS = glass("23343a")
PAVE = pavers("bdb5ab")
GREEN = turf("4d6f45")
POOL = water("32a8c6")
ROOM_LIT = (warm("5d6e70"), warm("6e7b76"))
LOBBY_WARM = warm("877052")

POD_H = 13.0
WEST_H = 27.0
MAIN_ROOF = 48.8
CROWN_TOP = 53.2


def is_lit(fl, bay, salt):
    return (fl * 13 + bay * 7 + salt * 11 + fl * bay * 3) % 23 < 5


def podium_and_portico(m):
    # Full three-story rose-granite podium covering east & south of block 1903900011741005:
    # X=[-14.0, +32.8], Y=[-35.5, +13.8], Z=0..13.0 m (with recessed NE corner porte-cochère!)
    # Main southern ballroom & podium mass: X=[-14.0, +32.8], Y=[-35.2, +2.0], Z=0..13.0 m
    m.box(9.4, -16.6, 0.0, 46.8, 37.2, POD_H, ROSE, top=PAVE, bottom=False)
    # North podium band under main tower & east toward portico: X=[-14.0, +16.5], Y=[+2.0, +12.2], Z=0..13.0 m
    m.box(1.25, 7.1, 0.0, 30.5, 10.2, POD_H, ROSE, top=PAVE, bottom=False)

    # Recessed NE corner porte-cochère driveway (X=[+16.5, +32.8], Y=[+2.0, +12.2]):
    # Dark bronze-panelled lobby entrance walls recessed inside, supporting upper cantilevered lounge!
    m.box(21.2, 4.8, 0.0, 9.5, 6.2, 5.6, BRONZE_TRIM, bottom=False)
    m.box(21.8, 7.95, 0.2, 8.2, 0.14, 4.4, LOBBY_WARM, bottom=False)
    m.box(26.0, 4.8, 0.2, 0.14, 5.6, 4.4, LOBBY_WARM, bottom=False)
    # Corner structural granite columns supporting the overhanging cantilevered glass lounge
    for cx, cy in ((32.0, 11.4), (24.5, 11.4), (32.0, 5.6)):
        m.box(cx, cy, 0.0, 0.9, 0.9, 5.8, ROSE_DARK, bottom=False)
    # Signature 4-arch tall rose-granite portico screen on the East (Emilio Carranza) corner entrance!
    w_port = m.wall((32.8, 2.0), (32.8, 11.2))
    w_port.box(4.6, 0.0, 9.2, 0.75, 8.2, ROSE_DARK)
    for k in range(4):
        w_port.arch(1.2 + k * 2.25, 0.0, 1.65, 7.2, DARK_GLASS, out=0.4)
    m.light(28.5, 9.5, 4.2, 11.5, "ffd590")

    # Iconic CANTILEVERED SEAFOAM-TEAL GLASS 2nd-floor corner lounge box (Z=5.8..11.2 m, 58663-exterior-day-1.jpg!)
    # Projects boldly over the NE corner porte-cochère along Hidalgo (+Y) and Emilio Carranza (+X)!
    m.box(24.4, 7.0, 5.8, 17.6, 11.2, 5.4, TEAL_GLASS, top=TEAL_DEEP, bottom=True)
    # Upper rose-granite attic parapet crowning the NE corner above the glass lounge (Z=11.2..13.2 m)
    m.box(24.2, 6.8, 11.2, 16.8, 10.6, 2.0, ROSE, top=PAVE, bottom=False)
    # Subtle warm lounge glow inside the cantilevered teal glass box
    m.box(24.5, 12.64, 6.6, 13.5, 0.08, 3.6, ROOM_LIT[0], bottom=False)
    m.box(33.24, 7.0, 6.6, 0.08, 8.5, 3.6, ROOM_LIT[1], bottom=False)

    # Ground-floor rhythmic arched colonnade along Hidalgo (north) and Emilio Carranza (east)!
    w_north = m.wall((16.5, 12.2), (-13.5, 12.2))
    w_north.box(15.0, 0.0, 30.0, 0.35, 5.2, ROSE_DARK)
    n_arches_n = 10 if m.detail else 5
    for k in range(n_arches_n):
        w_north.arch(1.6 + k * (26.8 / n_arches_n), 0.0, 1.9, 4.3, DARK_GLASS, out=0.22)
    w_east = m.wall((32.8, -34.0), (32.8, 1.8))
    w_east.box(17.9, 0.0, 35.8, 0.35, 5.2, ROSE_DARK)
    n_arches_e = 12 if m.detail else 6
    for k in range(n_arches_e):
        w_east.arch(1.6 + k * (32.6 / n_arches_e), 0.0, 1.9, 4.3, DARK_GLASS, out=0.22)
    m.light(2.0, 13.4, 3.2, 9.5, "ffd088")
    m.light(34.0, -16.0, 3.2, 9.5, "ffd088")

    # Outdoor hotel swimming pool & landscaped sun deck on top of southern podium (Z=13.0 m)
    m.box(10.0, -22.0, POD_H, 24.0, 18.0, 0.2, PAVE)
    m.box(10.5, -22.5, POD_H + 0.2, 14.5, 8.8, 0.08, POOL)
    m.light(10.5, -22.5, POD_H + 1.5, 9.5, "5fd8ef")
    for tx, ty in ((-6.0, -28.0), (24.0, -28.0), (24.0, -14.0), (-6.0, -15.0)):
        m.box(tx, ty, POD_H, 3.8, 3.8, 0.45, ROSE_DARK, top=GREEN)
        m.tree(tx, ty, POD_H + 0.45, 4.8, "palm")


def west_annex_wing(m):
    # Attached 8-story dark-bronze western annex wing along Hermenegildo Galeana:
    # X=[-33.0, -14.0] (19.0 m), Y=[-38.2, +11.4] (49.6 m), Z=0..27.0 m (exact 1.5 m LiDAR!)
    wx, wy, ww, wd = -23.5, -13.4, 19.0, 49.6
    m.box(wx, wy, 0.0, ww, wd, WEST_H, BRONZE_WING, top=ROOF_C, bottom=False)
    # Horizontal ribbon windows wrapping West (-X), North (+Y), and South (-Y) faces
    for lv in range(1, 8):
        z = 2.6 + lv * 3.15
        if m.detail or lv % 2 == 1:
            m.box(wx - ww / 2 - 0.06, wy, z, 0.14, wd - 2.4, 1.55, DARK_GLASS, bottom=False)
            m.box(wx, wy + wd / 2 + 0.06, z, ww - 2.4, 0.14, 1.55, DARK_GLASS, bottom=False)
            m.box(wx, wy - wd / 2 - 0.06, z, ww - 2.4, 0.14, 1.55, DARK_GLASS, bottom=False)
        for b in range(5):
            if is_lit(lv, b, 9):
                ry = wy - wd / 2 + 5.5 + b * (wd - 11.0) / 4
                m.box(wx - ww / 2 - 0.12, ry, z + 0.1, 0.08, 4.2, 1.35, ROOM_LIT[b % 2], bottom=False)
    # Rooftop parapet & small mechanical bulkhead
    m.box(wx, wy, WEST_H, ww - 6.0, 14.0, 1.8, BRONZE_TRIM, top=ROOF_C, bottom=False)


def main_hotel_tower(m):
    # Main 12-story Hotel Tower: X=[-14.0, +14.0] (28.0 m), Y=[-8.8, +10.2] (19.0 m)
    # Z=13.0..48.8 m (exact 1.5 m LiDAR roof!) + chamfered teal-glass crown to 53.2 m
    tx, ty, tw, td = 0.0, 0.7, 28.0, 19.0
    z0 = POD_H
    floors = 10
    z_frieze = 44.8
    step = (z_frieze - z0) / floors  # 3.18 m per guestroom floor above podium

    # Core reflective seafoam-teal curtain wall shaft (Z=13.0..48.8 m)
    m.box(tx, ty, z0, tw - 0.4, td - 0.4, MAIN_ROOF - z0, TEAL_GLASS, top=ROOF_C, bottom=False)

    # Signature Broad North (+Y = +10.2, Hidalgo) & South (-Y = -8.8) facades:
    # Deep projecting vertical rose-travertine structural fins dividing tall teal-glass bays (58663-exterior-day-1.jpg!)
    n_bays = 7
    bw = (tw - 3.2) / n_bays
    for s_idx, sy in enumerate((-1, 1)):
        yf = ty + sy * (td / 2)
        # Corner teal-glass chamfered pilasters
        m.box(tx - tw / 2 + 0.8, yf, z0, 1.6, 0.65, z_frieze - z0, TEAL_DEEP, bottom=False)
        m.box(tx + tw / 2 - 0.8, yf, z0, 1.6, 0.65, z_frieze - z0, TEAL_DEEP, bottom=False)
        # Vertical rose-granite structural fins between every bay
        for b in range(n_bays + 1):
            fx = tx - tw / 2 + 1.6 + b * bw
            m.box(fx, yf + sy * 0.28, z0, 0.68, 0.85, z_frieze - z0, ROSE_PALE, bottom=False)
        # Horizontal spandrel mullions & sparse warm guestroom window lights
        for fl in range(floors):
            z = z0 + fl * step
            if m.detail or fl % 2 == 0:
                m.box(tx, yf + sy * 0.04, z, tw - 0.8, 0.18, 0.35, TEAL_DEEP)
            for b in range(n_bays):
                if is_lit(fl, b, s_idx + 1):
                    bx = tx - tw / 2 + 1.6 + (b + 0.5) * bw
                    m.box(bx, yf + sy * 0.06, z + 0.45, bw * 0.65, 0.08, step - 0.85,
                          ROOM_LIT[(fl + b) % 2], bottom=False)

    # Iconic Solid Rose-Travertine East (+X = +14.0, facing Emilio Carranza) & West (-X = -14.0) end walls!
    # Framed by vertical seafoam-teal glass corner bands and topped by a dark charcoal louvered frieze!
    for sx in (-1, 1):
        xf = tx + sx * (tw / 2)
        m.box(xf, ty, z0, 0.65, td - 4.2, z_frieze - z0, ROSE, bottom=False)
        # Dark recessed louvered mechanical frieze right under the teal-glass crown (Z=44.8..48.8 m)
        m.box(xf + sx * 0.04, ty, z_frieze, 0.5, td - 4.2, MAIN_ROOF - z_frieze, LOUVER_DARK, bottom=False)

    # Signature projecting dark charcoal louvered elevator/mechanical core on the East end wall (58663-exterior-day-1.jpg!)
    m.box(tx + tw / 2 + 0.75, ty - 2.2, 24.5, 1.8, 5.4, 24.3, LOUVER_DARK, top=LOUVER_DARK, bottom=True)

    # Signature Chamfered Seafoam-Teal Glass Crown & Pent-roof (Z=44.8..53.2 m, 58663-exterior-day-1.jpg!)
    ring_cb = [(tx - tw / 2 - 0.1, ty - td / 2 - 0.1), (tx + tw / 2 + 0.1, ty - td / 2 - 0.1),
               (tx + tw / 2 + 0.1, ty + td / 2 + 0.1), (tx - tw / 2 - 0.1, ty + td / 2 + 0.1)]
    ring_ct = [(tx - tw / 2 + 1.8, ty - td / 2 + 1.8), (tx + tw / 2 - 1.8, ty - td / 2 + 1.8),
               (tx + tw / 2 - 1.8, ty + td / 2 - 1.8), (tx - tw / 2 + 1.8, ty + td / 2 - 1.8)]
    m.prism(ring_cb, MAIN_ROOF, CROWN_TOP, TEAL_GLASS, cap=ROOF_C, roof=ring_ct)
    # Recessed rooftop mechanical penthouse & subtle teal-warm architectural crown lighting
    m.box(tx, ty, MAIN_ROOF, 14.0, 9.0, 3.6, LOUVER_DARK, top=ROOF_C, bottom=False)
    m.light(tx, ty, CROWN_TOP + 0.6, 10.0, "c8efe8")


def build(m):
    podium_and_portico(m)
    west_annex_wing(m)
    main_hotel_tower(m)
