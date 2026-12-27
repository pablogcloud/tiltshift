"""Torre Kimā · Valle Poniente, Santa Catarina, Nuevo León."""
from art import glass, glow, metal, scale, silvered, turf, warm, water


PLACE = dict(
    name='Torre Kimā',
    at=[-100.449096, 25.654797],
    angle=0.0,
    group='building',
    view=[0.0, 4.0, 48.0, 16.5, 58, 35],
    detail=105,
    replace=[[[-19.5, 10.0], [-19.5, 32.5], [20.2, 32.5], [20.2, 10.0],
              [15.6, 8.0], [7.2, -14.8], [-7.2, -14.8], [-17.4, 8.0]]],
    lot={'ground': [[-20.2, 10.0], [-20.2, 33.4], [21.0, 33.4], [21.0, 10.0],
                    [16.8, 7.2], [8.2, -15.8], [-8.2, -15.8], [-18.5, 7.2]],
         'surface': 'plaza'},
    anchor=[-0.5, 0.0, 98.0],
)


# Contemporary IAARQ + S*ARC triangular residential tower in exposed architectural concrete & glass.
CONCRETE, CONCRETE_LIGHT, CONCRETE_DARK = "c8c3ba", "dcd7ce", "9e9990"
DARK, ROOF, DECK = "34383d", "5c5f61", "93918b"
ALU, RAIL = metal("4b5258"), metal("adb3b8")
GLASS, GLASS_DEEP = silvered("314c5e"), silvered("223847")
BALC_GLASS = glass("263e4d")
WARM_APT, WARM_SOFT, LOBBY_WARM = warm("3c5568"), warm("324a5c"), warm("9d7e52")
CROWN_GLOW = glow("ffe5bd")
GARDEN, POOL = turf("587a4e"), water("2f768c")

# Truncated triangular floorplate pointing South (CCW so wall.panel out>0 points outward!)
TRI_CORE = [
    (-16.4, 7.4),
    (-6.4, -13.6),
    (6.2, -13.6),
    (15.2, 7.4),
    (13.4, 11.4),
    (-14.6, 11.4),
]
TRI_BALC_A = scale(TRI_CORE, 1.075, -0.5, 1.0)
TRI_BALC_B = scale(TRI_CORE, 1.045, -0.5, 1.0)

PODIUM_H = 17.5
TRANS_H = 23.5
ROOF_H = 95.0
CROWN_H = 98.0


def north_podium_and_gardens(m):
    # 5-level structured parking podium north of the tower (measured 41 x 22 m at 18-26 m)
    m.box(0.4, 21.6, 0, 39.2, 21.4, PODIUM_H - 0.8, DARK, top=False)
    m.box(0.4, 21.6, PODIUM_H - 0.8, 39.2, 21.4, 0.8, CONCRETE, top=DECK)

    # Exposed concrete horizontal parking deck bands
    for k in range(5):
        z = 2.6 + k * 3.1
        m.box(0.4, 32.35, z, 39.6, 0.35, 1.05, CONCRETE_LIGHT)
        m.box(-19.25, 21.6, z, 0.35, 21.8, 1.05, CONCRETE_LIGHT)
        m.box(20.05, 21.6, z, 0.35, 21.8, 1.05, CONCRETE_LIGHT)

    # Perimeter parapet around garden amenity deck
    m.box(0.4, 32.0, PODIUM_H, 39.2, 0.65, 1.15, CONCRETE_LIGHT)
    m.box(-18.9, 21.6, PODIUM_H, 0.65, 20.8, 1.15, CONCRETE_LIGHT)
    m.box(19.7, 21.6, PODIUM_H, 0.65, 20.8, 1.15, CONCRETE_LIGHT)

    # Elevated transition amenity club level (23.5 m, measured 26-28 m step in Temporal)
    m.box(0.0, 14.5, PODIUM_H, 28.0, 7.6, TRANS_H - PODIUM_H, CONCRETE, top=DECK)
    m.box(0.0, 18.35, PODIUM_H + 0.6, 22.0, 0.16, TRANS_H - PODIUM_H - 1.4, GLASS_DEEP)
    m.box(0.0, 18.22, PODIUM_H + 0.8, 18.0, 0.14, TRANS_H - PODIUM_H - 1.8, LOBBY_WARM)

    # Landscaped rooftop garden & water garden / pool deck (IAARQ signature 3,500+ m2 green areas)
    m.box(-9.5, 25.0, PODIUM_H + 0.04, 14.5, 10.8, 0.18, GARDEN)
    m.box(10.8, 25.2, PODIUM_H + 0.04, 13.5, 10.4, 0.18, GARDEN)
    m.box(0.8, 25.0, PODIUM_H + 0.06, 8.2, 9.6, 0.14, POOL)
    if m.detail:
        for tx, ty, th in ((-14.0, 28.0, 4.6), (-11.5, 22.5, 5.2), (-6.0, 29.0, 4.4),
                           (8.0, 28.5, 4.8), (14.5, 27.5, 5.4), (13.0, 22.0, 4.2)):
            m.tree(tx, ty, PODIUM_H + 0.2, th, "tree")
        m.light(0.8, 25.0, PODIUM_H + 1.8, 12.0, "a6e3ff")
        m.light(0.0, 19.2, PODIUM_H + 3.2, 10.0, "ffd496")


