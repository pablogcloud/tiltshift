"""Torre Cítica · Miró Rivera Architects & IAARQ, Monterrey, Nuevo León."""
from art import glass, metal, pavers, silvered, turf, warm, water


PLACE = dict(
    name='Torre Cítica',
    at=[-100.334267, 25.66984],
    angle=-13.0,
    group='building',
    view=[2.0, -6.0, 44.0, 17.7, 58, 222],
    detail=125,
    replace=[[[-28.2, -20.5], [-2.0, -20.5], [-2.0, -58.8], [27.3, -58.8],
              [27.3, 17.8], [-28.2, 17.8]]],
    lot={'ground': [[-29.2, -21.5], [-3.0, -21.5], [-3.0, -59.6], [27.5, -59.6],
                    [27.5, 18.6], [-29.2, 18.6]],
         'surface': 'plaza'},
    anchor=[0.0, 0.0, 94.0],
)


# Palette from Miró Rivera Architects photography (01_Citica, 05_Citica, 06_Citica):
# silvery-white aluminum tube trellis, royal/cobalt blue retail fascia,
# warm slatted timber soffit, crisp pale concrete & teal-blue ribbon glazing.
WHITE = "e6e8ea"
CONCRETE = "cfd2d5"
ROOF_C = "9ca0a4"
TRELLIS = metal("d5dade")
STEEL_W = metal("e0e3e6")
BLUE_FASCIA = metal("1549c2")
TIMBER = "a57548"
DARK_INT = "252a30"
GLASS_OFF = silvered("487380")
GLASS_RES = glass("243844")
PAVE = pavers("bcb9b2")
GREEN = turf("4d7247")
POOL = water("35a6c2")
LIT_OFF = (warm("4f6a74"), warm("5f7a84"))
LIT_RES = (warm("4b5e68"), warm("5e6f76"))
SHOP_LIT = warm("827158")

POD_H = 25.5
OFF_H = 57.5
RES_TOP = 91.5


def is_lit(fl, bay, salt):
    return (fl * 11 + bay * 7 + salt * 13 + fl * bay * 3) % 23 < 5


