"""Condominio Atria · San Alberto Ote. 245, San Pedro Garza García, Nuevo León."""
from art import glass, glow, metal, silvered, turf, warm, water


PLACE = dict(
    name='Condominio Atria',
    at=[-100.340385, 25.65777],
    angle=-16.0,
    group='building',
    view=[4.0, 2.0, 44.0, 16.4, 58, 32],
    detail=110,
    replace=[[[-33.5, -29.0], [2.5, -29.0], [2.5, -32.2], [37.5, -32.2],
              [37.5, 0.5], [14.0, 0.5], [14.0, 36.2], [-30.0, 36.2], [-33.5, 16.0]]],
    lot={'ground': [[-35.2, -30.5], [2.0, -30.5], [2.0, -33.8], [39.0, -33.8],
                    [39.0, 2.0], [15.5, 2.0], [15.5, 37.8], [-31.5, 37.8], [-35.2, 16.5]],
         'surface': 'plaza'},
    anchor=[20.0, -16.0, 88.4],
)


# Landa + Martínez (2006): twin 22-story U-shaped exposed concrete & floor-to-ceiling glass towers.
CONCRETE, CONCRETE_LIGHT, CONCRETE_DARK = "bab7b0", "d0cdc6", "94918a"
DECK, ROOF, DARK = "9b9992", "5a5c5e", "33373c"
MULLION, RAIL = metal("484e54"), metal("8f959b")
GLASS, GLASS_ALT = silvered("314c5e"), silvered("3e5c70")
BALC_GLASS = glass("233847")
WARM_APT, WARM_SOFT, LOBBY_WARM = warm("3c5568"), warm("334b5c"), warm("9b7e54")
CROWN_GLOW = glow("ffe8c7")
LAWN, POOL = turf("587a4e"), water("2e758c")

PODIUM_H = 14.5


def u_ring(cx, cy):
    # 34 m wide x 32 m deep U-shaped plan with 14 m wide x 9 m deep NNW light court
    x0, x1 = cx - 17.0, cx + 17.0
    y0, y1 = cy - 16.0, cy + 16.0
    nx0, nx1 = cx - 7.0, cx + 7.0
    ny = y1 - 9.0
    return [
        (x0, y0), (x1, y0), (x1, y1), (nx1, y1),
        (nx1, ny), (nx0, ny), (nx0, y1), (x0, y1),
    ]


def shared_podium(m):
    # Shared parking & amenity podium wrapping beneath and west of both U-towers (14.5 m high)
    # West amenity & parking terrace: x in [-33.0, 3.0], y in [-28.5, 4.5]
    m.box(-15.0, -12.0, 0, 36.0, 33.0, PODIUM_H - 0.8, DARK, top=False)
    m.box(-15.0, -12.0, PODIUM_H - 0.8, 36.0, 33.0, 0.8, CONCRETE, top=DECK)
    # North tower podium plinth: x in [-30.0, 12.0], y in [4.5, 35.5]
    m.box(-9.0, 20.0, 0, 42.0, 31.0, PODIUM_H - 0.8, CONCRETE_DARK, top=False)
    m.box(-9.0, 20.0, PODIUM_H - 0.8, 42.0, 31.0, 0.8, CONCRETE, top=DECK)
    # South tower podium plinth: x in [3.0, 37.2], y in [-31.8, 0.2]
    m.box(20.1, -15.8, 0, 34.2, 32.0, PODIUM_H - 0.8, CONCRETE_DARK, top=False)
    m.box(20.1, -15.8, PODIUM_H - 0.8, 34.2, 32.0, 0.8, CONCRETE, top=DECK)
    # Recessed glazed residential lobby & horizontal stone joints along South Tower base (-y)
    m.box(20.1, -31.85, 0.8, 22.0, 0.16, 5.2, BALC_GLASS)
    m.box(20.1, -31.92, 1.2, 16.0, 0.12, 4.2, LOBBY_WARM)
    if m.detail:
        m.box(20.1, -32.6, 6.2, 18.0, 1.8, 0.42, CONCRETE_LIGHT)
        m.light(20.1, -32.5, 5.4, 9.5, "ffd496")

    # Exposed concrete horizontal parking deck ledges along the west/south podium edges
    for k in range(4):
        z = 2.6 + k * 2.95
        m.box(-33.1, -12.0, z, 0.35, 33.2, 0.95, CONCRETE_LIGHT)
        m.box(-15.0, -28.6, z, 36.2, 0.35, 0.95, CONCRETE_LIGHT)

    # Landscaped podium courtyard with swimming pool, lawns and trees
    m.box(-22.0, -11.5, PODIUM_H + 0.04, 15.0, 24.0, 0.16, LAWN)
    m.box(-8.5, -13.0, PODIUM_H + 0.06, 8.6, 17.0, 0.14, POOL)
    m.box(-8.5, -1.5, PODIUM_H + 0.04, 10.0, 4.2, 0.16, LAWN)
    # Perimeter parapet around the amenity terrace
    m.box(-32.7, -12.0, PODIUM_H, 0.65, 32.6, 1.1, CONCRETE_LIGHT)
    m.box(-15.0, -28.2, PODIUM_H, 35.4, 0.65, 1.1, CONCRETE_LIGHT)

    if m.detail:
        for tx, ty, th in ((-26.5, -21.0, 5.0), (-25.0, -8.0, 5.6), (-23.0, 1.0, 4.8),
                           (-16.5, -22.0, 4.5), (-16.0, -3.0, 5.2), (8.5, 14.0, 4.8)):
            m.tree(tx, ty, PODIUM_H + 0.2, th, "tree")
        m.light(-8.5, -13.0, PODIUM_H + 1.8, 13.0, "a6e3ff")
        m.light(-15.0, -2.0, PODIUM_H + 2.5, 10.0, "ffd59a")


