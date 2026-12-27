"""El Semillero Purísima · Pladis, Centro, Monterrey, Nuevo León."""
from art import glass, glow, metal, pavers, silvered, turf, warm, water


PLACE = dict(
    name='El Semillero Purísima',
    at=[-100.32511865, 25.6706414],
    angle=-9.0,
    group='building',
    view=[-6.0, -4.0, 50.0, 18.0, 58, 42],
    detail=115,
    replace=[[[-32.5, -28.0], [-12.6, -28.0], [-12.6, -19.6], [14.0, -19.6],
              [14.0, 18.6], [-13.0, 18.6], [-13.0, 15.5], [-32.5, 15.5]]],
    lot={'ground': [[-34.2, -29.6], [-11.0, -29.6], [-11.0, -21.2], [15.6, -21.2],
                    [15.6, 20.2], [-14.4, 20.2], [-14.4, 17.2], [-34.2, 17.2]],
         'surface': 'plaza'},
    anchor=[0.5, -0.4, 110.0],
)


# Palette: board-formed raw architectural concrete, crisp white upper frame,
# distinctive sage-green masonry infill, warm slatted timber/terracotta louver screens.
CONCRETE, PALE, WHITE = "b7b3aa", "d1cec7", "e5e3dc"
ROOF_C, DARK, SHADOW = "8e8c85", "2c3034", "4a4d50"
SAGE, SAGE_DARK = "8e9f80", "7a8c6d"
TIMBER, WOOD_DECK = "7c563b", "6b4c36"
GLAZING = glass("1b2b36")
RAIL = silvered("4d606c")
STEEL = metal("45494e")
PAVE = pavers("bfb9b0")
GREEN = turf("4d6e47")
POOL = water("3599b2")
OCCUPIED = (warm("425460"), warm("53656e"))
LOBBY_RED = glow("c83e48")
BOLLARD = warm("cbb794")

# Main tower: X in [-12.6, +13.6] (26.2 m E-W), Y in [-19.0, +18.2] (37.2 m N-S)
TX, TY, TW, TD = 0.5, -0.4, 26.2, 37.2
POD_H = 17.5
STEP = 3.10
UPPER_FL = 28
MAIN_TOP = POD_H + UPPER_FL * STEP  # 104.3 m -> rooftop pergola & penthouse to 110.0 m


def is_lit(fl, bay, side):
    return (fl * 13 + bay * 7 + side * 11 + fl * bay * 5) % 29 < 5


def western_podium_and_pool(m):
    # Western & southwestern parking + retail podium (X=[-32.2, -12.6], Y=[-27.8, +15.2], Z=0..17.5 m)
    px, py, pw, pd = -22.4, -6.3, 19.6, 43.0
    m.box(px, py, 0, pw, pd, POD_H, CONCRETE, top=PAVE, bottom=False)
    # Dark ventilated parking horizontal bands on west & north podium facades, retail glazing south.
    for lv in range(5):
        z = 0.4 + lv * 3.35
        if lv == 0:
            # Ground-floor commercial glazing along south frontage (-Y)
            m.box(px, py - pd / 2 - 0.06, 0.2, pw - 1.6, 0.14, 3.8, GLAZING, bottom=False)
            m.box(px - 3.5, py - pd / 2 - 0.1, 0.4, 7.2, 0.12, 3.2, OCCUPIED[0], bottom=False)
            m.light(px - 3.5, py - pd / 2 - 1.8, 2.8, 8.0, "ffc97e")
        else:
            # Ventilated slatted openings on parking levels
            m.box(px - pw / 2 - 0.06, py, z + 0.6, 0.14, pd - 2.4, 1.9, DARK, bottom=False)
            m.box(px, py + pd / 2 + 0.06, z + 0.6, pw - 2.4, 0.14, 1.9, DARK, bottom=False)
            if m.detail:
                m.box(px - pw / 2 - 0.12, py, z, 0.22, pd - 0.6, 0.28, PALE)
    # Steel-framed podium terrace parapet (visible in semillero-pur3.png)
    m.box(px - pw / 2 + 0.2, py, POD_H, 0.4, pd, 1.25, STEEL)
    m.box(px, py - pd / 2 + 0.2, POD_H, pw, 0.4, 1.25, STEEL)
    m.box(px, py + pd / 2 - 0.2, POD_H, pw, 0.4, 1.25, STEEL)

    # Elevated Amenity Pool Deck on podium roof (semilleropur4.png & semillero-pur3.png)!
    # Turquoise pool on the northern half, landscaped lawn & illuminated bollard walk along east/south.
    m.box(-23.0, 2.5, POD_H, 12.6, 18.8, 0.16, WOOD_DECK)
    m.box(-23.0, 2.5, POD_H + 0.16, 7.8, 14.5, 0.08, POOL)
    m.light(-23.0, 2.5, POD_H + 1.2, 8.0, "65d4ea")
    # Landscaped green planter strips & trees
    m.box(-15.2, -10.0, POD_H, 3.6, 26.0, 0.42, CONCRETE, top=GREEN)
    m.box(-24.0, -16.5, POD_H, 11.0, 14.0, 0.32, GREEN)
    for tx, ty, th in ((-15.5, -16.0, 5.2), (-15.5, -4.0, 5.6), (-15.5, 8.5, 4.8), (-25.5, -18.0, 5.4)):
        m.tree(tx, ty, POD_H + 0.35, th, "live oak")
    # Warm vertical bollard walkway lamps along pool terrace (semillero-pur3.png)
    if m.detail:
        for j in range(5):
            by = -18.0 + j * 7.2
            m.box(-17.8, by, POD_H, 0.22, 0.22, 2.2, STEEL)
            m.box(-17.8, by, POD_H + 0.9, 0.24, 0.24, 1.15, BOLLARD)
    m.light(-17.5, -10.0, POD_H + 2.0, 9.0, "ffd798")
    m.light(-17.5, 4.0, POD_H + 2.0, 8.5, "ffd798")

    # Iconic warm red-glowing double-height lobby doorway opening onto the pool deck (semillero-pur3.png)!
    m.box(TX - TW / 2 - 0.12, -10.5, POD_H + 0.1, 0.24, 4.4, 5.8, LOBBY_RED, bottom=False)
    m.light(TX - TW / 2 - 1.2, -10.5, POD_H + 3.0, 6.5, "ff6870")