def retail_and_trellis_podium(m):
    # Ground + 2nd-floor recessed retail base under main tower (X=[-27.5, +24.5], Y=[-19.0, +15.0], Z=0..7.2 m)
    # and southern parking wing (X=[+0.5, +24.5], Y=[-58.0, -19.0], Z=0..7.2 m)
    m.box(-1.5, -2.0, 0.0, 51.0, 33.0, 7.2, GLASS_RES, top=TIMBER, bottom=False)
    m.box(12.5, -38.5, 0.0, 23.0, 39.0, 7.2, GLASS_RES, top=TIMBER, bottom=False)

    # Signature royal/cobalt blue metal fascia wrapping the retail base (05_Citica.jpg!)
    m.box(-1.5, 14.8, 3.8, 51.6, 0.4, 1.35, BLUE_FASCIA)
    m.box(24.3, -21.5, 3.8, 0.4, 73.0, 1.35, BLUE_FASCIA)
    m.box(-1.5, 14.8, 6.4, 51.6, 0.4, 0.85, BLUE_FASCIA)
    m.box(24.3, -21.5, 6.4, 0.4, 73.0, 0.85, BLUE_FASCIA)

    # Warm retail storefront bays along Hidalgo (+Y) and Venustiano Carranza (+X)
    for rx in (-18.0, -4.0, 10.0):
        m.box(rx, 14.65, 0.3, 8.5, 0.14, 3.3, SHOP_LIT, bottom=False)
    for ry in (-8.0, -24.0, -42.0):
        m.box(24.15, ry, 0.3, 0.14, 9.5, 3.3, SHOP_LIT, bottom=False)

    # Monumental wide concrete corner staircase at NE corner (05_Citica.jpg!)
    for st in range(6):
        sh = 0.62
        m.box(19.5, 16.4 - st * 0.48, st * sh, 7.2, 0.52, sh, CONCRETE)
    m.box(15.6, 15.2, 0.0, 0.6, 3.4, 3.9, BLUE_FASCIA)
    m.box(23.4, 15.2, 0.0, 0.6, 3.4, 3.9, BLUE_FASCIA)

    # Warm timber-clad overhanging ceiling soffit under the trellis (06_Citica.jpg!)
    m.box(0.0, -1.0, 7.1, 55.2, 36.8, 0.35, TIMBER)
    m.box(13.2, -38.5, 7.1, 27.6, 39.6, 0.35, TIMBER)
    m.light(23.5, 16.0, 5.4, 12.0, "ffd896")
    m.light(8.0, 15.8, 5.4, 10.5, "ffd896")
    m.light(25.5, -6.0, 5.4, 11.0, "ffd896")
    m.light(25.5, -34.0, 5.4, 10.5, "ffd896")

    # Signature white V-shaped diagonal structural steel tree-columns around NE & East perimeter!
    v_cols = [
        (-22.0, 17.2, True), (-11.0, 17.2, True), (0.0, 17.2, True),
        (11.0, 17.2, True), (22.5, 17.2, True),
        (26.6, 10.0, False), (26.6, -2.0, False), (26.6, -14.0, False),
        (26.6, -26.0, False), (26.6, -38.0, False), (26.6, -50.0, False),
    ]
    for vx, vy, along_x in v_cols:
        if along_x:
            m.beam((vx, vy, 0.0), (vx - 1.3, vy, 7.4), 0.24, STEEL_W, n=5)
            m.beam((vx, vy, 0.0), (vx + 1.3, vy, 7.4), 0.24, STEEL_W, n=5)
        else:
            m.beam((vx, vy, 0.0), (vx, vy - 1.3, 7.4), 0.24, STEEL_W, n=5)
            m.beam((vx, vy, 0.0), (vx, vy + 1.3, 7.4), 0.24, STEEL_W, n=5)

    # 6-level parking podium core (Z=7.2..25.5 m): dark recessed interior behind silvery-white trellis!
    m.box(-0.5, -1.5, 7.2, 53.0, 34.4, POD_H - 7.2, DARK_INT, top=PAVE, bottom=False)
    m.box(13.2, -38.5, 7.2, 25.6, 39.6, POD_H - 7.2, DARK_INT, top=PAVE, bottom=False)

    # Iconic translucent silvery-white aluminum-tube trellis wrapping the 6-level parking podium!
    # Built as crisp luminous metal screen planes + vertical louver ribs + staggered hanging fringe!
    # Main tower podium wrap + chamfered NE corner (01_Citica.jpg!)
    trellis_ring = [
        (-27.8, -19.5), (-0.5, -19.5), (-0.5, -58.5), (27.2, -58.5),
        (27.2, 13.8), (23.6, 17.4), (-27.8, 17.4),
    ]
    m.sides(trellis_ring, 7.3, trellis_ring, POD_H, TRELLIS)
    # Top cornice band & dark interior parking shadow slits
    m.edge(trellis_ring, POD_H, 0.28, WHITE, n=4)
    if m.detail:
        # Crisp vertical aluminum-tube lattice ribs & signature staggered fringe along North & East faces!
        for i in range(28):
            rx = -26.8 + i * 1.85
            drop = 1.6 if (i * 7) % 3 == 0 else (0.9 if i % 2 == 0 else 2.2)
            m.wire((rx, 17.52, 7.3 - drop), (rx, 17.52, POD_H), 0.08, WHITE)
        for j in range(38):
            ry = 13.0 - j * 1.90
            drop = 1.8 if (j * 5) % 3 == 0 else (1.0 if j % 2 == 0 else 2.3)
            m.wire((27.32, ry, 7.3 - drop), (27.32, ry, POD_H), 0.08, WHITE)
        # Diagonal steel cross-bracing visible at the open NE chamfered corner (01_Citica.jpg!)
        for k in range(3):
            z_a = 7.5 + k * 5.8
            m.beam((27.2, 13.8, z_a), (23.6, 17.4, z_a + 5.6), 0.14, STEEL_W, n=4)
            m.beam((23.6, 17.4, z_a), (27.2, 13.8, z_a + 5.6), 0.14, STEEL_W, n=4)

    # Southern parking deck roof parapet & penthouse ramp screen (01_Citica.jpg left side!)
    m.box(13.2, -38.5, POD_H, 24.4, 38.0, 1.3, WHITE, top=ROOF_C, bottom=False)
    m.box(13.2, -46.0, POD_H + 1.3, 18.0, 22.0, 2.2, CONCRETE, top=ROOF_C, bottom=False)
    # Recessed shadow-gap amenity deck between parking podium (25.5 m) and office volume (27.6 m)
    m.box(-0.5, 0.0, POD_H, 48.0, 25.0, 2.2, DARK_INT, bottom=False)


