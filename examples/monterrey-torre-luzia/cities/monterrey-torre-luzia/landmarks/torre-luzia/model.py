"""Torre Luzía · FTA Design Studio, Paseo Santa Lucía, Monterrey, Nuevo León."""
from art import glass, metal, pavers, silvered, turf, warm, water


PLACE = dict(
    name='Torre Luzía',
    at=[-100.298925, 25.672815],
    angle=-5.0,
    group='building',
    view=[2.0, -2.0, 40.0, 17.7, 58, 34],
    detail=125,
    replace=[[[-29.5, -14.2], [37.5, -11.6], [37.5, 22.8], [-29.5, 22.8]]],
    lot={'ground': [[-30.4, -15.2], [38.5, -11.8], [38.5, 23.8], [-30.4, 23.8]],
         'surface': 'plaza'},
    anchor=[2.0, -3.0, 88.0],
)


# Palette from FTA Design Studio completed photographs (IMG_1773, IMG_1769, IMG_1751):
# crisp off-white west concrete, mid-grey transition bays, deep charcoal-slate east half,
# warm champagne-cream balcony soffits, silver perforated-metal parking ribbons.
WHITE = "e4e5e4"
LIGHT_G = "c8cac9"
MID_G = "8f9396"
CHARCOAL = "51565c"
ROOF_C = "8e9194"
CREAM = "dfd5b5"
PERF_METAL = metal("c4c9cd")
GLAZING = glass("20303b")
RAIL = silvered("6d8290")
PAVE = pavers("bbb6ad")
GREEN = turf("4d7247")
POOL = water("32a8c6")
OCCUPIED = (warm("4b5f6a"), warm("5d7078"))
SHOP_LIT = warm("826e54")

POD_H = 21.5
TOP_H = 85.8


def is_lit(fl, bay, salt):
    return (fl * 13 + bay * 7 + salt * 11 + fl * bay * 3) % 25 < 5


def tone_for_x(x_rel):
    # Smooth 3-zone tonal transition from bright white west (-1) -> mid-grey center -> charcoal east (+1)!
    if x_rel < -0.15:
        return WHITE
    if x_rel < 0.35:
        return MID_G
    return CHARCOAL


def riverwalk_podium(m):
    # Six-story podium (Z=0..21.5 m) inside block 1903900011703045.
    # South canal-facing residential/retail volume (X=[-28.5, +36.5], Y=[-12.5..-10.8, +21.8])
    # Built as a clean polygon respecting the tapered Paseo Santa Lucía edge!
    pod_ring = [(-28.4, -13.4), (36.6, -10.8), (36.6, 21.6), (-28.4, 21.6)]
    m.prism(pod_ring, 0.0, POD_H, LIGHT_G, cap=PAVE, bottom=False)

    # Ground-floor dark glazed riverwalk retail & cafes along south promenade (-Y)
    m.quad((-27.2, -13.45, 0.2), (35.4, -10.95, 0.2),
           (35.4, -10.95, 4.0), (-27.2, -13.45, 4.0), GLAZING)
    # Warm glowing riverwalk cafe bays
    for k in range(5):
        t0 = 0.06 + k * 0.19
        t1 = t0 + 0.12
        x0 = -27.2 + t0 * 62.6; y0 = -13.48 + t0 * 2.5
        x1 = -27.2 + t1 * 62.6; y1 = -13.48 + t1 * 2.5
        m.quad((x0, y0, 0.35), (x1, y1, 0.35), (x1, y1, 3.5), (x0, y0, 3.5), SHOP_LIT)
    m.light(-10.0, -14.2, 2.8, 10.5, "ffd18a")
    m.light(18.0, -13.0, 2.8, 10.5, "ffd18a")

    # Canal-facing podium upper 5 residential levels (Z=4.2..21.5 m):
    # White-to-mid-grey concrete facade + recessed dark balcony stacks + warm cream soffits (IMG_1769.jpg!)
    n_bays = 10
    for lv in range(5):
        z = 4.4 + lv * 3.4
        for b in range(n_bays):
            t = (b + 0.5) / n_bays
            bx = -26.8 + t * 61.6
            by = -13.38 + t * 2.48
            # Alternate recessed balcony bays and crisp window ribbons
            if b % 2 == 0:
                m.box(bx, by - 0.12, z + 0.2, 4.8, 0.2, 2.3, GLAZING, angle=0.04, bottom=False)
                m.box(bx, by - 0.22, z + 0.15, 4.9, 0.12, 0.95, RAIL, angle=0.04)
                m.box(bx, by - 0.16, z + 2.65, 5.0, 0.24, 0.35, CREAM, angle=0.04)
            else:
                m.box(bx, by - 0.1, z + 0.65, 4.2, 0.16, 1.5, GLAZING, angle=0.04, bottom=False)
                if is_lit(lv, b, 2):
                    m.box(bx, by - 0.16, z + 0.7, 3.6, 0.08, 1.35, OCCUPIED[lv % 2], angle=0.04, bottom=False)

    # Signature horizontal silver perforated-metal ventilation screen bands on West (-X) & North (+Y) parking sides!
    for lv in range(5):
        z = 4.4 + lv * 3.4
        m.box(-28.48, 4.0, z + 0.3, 0.18, 32.0, 2.35, PERF_METAL, bottom=False)
        m.box(4.1, 21.68, z + 0.3, 62.0, 0.18, 2.35, PERF_METAL, bottom=False)
    # Washington street retail/entrance on north side
    m.box(4.1, 21.7, 0.2, 42.0, 0.16, 3.8, GLAZING, bottom=False)
    m.light(4.0, 22.8, 3.0, 9.5, "ffcf86")

    # Elevated podium amenity terrace on North & West decks (Z=21.5 m): glass parapet, turquoise pool, planters!
    m.box(-28.2, 4.2, POD_H, 0.16, 34.4, 1.25, RAIL)
    m.box(4.1, 21.4, POD_H, 64.6, 0.16, 1.25, RAIL)
    m.box(36.4, 5.4, POD_H, 0.16, 32.0, 1.25, RAIL)
    # North podium terrace amenity pool & green lounge deck
    m.box(3.0, 13.5, POD_H, 22.0, 11.0, 0.18, PAVE)
    m.box(3.0, 13.8, POD_H + 0.18, 14.5, 6.2, 0.08, POOL)
    m.light(3.0, 13.8, POD_H + 1.4, 9.0, "5fd8ef")
    for tx in (-16.0, -9.0, 18.0, 25.0):
        m.box(tx, 14.0, POD_H, 4.6, 4.6, 0.42, LIGHT_G, top=GREEN)
        m.tree(tx, 14.0, POD_H + 0.42, 4.5, "live oak")