def triangular_tower(m):
    # Ground arrival base & double-height glazed lobby beneath the south prow and flanks
    m.prism(TRI_CORE, 0, 7.8, CONCRETE_DARK, cap=False)
    for w_idx, wall in enumerate(m.walls(TRI_CORE)):
        if wall.length < 7.0 or w_idx == 5:
            continue
        wall.panel(wall.length / 2.0, 0.5, wall.length - 2.6, 6.2, GLASS_DEEP, out=0.08)
        wall.panel(wall.length / 2.0, 0.9, wall.length - 4.4, 5.2, LOBBY_WARM, out=0.14)
    if m.detail:
        # Cantilevered concrete arrival canopy on south prow
        m.box(0.0, -14.8, 4.5, 10.6, 2.8, 0.45, CONCRETE_LIGHT)
        m.light(0.0, -14.5, 4.0, 10.0, "ffd292")

    # Main 22-level glazed triangular core rising from 7.8 m to 95.0 m
    m.prism(TRI_CORE, 7.8, ROOF_H, GLASS, cap=ROOF)

    # Sculpted alternating cantilevered concrete balcony slabs (22 floors)
    floors = 22
    fh = (ROOF_H - 7.8) / floors
    for i in range(floors):
        zf = 7.8 + i * fh
        ring = TRI_BALC_A if (i % 3 != 1) else TRI_BALC_B
        # Thick architectural concrete floor slab cantilever
        m.prism(ring, zf, zf + 0.52, CONCRETE_LIGHT, cap=CONCRETE)
        if m.detail:
            # Continuous dark-tinted glass balcony guardrails
            m.prism(scale(ring, 0.992, -0.5, 1.0), zf + 0.52, zf + 1.48, BALC_GLASS, cap=False)

    # Realistic selective apartment interior glows on all 3 main faces + prow
    walls = m.walls(TRI_CORE)
    for w_idx, wall in enumerate(walls):
        if wall.length < 7.0:
            continue
        nbays = max(2, int(wall.length // 4.8))
        bw = (wall.length - 2.4) / nbays
        for i in range(floors):
            zf = 7.8 + i * fh
            if w_idx == 5 and zf < TRANS_H:
                continue
            for b in range(nbays):
                hv = (i * 11 + b * 7 + w_idx * 13) % 19
                if hv in (1, 5, 10, 15):
                    s = 1.2 + (b + 0.5) * bw
                    wt = WARM_APT if hv in (1, 10) else WARM_SOFT
                    wall.panel(s, zf + 0.65, bw * 0.72, fh - 0.95, wt, out=0.14)
        # Vertical exposed concrete structural fins at corners & mid-span in detail LOD
        if m.detail:
            for frac in (0.04, 0.5, 0.96):
                wall.box(wall.length * frac, 7.8, 0.85, 0.9, ROOF_H - 7.8, CONCRETE, out=0.1)


def sky_crown(m):
    # Signature double-height sky terrace parapet & crown pergola frame (95.0 - 98.0 m)
    crown_ring = scale(TRI_CORE, 1.05, -0.5, 1.0)
    m.prism(crown_ring, ROOF_H, ROOF_H + 1.1, CONCRETE_LIGHT, cap=ROOF)
    # Recessed mechanical penthouse & elevator core inside the triangular crown
    pent_ring = scale(TRI_CORE, 0.52, -0.5, 2.0)
    m.prism(pent_ring, ROOF_H, CROWN_H, CONCRETE_DARK, cap=ROOF)
    # Open architectural crown framing band + subtle warm halo
    m.prism(scale(TRI_CORE, 1.06, -0.5, 1.0), ROOF_H + 0.2, ROOF_H + 0.45, CROWN_GLOW, cap=False)
    if m.detail:
        # Corner piers supporting open sky-lounge beam
        for px, py in crown_ring:
            m.box(px, py, ROOF_H + 1.1, 1.1, 1.1, CROWN_H - ROOF_H - 1.1, CONCRETE_LIGHT)
        m.edge(crown_ring, CROWN_H - 0.2, 0.35, CONCRETE_LIGHT, n=4)
        m.light(-0.5, 2.0, CROWN_H + 0.8, 3.5, "ff4a3a", bulb=True)


def build(m):
    north_podium_and_gardens(m)
    triangular_tower(m)
    sky_crown(m)