def build_u_tower(m, cx, cy, roof_h, peak_h, seed):
    ring = u_ring(cx, cy)
    # Main glazed U-tower volume from podium deck to roof
    m.prism(ring, PODIUM_H, roof_h, GLASS, cap=ROOF)

    # Exposed concrete floor slabs & rationalist horizontal bands (20 residential floors above podium)
    floors = 20
    fh = (roof_h - PODIUM_H) / floors
    walls = m.walls(ring)

    # Expressive concrete slab edges & deep structural shear fins on every face
    # Full 20 slabs in near LOD, 10 alternating bands in far LOD to stay well under 4,000 far tris
    for i in range(floors):
        if not m.detail and i % 2 == 1:
            continue
        zf = PODIUM_H + i * fh
        is_major = (i % 5 == 4)
        band_h = 0.78 if is_major else 0.52
        out = 0.24 if is_major else 0.14
        col = CONCRETE_LIGHT if is_major else CONCRETE
        for wall in walls:
            wall.box(wall.length / 2.0, zf + fh - band_h, wall.length + 0.3, out * 2.0, band_h, col, out=0.05)

    # Vertical concrete shear-wall piers & selective apartment night lighting
    for w_idx, wall in enumerate(walls):
        # Corner and rhythmic intermediate concrete piers (signature Landa exposed concrete frame)
        n_piers = max(2, int(round(wall.length / 8.5)))
        for p in range(n_piers + 1):
            s = wall.length * p / n_piers
            pw = 1.25 if p in (0, n_piers) else 0.85
            if m.detail or p in (0, n_piers):
                wall.box(s, PODIUM_H, pw, 0.65, roof_h - PODIUM_H + 0.8, CONCRETE_LIGHT, out=0.08)

        # Realistic apartment interior window glow (approx 20% lit across units)
        nbays = max(1, int(wall.length // 5.2))
        bw = (wall.length - 2.2) / nbays
        for i in range(floors):
            zf = PODIUM_H + i * fh
            for b in range(nbays):
                hv = (i * 11 + b * 7 + w_idx * 5 + seed) % 23
                if hv in (2, 7, 14, 19):
                    s = 1.1 + (b + 0.5) * bw
                    wt = WARM_APT if hv in (2, 14) else WARM_SOFT
                    wall.panel(s, zf + 0.28, bw * 0.74, fh - 0.95, wt, out=0.06)

            # Balcony railings on the long back/front faces and courtyard in detail LOD
            if m.detail and wall.length >= 12.0 and i % 2 == 0:
                wall.panel(wall.length / 2.0, zf + 0.08, wall.length - 2.6, 0.92, BALC_GLASS, out=0.18)

    # Clean flat rooftop concrete parapet & central service penthouse
    m.prism(ring, roof_h, roof_h + 1.1, CONCRETE_LIGHT, cap=ROOF)
    # Recessed elevator/mechanical penthouse on the back bar
    m.box(cx, cy - 6.0, roof_h, 14.0, 9.0, peak_h - roof_h, CONCRETE_DARK, top=ROOF)
    # Subtle warm crown accent strip on the south & outer faces
    for wall in (walls[0], walls[1], walls[7]):
        wall.panel(wall.length / 2.0, roof_h + 0.25, wall.length - 2.8, 0.2, CROWN_GLOW, out=0.15)
    if m.detail:
        m.light(cx, cy - 6.0, peak_h + 0.7, 3.5, "ff4a3a", bulb=True)


def build(m):
    shared_podium(m)
    # North U-Tower: centered (-12.0, 20.0), roof 83.8 m, peak 86.4 m
    build_u_tower(m, -12.0, 20.0, 83.8, 86.4, seed=3)
    # South U-Tower: centered (20.0, -16.0), roof 86.0 m, peak 88.4 m
    build_u_tower(m, 20.0, -16.0, 86.0, 88.4, seed=13)
