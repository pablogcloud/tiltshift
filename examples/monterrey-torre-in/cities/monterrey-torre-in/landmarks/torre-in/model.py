"""Torre IN · NEST, Santa María, Monterrey, Nuevo León."""
from art import glass, glow, metal, pavers, silvered, turf, warm


PLACE = dict(
    name='Torre IN',
    at=[-100.3793314, 25.67059778],
    angle=8.5,
    group='building',
    view=[2.0, -4.0, 52.0, 18.0, 58, 35],
    detail=115,
    replace=[[[-23.6, -13.5], [27.6, -13.5], [27.6, 7.2], [17.0, 7.2], [17.0, 11.4], [-23.6, 11.4]]],
    lot={'ground': [[-24.4, -14.5], [28.4, -14.5], [28.4, 8.0], [17.8, 8.0], [17.8, 12.2], [-24.4, 12.2]],
         'surface': 'plaza'},
    anchor=[-3.0, -1.5, 110.0],
)


# Palette: crisp off-white horizontal balcony slabs, slate/charcoal recessed mullions &
# west end-wall core, unmistakable crimson-red vertical edge stripes & crown accents.
WHITE, STONE, ROOF = "dedad2", "c3bfb7", "8d8a84"
CHARCOAL, DARK, SHADOW = "3a3e44", "24282e", "4b5058"
CRIMSON, CRIMSON_GLOW = "c62229", glow("df2b32")
GLAZING = glass("1e303e")
BALC_RAIL = silvered("4b5e6b")
MULLION = metal("505760")
PAVE, WOOD = pavers("c2bdb4"), "6f523a"
GREEN = turf("4d6d47")
OCCUPIED = (warm("425562"), warm("546670"))
LOBBY = warm("8e7758")

BASE_H = 12.6
STEP = 3.55
# West/main tier: 27 residential floors above podium -> 108.45 m + parapet/crown to 110.0 m
# East stepped wing: 20 residential floors above podium -> 83.6 m (matching 2017 MDS 82.4 m!)
MAIN_FL = 27
EAST_FL = 20
MAIN_TOP = BASE_H + MAIN_FL * STEP  # 108.45 m
EAST_TOP = BASE_H + EAST_FL * STEP  # 83.60 m


def is_lit(fl, bay, side):
    return (fl * 17 + bay * 11 + side * 7 + fl * bay * 3) % 31 < 5


def podium_and_apron(m):
    # Flat landscaped stone plaza apron following the L-shaped 2017 MDS footprint (under 15 cm high).
    m.box(2.0, -3.0, 0, 51.0, 20.4, 0.12, PAVE, bottom=False)
    m.box(-3.0, 9.0, 0, 40.4, 5.0, 0.12, PAVE, bottom=False)

    # Lower 3-level stepped podium base (Z=0..12.6 m) following L-shaped footprint.
    m.box(2.1, -2.0, 0.12, 49.8, 17.6, BASE_H - 0.12, CHARCOAL, top=STONE, bottom=False)
    m.box(-3.0, 8.6, 0.12, 39.2, 4.6, BASE_H - 0.12, CHARCOAL, top=STONE, bottom=False)
    # Recessed double-height south lobby entrance & projecting canopy (1_cuadrado_2.jpg).
    m.box(-1.5, -10.85, 0.12, 24.0, 0.4, 5.2, GLAZING, bottom=False)
    m.box(-1.5, -10.95, 0.4, 15.0, 0.16, 4.4, LOBBY, bottom=False)
    m.box(-1.5, -11.8, 5.2, 26.0, 2.4, 0.45, WHITE)
    m.light(-1.5, -12.2, 3.8, 11.0, "ffd18c")
    m.light(-13.5, -11.5, 3.6, 7.5, "ffc778")

    # Podium upper horizontal slab bands (levels 2 & 3).
    for z in (5.4, 9.0, BASE_H):
        m.box(2.1, -2.0, z - 0.18, 50.4, 18.2, 0.36, WHITE)
        m.box(-3.0, 8.6, z - 0.18, 39.8, 5.0, 0.36, WHITE)
    # Western stepped amenity terrace deck inside lot line (1_slideshow_1.jpg).
    m.box(-20.4, -2.0, 0.12, 5.4, 17.6, 9.0, STONE, top=WOOD, bottom=False)
    m.box(-20.4, -2.0, 9.12, 4.8, 16.4, 0.1, WOOD)
    if m.detail:
        for py in (-7.2, -2.2, 2.8, 6.2):
            m.box(-20.4, py, 9.22, 3.8, 0.24, 2.6, SHADOW)
        m.box(-20.4, -0.5, 11.75, 4.0, 14.0, 0.22, STONE)
        m.box(-20.4, -10.3, 9.12, 4.8, 0.12, 1.05, BALC_RAIL)
        for tx in (-19.5, -13.0, 18.0):
            m.tree(tx, -12.0, 0.12, 4.4, "live oak")
    # Small crimson vertical accent stripe at SW podium corner (matches 1_Principal.jpg).
    m.box(-23.05, -6.2, 0.5, 0.35, 3.4, 8.2, CRIMSON, bottom=False)