def main_slab_tower(m):
    # 20-story sleek E-W residential slab: X=[-24.5, +31.5] (56.0 m), Y=[-10.8, +6.6] (17.4 m)
    # Z=21.5..85.8 m (20 floors × 3.215 m) + parapet & rooftop amenity crown to 88.0 m
    tx, ty, tw, td = 3.5, -2.1, 56.0, 17.4
    z0 = POD_H
    floors = 20
    step = (TOP_H - z0) / floors  # 3.215 m

    # Dark glazed inner core
    m.box(tx, ty, z0, tw - 0.6, td - 0.6, TOP_H - z0, GLAZING, top=ROOF_C, bottom=False)

    # Broad South (-Y = -10.8, Paseo Santa Lucía) and North (+Y = +6.6, Washington) facades:
    # Signature 3-zone tonal split: crisp WHITE west -> MID-GREY center -> CHARCOAL east (IMG_1769.jpg!)
    zones = [
        (-24.5, -5.5, WHITE),
        (-5.5, 13.5, MID_G),
        (13.5, 31.5, CHARCOAL),
    ]
    bays_per_zone = 4
    for s_idx, sy in enumerate((-1, 1)):
        yf = ty + sy * (td / 2)
        for z_idx, (xa, xb, tone) in enumerate(zones):
            zw = xb - xa
            zc = (xa + xb) / 2
            bw = zw / bays_per_zone
            # Solid vertical piers framing each zone & alternating balcony stacks
            m.box(xa + 0.45, yf, z0, 0.9, 0.55, TOP_H - z0 + 1.2, tone, bottom=False)
            m.box(xb - 0.45, yf, z0, 0.9, 0.55, TOP_H - z0 + 1.2, tone, bottom=False)
            # Horizontal spandrel bands in matching zone tone!
            for fl in range(floors + 1):
                z = z0 + fl * step
                if m.detail or fl % 2 == 0 or fl == floors:
                    m.box(zc, yf, z - 0.16, zw, 0.52, 0.95 if fl < floors else 1.6, tone)
            # Alternating recessed vertical balcony columns with champagne-cream accent ledges (IMG_1769.jpg!)
            for b in range(bays_per_zone):
                bx = xa + (b + 0.5) * bw
                if b % 2 == 1 and m.detail:
                    m.box(bx, yf + sy * 0.08, z0, 0.34, 0.46, TOP_H - z0, tone, bottom=False)
                for fl in range(floors):
                    z = z0 + fl * step
                    if is_lit(fl, z_idx * 4 + b, s_idx + 1):
                        m.box(bx, yf - sy * 0.14, z + 0.78, bw * 0.62, 0.08, step - 1.25,
                              OCCUPIED[(fl + b) % 2], bottom=False)
                    if m.detail and b in (1, 3) and fl % 2 == 0:
                        m.box(bx, yf + sy * 0.18, z + 0.08, bw * 0.78, 0.22, 0.24, CREAM)

    # Signature West (-X = -24.5, white) and East (+X = +31.5, charcoal) end walls:
    # Deeply recessed twin stacked balcony columns framed by thick crisp vertical end walls (IMG_1773.jpg!)
    for sx, tone in ((-1, WHITE), (1, CHARCOAL)):
        xf = tx + sx * (tw / 2)
        m.box(xf, ty - td / 2 + 1.4, z0, 0.9, 2.8, TOP_H - z0 + 1.4, tone, bottom=False)
        m.box(xf, ty + td / 2 - 1.4, z0, 0.9, 2.8, TOP_H - z0 + 1.4, tone, bottom=False)
        m.box(xf, ty, z0, 0.85, 2.0, TOP_H - z0 + 1.4, tone, bottom=False)
        for fl in range(0, floors + 1, 1 if m.detail else 2):
            z = z0 + fl * step
            m.box(xf, ty, z - 0.12, 0.85, td, 0.32, tone)
            if m.detail and fl < floors:
                for by_off in (-4.4, 4.4):
                    m.box(xf + sx * 0.35, ty + by_off, z + 0.18, 0.1, 4.6, 0.95, RAIL)

    # Rooftop amenity sky-deck & mechanical penthouse (Z=85.8..88.0 m)
    m.box(tx + 4.0, ty, TOP_H, 24.0, 9.5, 2.2, MID_G, top=ROOF_C, bottom=False)
    m.box(tx - 12.0, ty, TOP_H, 16.0, 11.0, 0.2, PAVE)
    m.light(tx - 12.0, ty, TOP_H + 1.6, 9.0, "ffd89a")


def build(m):
    riverwalk_podium(m)
    main_slab_tower(m)