def main_tower(m):
    # Base 5 levels of tower (Z=0..17.5 m): retail south, ventilated parking north.
    m.box(TX, TY, 0, TW, TD, POD_H, CONCRETE, bottom=False)
    # South street commercial frontage & warm lobby
    m.box(TX + 1.5, TY - TD / 2 - 0.08, 0.2, TW - 4.0, 0.16, 4.4, GLAZING, bottom=False)
    m.box(TX + 2.0, TY - TD / 2 - 0.12, 0.4, 9.5, 0.12, 3.6, OCCUPIED[1], bottom=False)
    m.light(TX + 2.0, TY - TD / 2 - 2.0, 3.2, 9.0, "ffc980")
    # Ventilated parking apertures on lower east & north walls
    for lv in range(1, 5):
        z = 0.8 + lv * 3.35
        m.box(TX + TW / 2 + 0.06, TY, z + 0.5, 0.12, TD - 3.6, 1.9, DARK, bottom=False)
        m.box(TX, TY + TD / 2 + 0.06, z + 0.5, TW - 3.6, 0.12, 1.9, DARK, bottom=False)

    # Upper 28 residential floors (Z=17.5..104.3 m): dark glass core wrapped in raw concrete & sage panels.
    m.box(TX, TY, POD_H, TW - 0.4, TD - 0.4, MAIN_TOP - POD_H, GLAZING, top=ROOF_C, bottom=False)

    # Broad West (-X = -12.6) and East (+X = +13.6) facades:
    # Raw concrete horizontal slab ribbons + sage-green inset vertical bays + warm timber louver strips!
    bays_y = 7
    by_w = (TD - 5.2) / bays_y
    y_start = TY - TD / 2 + 2.6

    for s_idx, sx in enumerate((-1, 1)):
        xf = TX + sx * (TW / 2)
        # Solid vertical raw-concrete corner spine piers
        m.box(xf, TY - TD / 2 + 1.4, POD_H, 0.55, 2.8, MAIN_TOP - POD_H, CONCRETE, bottom=False)
        m.box(xf, TY + TD / 2 - 1.4, POD_H, 0.55, 2.8, MAIN_TOP - POD_H, CONCRETE, bottom=False)

        # Horizontal exposed concrete slab ribbons (every 2 floors in far LOD, every floor in near).
        for fl in range(UPPER_FL + 1):
            z = POD_H + fl * STEP
            if m.detail or fl % 2 == 0 or fl == UPPER_FL:
                m.box(xf, TY, z - 0.14, 0.65, TD + 0.2, 0.30, PALE if fl % 4 == 0 else CONCRETE)

        # Vertical architectural bands: alternating sage-green masonry panels, recessed balcony glass, and timber louvers!
        for b in range(bays_y):
            cy = y_start + (b + 0.5) * by_w
            # Sage green vertical wall panels on alternating bays (Hero-detalle-de-proyecto-9-1.png!)
            if b in (0, 2, 4, 6):
                m.box(xf + sx * 0.04, cy - by_w * 0.22, POD_H, 0.28, by_w * 0.46, MAIN_TOP - POD_H,
                      SAGE if (b + s_idx) % 2 == 0 else SAGE_DARK, bottom=False)
            # Slatted warm timber AC-screen louver strips beside recessed windows
            if b in (1, 3, 5):
                m.box(xf + sx * 0.08, cy + by_w * 0.24, POD_H, 0.26, by_w * 0.28, MAIN_TOP - POD_H,
                      TIMBER, bottom=False)
            # Sparse warm apartment lights (identical in near & far LOD)
            for fl in range(UPPER_FL):
                z = POD_H + fl * STEP
                if is_lit(fl, b, s_idx):
                    m.box(xf + sx * 0.14, cy, z + 0.3, 0.1, by_w * 0.42, STEP - 0.65,
                          OCCUPIED[(fl + b) % 2], bottom=False)
                if m.detail and b in (1, 3, 5) and fl % 2 == 0:
                    m.box(xf + sx * 0.28, cy - by_w * 0.1, z + 0.18, 0.08, by_w * 0.45, 0.98, RAIL)

    # Signature cantilevered concrete balconies jutting out over the pool deck (semilleropur4.png!)
    for z_bal in (POD_H + 3.1, POD_H + 9.3, POD_H + 15.5):
        m.box(TX - TW / 2 - 1.15, TY - 6.0, z_bal, 2.3, 6.2, 0.32, CONCRETE)
        m.box(TX - TW / 2 - 2.22, TY - 6.0, z_bal + 0.32, 0.1, 6.1, 1.02, RAIL)

    # Narrow South (-Y = -19.0, iconic facade in semillero-pur1.png!) & North (+Y = +18.2) facades:
    # South left/west side (X=[-12.6, -4.4]): SOLID raw-concrete spine wall with narrow vertical window slits
    # and framed pale-white vertical rectangle on upper 12 floors!
    sy_s = TY - TD / 2
    m.box(-8.5, sy_s, POD_H, 8.2, 0.65, MAIN_TOP - POD_H, CONCRETE, bottom=False)
    # Framed bright white vertical recessed panel on upper portion of spine wall (semillero-pur1.png!)
    m.box(-8.5, sy_s - 0.35, MAIN_TOP - 39.0, 6.2, 0.18, 36.5, WHITE, bottom=False)
    m.box(-8.5, sy_s - 0.42, MAIN_TOP - 39.0, 6.6, 0.12, 0.55, PALE)
    m.box(-8.5, sy_s - 0.42, MAIN_TOP - 2.8, 6.6, 0.12, 0.55, PALE)
    if m.detail:
        for z_slit in range(int(POD_H) + 2, int(MAIN_TOP) - 3, 6):
            m.box(-11.2, sy_s - 0.36, z_slit, 0.55, 0.1, 2.4, GLAZING, bottom=False)

    # South right/east half (X=[-4.4, +13.6]): deeply recessed white-framed apartment bays
    # topped by the ICONIC PROJECTING 6-FLOOR WHITE PICTURE FRAME (Z=85.7..104.3 m)!
    frame_z0 = MAIN_TOP - 6 * STEP  # 85.7 m
    # Lower 22 floors of south-east half: crisp white vertical piers + horizontal slab bars
    for px in (-4.4, 0.1, 4.6, 9.1, 13.4):
        m.box(px, sy_s - 0.18, POD_H, 0.72, 0.85, frame_z0 - POD_H, WHITE, bottom=False)
    for fl in range(UPPER_FL - 6):
        z = POD_H + fl * STEP
        if m.detail or fl % 2 == 0:
            m.box(4.5, sy_s - 0.15, z - 0.14, 18.2, 0.7, 0.32, WHITE)
        for b in range(4):
            bx = -2.15 + b * 4.5
            if is_lit(fl, b, 2):
                m.box(bx, sy_s - 0.12, z + 0.3, 3.2, 0.1, STEP - 0.65, OCCUPIED[(fl + b) % 2], bottom=False)

    # ICONIC 6-STOREY PROJECTING WHITE PICTURE-FRAME BOX on upper south-east corner!
    # Recessed sage-green wall + timber louvers inside, bold white outer frame jutting ~1.0 m south!
    m.box(4.6, sy_s - 0.1, frame_z0, 18.0, 0.35, 6 * STEP, SAGE, bottom=False)
    # Bold projecting white picture frame perimeter (bottom, top, left, right)
    m.box(4.6, sy_s - 0.55, frame_z0 - 0.35, 18.6, 1.25, 0.85, WHITE)
    m.box(4.6, sy_s - 0.55, MAIN_TOP - 0.3, 18.6, 1.25, 0.85, WHITE)
    m.box(-4.35, sy_s - 0.55, frame_z0, 0.95, 1.25, 6 * STEP, WHITE, bottom=False)
    m.box(13.5, sy_s - 0.55, frame_z0, 0.95, 1.25, 6 * STEP, WHITE, bottom=False)
    # Recessed dark balcony bands, timber louver columns & lit suites inside the upper white frame
    for fl_u in range(6):
        z = frame_z0 + fl_u * STEP
        m.box(4.6, sy_s - 0.48, z, 17.0, 0.85, 0.25, PALE)
        m.box(4.6, sy_s - 0.85, z + 0.25, 16.8, 0.1, 0.95, RAIL)
        for b in range(4):
            bx = -2.15 + b * 4.5
            if is_lit(UPPER_FL - 6 + fl_u, b, 2):
                m.box(bx, sy_s - 0.28, z + 0.35, 2.8, 0.1, STEP - 0.7, OCCUPIED[fl_u % 2], bottom=False)
            elif m.detail:
                m.box(bx + 1.2, sy_s - 0.26, z + 0.2, 0.95, 0.14, STEP - 0.3, TIMBER, bottom=False)

    # North facade (+Y = +18.2): exposed concrete frame, sage bays, vertical piers & sparse warm windows.
    sy_n = TY + TD / 2
    for fl in range(0, UPPER_FL + 1, 1 if m.detail else 2):
        z = POD_H + fl * STEP
        m.box(TX, sy_n, z - 0.14, TW + 0.2, 0.6, 0.3, CONCRETE)
    for b in range(5):
        bx = TX - TW / 2 + 2.6 + b * 5.2
        if b in (1, 3):
            m.box(bx, sy_n + 0.05, POD_H, 2.6, 0.24, MAIN_TOP - POD_H, SAGE_DARK, bottom=False)
        for fl in range(UPPER_FL):
            if is_lit(fl, b, 3):
                m.box(bx, sy_n + 0.14, POD_H + fl * STEP + 0.3, 2.8, 0.1, STEP - 0.65,
                      OCCUPIED[(fl + b) % 2], bottom=False)

    # Stepped Rooftop Amenity Terrace, Pitched Metal Canopy, Penthouse & Trees (104.3..110.0 m)!
    m.box(TX, TY, MAIN_TOP, TW - 0.2, TD - 0.2, 0.4, PAVE)
    # Recessed rooftop concrete service/lounge volume + perimeter glass guardrails
    m.box(TX, TY + 4.5, MAIN_TOP + 0.4, TW - 3.6, 22.0, 3.0, CONCRETE, top=ROOF_C)
    # Pitched dark-grey metal canopy/pergola over rooftop terrace (semillero-pur1.png!)
    m.box(TX, TY + 4.5, MAIN_TOP + 3.4, 13.5, 16.0, 0.65, DARK, top=STEEL)
    m.box(TX, TY + 4.5, MAIN_TOP + 4.05, 9.5, 14.5, 0.55, STEEL)
    # Tall mechanical elevator bulkhead to 110.0 m
    m.box(TX + 1.0, TY + 10.5, MAIN_TOP + 3.4, 7.2, 7.6, 2.2, CONCRETE, top=ROOF_C)
    # Glass rooftop terrace railings along southern/eastern rim + rooftop trees!
    m.box(TX, TY - TD / 2 + 0.5, MAIN_TOP + 0.4, TW - 1.2, 0.12, 1.2, RAIL)
    m.box(TX - TW / 2 + 0.5, TY - 8.0, MAIN_TOP + 0.4, 0.12, 20.0, 1.2, RAIL)
    for tx, ty in ((-6.5, -15.0), (2.5, -15.5), (10.2, -14.5), (-9.0, -5.0)):
        m.tree(tx, ty, MAIN_TOP + 0.4, 4.4, "live oak")
    m.light(TX, TY - 10.0, MAIN_TOP + 2.2, 9.0, "ffd89b")


def build(m):
    western_podium_and_pool(m)
    main_tower(m)