def main_and_east_shaft(m):
    # Main tall western/central slab: X=[-22.5, +16.5] (39.0 m), Y=[-9.2, +6.6] (15.8 m)
    # Recessed northern tier (matches 2017 MDS 81 m northern step): X=[-22.5, +16.5], Y=[+6.6, +10.8]
    # Stepped-down eastern tier (matches 2017 MDS 82.4 m): X=[+16.5, +27.3] (10.8 m), Y=[-9.2, +6.6]
    mx, my, mw, md = -3.0, -1.3, 39.0, 15.8
    ex, ey, ew, ed = 21.9, -1.3, 10.8, 15.8
    nx, ny, nw, nd = -3.0, 8.6, 39.0, 4.4

    # Glazed dark cores
    m.box(mx, my, BASE_H, mw - 0.4, md - 0.5, MAIN_TOP - BASE_H, GLAZING, top=ROOF, bottom=False)
    m.box(ex, ey, BASE_H, ew - 0.3, ed - 0.5, EAST_TOP - BASE_H, GLAZING, top=ROOF, bottom=False)
    m.box(nx, ny, BASE_H, nw - 0.4, nd - 0.3, EAST_TOP - BASE_H, GLAZING, top=ROOF, bottom=False)

    # Roof parapets & mechanical enclosures
    m.box(mx, my, MAIN_TOP, mw + 0.1, md + 0.1, 1.55, CHARCOAL, top=ROOF)
    m.box(mx - 4.0, my + 0.5, MAIN_TOP + 1.55, 16.0, 7.2, 1.2, SHADOW, top=ROOF)
    m.box(ex, ey, EAST_TOP, ew + 0.1, ed + 0.1, 1.1, CHARCOAL, top=ROOF)
    # Planted roof terrace on stepped eastern roof (visible in 1_Principal.jpg)
    m.box(ex, ey, EAST_TOP + 0.25, ew - 1.2, ed - 1.4, 0.25, GREEN)
    m.box(nx, ny, EAST_TOP, nw + 0.1, nd + 0.1, 0.9, CHARCOAL, top=ROOF)

    # Signature pale-white horizontal balcony slabs wrapping south (-Y) & north (+Y) faces.
    for fl in range(MAIN_FL + 1):
        z = BASE_H + fl * STEP
        if not m.detail and fl % 2 == 1 and fl not in (EAST_FL, MAIN_FL):
            continue
        if fl <= EAST_FL:
            # Continuous slab spanning both western & eastern wings!
            m.box(2.4, my, z - 0.16, mw + ew + 0.5, md + 0.9, 0.34, WHITE)
            m.box(nx, ny + nd / 2, z - 0.16, nw + 0.3, 0.65, 0.32, WHITE)
        else:
            m.box(mx, my, z - 0.16, mw + 0.5, md + 0.9, 0.34, WHITE)

    # Broad south (-Y) and north (+Y) facades: vertical shear fins, dark glass, balcony rails & warm lights.
    south_y = my - md / 2
    north_y_main = my + md / 2
    north_y_step = ny + nd / 2

    # Subtle dark charcoal vertical accent zone on the eastern half of the south facade (1_Principal.jpg!)
    m.box(10.0, south_y - 0.06, BASE_H, 13.0, 0.12, EAST_TOP - BASE_H, DARK, bottom=False)

    # Main wing bays (X from -22.5 to +16.5 -> 9 bays) + East wing bays (X from +16.5 to +27.3 -> 3 bays)
    total_bays = 12
    x0 = -22.5
    bw = (mw + ew) / total_bays  # 4.15 m

    for fl in range(MAIN_FL):
        z = BASE_H + fl * STEP
        nb = total_bays if fl < EAST_FL else 9
        for b in range(nb):
            bx = x0 + (b + 0.5) * bw
            # South face (-Y) occupied apartments (identical in near & far LOD)
            if is_lit(fl, b, 0):
                m.box(bx, south_y - 0.12, z + 0.32, bw - 0.85, 0.12, STEP - 0.72,
                      OCCUPIED[(fl + b) % 2], bottom=False)
            # North face (+Y) occupied apartments
            ny_f = north_y_step if (fl < EAST_FL and b < 9) else north_y_main
            if is_lit(fl, b, 1):
                m.box(bx, ny_f + 0.12, z + 0.32, bw - 0.85, 0.12, STEP - 0.72,
                      OCCUPIED[(fl + b + 1) % 2], bottom=False)

            if m.detail:
                # Balcony glass balustrades & vertical dark mullions on south face
                if b % 3 != 1 or fl >= EAST_FL:
                    m.box(bx, south_y - 0.38, z + 0.18, bw - 0.25, 0.09, 1.05, BALC_RAIL)
                if b in (0, 3, 6, 9):
                    m.box(x0 + b * bw, south_y - 0.2, z, 0.36, 0.65, STEP, WHITE if b < 6 else CHARCOAL)
                    m.box(x0 + b * bw, ny_f + 0.18, z, 0.34, 0.55, STEP, STONE)

    # Distinct West End-Wall (X = -22.5, visible in 1_cuadrado_2.jpg):
    # Tall pale-white outer frame wrapping a charcoal center strip punctured by paired horizontal slot windows!
    wx = -22.5
    m.box(wx, my, BASE_H, 0.65, md + 0.6, MAIN_TOP - BASE_H + 1.55, WHITE, bottom=False)
    m.box(wx - 0.22, my, BASE_H + 0.6, 0.3, md - 3.6, MAIN_TOP - BASE_H - 0.6, CHARCOAL, bottom=False)
    for fl in range(MAIN_FL):
        z = BASE_H + fl * STEP
        if m.detail or fl % 2 == 0:
            for wy in (my - 3.4, my + 3.4):
                mat = OCCUPIED[fl % 2] if (fl * 7 + (1 if wy > 0 else 0)) % 19 == 2 else GLAZING
                m.box(wx - 0.4, wy, z + 1.15, 0.1, 3.6, 1.1, mat, bottom=False)

    # East End-Wall (X = +27.3 for lower tier, X = +16.5 for upper setback tier):
    # Charcoal cladding framed on the south/outer corner by SIGNATURE CRIMSON-RED VERTICAL BLADES!
    m.box(27.3, ey, BASE_H, 0.55, ed + 0.4, EAST_TOP - BASE_H + 1.1, CHARCOAL, bottom=False)
    m.box(16.5, my, EAST_TOP, 0.55, md + 0.4, MAIN_TOP - EAST_TOP + 1.55, CHARCOAL, bottom=False)

    # Signature crimson-red vertical edge stripes (1_Principal.jpg & 1_cuadrado_2.jpg)!
    # 1. Full-height crimson vertical edge blade at SE outer corner of lower east wing (X=+27.3, Z=12.6..84.6 m)
    m.box(27.42, south_y - 0.25, BASE_H, 0.72, 1.35, EAST_TOP - BASE_H + 1.4, CRIMSON, bottom=False)
    m.box(27.42, my + md / 2 + 0.1, BASE_H, 0.72, 1.1, EAST_TOP - BASE_H + 1.4, CRIMSON, bottom=False)
    # 2. Stepped crimson vertical blade framing the SE edge of the upper tall tier (X=+16.5, Z=83.6..110.0 m)
    m.box(16.65, south_y - 0.25, EAST_TOP, 0.72, 1.35, MAIN_TOP - EAST_TOP + 1.65, CRIMSON, bottom=False)
    # 3. Thin crimson roofline crown accent at top of tall west & east corners (matches 1_cuadrado_2.jpg night!)
    m.box(wx + 0.2, my, MAIN_TOP + 1.55, 0.65, md + 0.5, 0.45, CRIMSON_GLOW)
    m.box(16.65, my, MAIN_TOP + 1.55, 0.65, md + 0.5, 0.45, CRIMSON_GLOW)
    m.box(27.42, ey, EAST_TOP + 1.1, 0.65, ed + 0.4, 0.4, CRIMSON_GLOW)
    m.light(wx, my, MAIN_TOP + 2.2, 6.0, "ff3a40")
    m.light(16.6, my, MAIN_TOP + 2.2, 6.0, "ff3a40")


def build(m):
    podium_and_apron(m)
    main_and_east_shaft(m)