def office_middle_volume(m):
    # 8-level Office Volume: X=[-25.8, +25.4] (51.2 m), Y=[-13.5, +13.5] (27.0 m), Z=27.7..57.5 m
    ox, oy, ow, od = -0.2, 0.0, 51.2, 27.0
    z0 = 27.7
    floors = 8
    step = (OFF_H - z0) / floors  # 3.725 m

    # Core reflective teal-blue ribbon-glazed box
    m.box(ox, oy, z0, ow - 0.6, od - 0.6, OFF_H - z0, GLASS_OFF, top=PAVE, bottom=True)

    # Broad North (+Y = +13.5) and South (-Y = -13.5) facades:
    # Crisp horizontal white/pale-concrete spandrel ribbons alternating with panoramic strip windows!
    for fl in range(floors + 1):
        z = z0 + fl * step
        h_band = 1.45 if fl == floors else 1.15
        m.box(ox, oy + od / 2, z - 0.5, ow, 0.45, h_band, WHITE)
        m.box(ox, oy - od / 2, z - 0.5, ow, 0.45, h_band, WHITE)
        if fl < floors:
            for b in range(7):
                bx = ox - ow / 2 + 4.0 + b * (ow - 8.0) / 6
                if is_lit(fl, b, 1):
                    m.box(bx, oy + od / 2 - 0.14, z + 0.65, 5.2, 0.08, step - 1.35, LIT_OFF[b % 2], bottom=False)
                if is_lit(fl, b, 2):
                    m.box(bx, oy - od / 2 + 0.14, z + 0.65, 5.2, 0.08, step - 1.35, LIT_OFF[(fl + b) % 2], bottom=False)

    # Signature curved-corner vertical white aluminum louver screens wrapping East (+X) and West (-X) ends!
    # Notice in 01_Citica.jpg: the vertical fin screen rises slightly above the office parapet on the east!
    for sx in (-1, 1):
        xf = ox + sx * (ow / 2)
        m.box(xf, oy, z0, 0.75, od + 0.2, OFF_H - z0 + 1.8, WHITE, bottom=False)
        if m.detail:
            for k in range(13):
                ry = oy - od / 2 + 0.8 + k * (od - 1.6) / 12
                m.box(xf + sx * 0.42, ry, z0, 0.34, 0.28, OFF_H - z0 + 1.8, STEEL_W, bottom=False)

    # Rooftop amenity terrace & turquoise pool on top of the office roof (Z=57.5 m, east terrace!)
    m.box(19.5, 0.0, OFF_H, 9.5, 22.0, 0.22, PAVE)
    m.box(19.8, 2.0, OFF_H + 0.22, 5.2, 13.5, 0.08, POOL)
    m.light(19.8, 2.0, OFF_H + 1.4, 8.0, "5fd8ef")
    m.box(19.8, -8.5, OFF_H, 5.6, 5.0, 0.35, CONCRETE, top=GREEN)
    m.tree(19.5, -8.5, OFF_H + 0.35, 4.6, "live oak")


def residential_upper_tower(m):
    # Upper 9-level Residential Slab (set back west & slightly narrower):
    # X=[-23.5, +14.5] (38.0 m), Y=[-10.5, +10.5] (21.0 m), Z=57.5..91.5 m + crown to 94.0 m
    rx, ry, rw, rd = -4.5, 0.0, 38.0, 21.0
    z0 = OFF_H
    floors = 9
    step = (RES_TOP - z0) / floors  # 3.78 m

    # Dark recessed residential glass core
    m.box(rx, ry, z0, rw - 0.5, rd - 0.5, RES_TOP - z0, GLASS_RES, top=ROOF_C, bottom=False)

    # Broad North (+Y) and South (-Y) facades: crisp pale concrete structural grid with recessed balconies!
    bays = 8
    bw = (rw - 4.0) / bays
    for s_idx, sy in enumerate((-1, 1)):
        yf = ry + sy * (rd / 2)
        m.box(rx - rw / 2 + 1.0, yf, z0, 2.0, 0.6, RES_TOP - z0 + 1.5, WHITE, bottom=False)
        m.box(rx + rw / 2 - 1.0, yf, z0, 2.0, 0.6, RES_TOP - z0 + 1.5, WHITE, bottom=False)
        for fl in range(floors + 1):
            z = z0 + fl * step
            m.box(rx, yf, z - 0.18, rw + 0.15, 0.62, 0.55 if fl < floors else 1.6, WHITE)
        for b in range(bays):
            bx = rx - rw / 2 + 2.0 + (b + 0.5) * bw
            if m.detail:
                m.box(bx - bw / 2, yf, z0, 0.36, 0.45, RES_TOP - z0, CONCRETE, bottom=False)
            for fl in range(floors):
                if is_lit(fl, b, s_idx + 5):
                    z = z0 + fl * step
                    m.box(bx, yf - sy * 0.14, z + 0.4, bw * 0.62, 0.08, step - 0.9, LIT_RES[(fl + b) % 2], bottom=False)

    # East (+X = +14.5) and West (-X = -23.5) end walls: pale concrete with vertical louver blade!
    for sx in (-1, 1):
        xf = rx + sx * (rw / 2)
        m.box(xf, ry, z0, 0.65, rd + 0.1, RES_TOP - z0 + 1.6, WHITE, bottom=False)
        m.box(xf + sx * 0.35, ry, z0, 0.4, 8.2, RES_TOP - z0 + 2.5, STEEL_W, bottom=False)

    # Rooftop mechanical penthouse & perimeter parapet crown (Z=91.5..94.0 m)
    m.box(rx, ry, RES_TOP, rw - 6.0, rd - 6.0, 2.5, CONCRETE, top=ROOF_C, bottom=False)
    m.light(rx, ry, RES_TOP + 1.6, 9.0, "e0eeff")


def build(m):
    retail_and_trellis_podium(m)
    office_middle_volume(m)
    residential_upper_tower(m)
