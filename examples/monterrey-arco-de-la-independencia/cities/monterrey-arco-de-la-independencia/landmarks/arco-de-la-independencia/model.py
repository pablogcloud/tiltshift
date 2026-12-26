"""Arco de la Independencia · Monterrey, Nuevo León (1910, Alfred Giles)."""
from math import cos, pi, sin

from art import ashlar, metal, pavers


# Aligned parallel to Calzada Francisco I. Madero (-7.3 deg CCW from East).
# Local -Y faces South along Avenida José María Pino Suárez (principal front).
# Tight dumbbell lot.ground hugs both twin pier islands linked by a 0.5 m strip
# so the live map retains its own carriageways passing cleanly under the arch.
GROUND = [
    (-8.2, -2.5), (-3.5, -2.5), (-3.5, -0.25), (3.5, -0.25), (3.5, -2.5),
    (8.2, -2.5), (8.2, 2.5), (3.5, 2.5), (3.5, 0.25), (-3.5, 0.25),
    (-3.5, 2.5), (-8.2, 2.5),
]

ARCH_MASK = [(-7.9, -2.2), (7.9, -2.2), (7.9, 2.2), (-7.9, 2.2)]

PLACE = dict(
    name='Arco de la Independencia',
    at=[-100.3180326, 25.6844598],
    angle=-7.3,
    group='attraction',
    view=[0.0, -2.0, 12.0, 19.65, 62.0, -24.0],
    detail=88,
    replace=[ARCH_MASK],
    lot=dict(ground=GROUND, surface='plaza'),
)


# Restored San Luis Potosí cantera rosa (pink quarry stone), white marble
# commemorative tablets, and 1910 patinated sheet-copper / bronze sculptures.
STONE = ashlar("c99c89")
STONE_LIGHT = ashlar("d8b09d")
STONE_DARK = ashlar("ad7f6c")
TRIM = "dfbaa8"
MARBLE = "e8e4dc"
PLINTH = pavers("9f938a")
BRONZE = metal("4a453b")
BRONZE_HI = metal("635a4b")
PATINA = metal("4b5c50")

SPAN = 7.8          # clear carriageway opening between twin piers (x in [-3.9, +3.9])
PIER_W = 4.0        # main pier shaft width
PIER_D = 3.7        # main pier shaft depth
PIER_X = 5.9        # pier centers (+/- 5.9 m -> inner faces at +/- 3.9 m, outer at +/- 7.9 m)
SPRING_Z = 10.8     # arch springline above roadway datum
R_IN = 3.9          # semicircular intrados radius (apex z = 14.7 m)
R_OUT = 6.2         # extrados radius (apex z = 17.0 m)


def build_pier(m, side):
    """One monumental pink-quarry Corinthian pier (estribo) + stepped plinth."""
    cx = side * PIER_X

    # 1. Stepped stone island plinth & protective curb (z = 0..3.1 m)
    m.box(cx, 0, 0.0, 4.45, 4.35, 0.42, PLINTH, top=TRIM, bottom=False)
    m.box(cx, 0, 0.42, 4.25, 4.10, 0.58, STONE_DARK, top=TRIM, bottom=False)
    # Main dado pedestal (z = 1.0..2.85 m)
    m.box(cx, 0, 1.0, 4.00, 3.85, 1.85, STONE, bottom=False)
    # Pedestal cap cornice (z = 2.85..3.20 m)
    m.box(cx, 0, 2.85, 4.25, 4.10, 0.35, STONE_LIGHT, top=TRIM)

    # White marble commemorative tablets on South, North, and inner carriageway faces
    for sy in (-1, 1):
        m.box(cx, sy * 1.94, 1.28, 2.15, 0.14, 1.18, MARBLE)
        if m.detail:
            m.box(cx, sy * 1.92, 1.20, 2.35, 0.10, 1.34, TRIM)
    inner_x = cx - side * 2.01
    m.box(inner_x, 0, 1.28, 0.14, 1.85, 1.18, MARBLE)

    # 2. Corinthian pier shaft body (z = 3.20..9.95 m)
    m.box(cx, 0, 3.20, 3.70, 3.40, 6.75, STONE, bottom=False)
    # Recessed decorative panels on outer end & inner carriageway jamb
    if m.detail:
        m.box(cx + side * 1.86, 0, 4.0, 0.14, 2.05, 5.05, STONE_DARK)
        m.box(cx - side * 1.86, 0, 4.0, 0.14, 2.05, 5.05, STONE_DARK)
        # Rusticated horizontal stone courses along the pier shaft
        for rz in (4.3, 5.4, 6.5, 7.6, 8.7):
            m.box(cx, 0, rz, 3.78, 3.48, 0.12, STONE_DARK, top=False, bottom=False)

    # 3. Engaged paired Corinthian columns framing both North & South fronts
    col_xs = (cx - 1.38, cx - 0.72, cx + 0.72, cx + 1.38) if m.detail else (cx - 1.22, cx + 1.22)
    for sy in (-1, 1):
        cy = sy * 1.82
        # Central niche/panel between column pairs
        m.box(cx, sy * 1.72, 3.95, 0.92, 0.16, 5.2, STONE_DARK)
        for xk in col_xs:
            # Square plinth + Attic base
            m.box(xk, cy, 3.20, 0.54, 0.54, 0.38, STONE_LIGHT, bottom=False)
            # Fluted cylindrical shaft
            m.column(xk, cy, 3.58, 0.22, 5.75, STONE_LIGHT,
                     n=10 if m.detail else 6, upper=0.19, cap=False)
            # Flared Corinthian capital + abacus
            m.column(xk, cy, 9.33, 0.20, 0.46, TRIM,
                     n=8 if m.detail else 6, upper=0.31)
            m.box(xk, cy, 9.78, 0.58, 0.58, 0.17, TRIM)

    # 4. Monumental projecting classical entablature & dentil cornice (z = 9.95..11.35 m)
    m.box(cx, 0, 9.95, 4.10, 3.85, 0.42, STONE_LIGHT)      # architrave
    m.box(cx, 0, 10.37, 4.00, 3.75, 0.46, STONE_DARK)      # frieze
    m.box(cx, 0, 10.83, 4.65, 4.40, 0.24, TRIM)            # lower cornice
    m.box(cx, 0, 11.07, 4.92, 4.68, 0.30, STONE_LIGHT, top=TRIM)  # bold crown cornice
    if m.detail:
        # Dentil blocks under the South & North main cornice eaves
        for sy in (-1, 1):
            for i in range(8):
                dx = cx - 1.925 + i * 0.55
                m.box(dx, sy * 2.08, 10.72, 0.24, 0.20, 0.16, TRIM, bottom=False)

    # 5. Stepped attic shoulder buttressing the arch spring (z = 11.37..12.65 m)
    m.box(cx + side * 0.20, 0, 11.37, 3.55, 3.35, 0.85, STONE)
    m.box(cx + side * 0.28, 0, 12.22, 3.25, 3.05, 0.45, STONE_LIGHT, top=TRIM)

    # 6. Pair of 1910 sheet-copper/bronze Mexican eagles on each pier shoulder
    # (4 eagles total: two facing South, two facing North, perched on outer corners!)
    for sy in (-1, 1):
        ex = cx + side * 0.90
        ey = sy * 1.12
        build_eagle(m, ex, ey, 12.67, side, sy)


def build_eagle(m, x, y, z0, side, facing_y):
    """Stylized 1910 copper eagle with outspread wings on stepped stone acroterion."""
    # Stepped stone acroterion pedestal
    m.box(x, y, z0, 1.35, 1.15, 0.45, STONE_LIGHT, top=TRIM)
    m.box(x, y, z0 + 0.45, 1.05, 0.90, 0.38, STONE_DARK, top=TRIM)
    bz = z0 + 0.83
    # Sculpted bronze eagle torso, head, and arched outspread wings (h ~1.85 m)
    m.column(x, y, bz, 0.28, 0.38, BRONZE, n=6, upper=0.34)
    m.ellipsoid(x, y, bz + 0.78, 0.34, 0.28, 0.56, BRONZE, n=8 if m.detail else 6, rows=4)
    # Head & crest looking outward along Pino Suárez
    m.ellipsoid(x, y + facing_y * 0.16, bz + 1.48, 0.18, 0.22, 0.22, BRONZE_HI, n=6, rows=4)
    # Raised outspread wings (distinctive silhouette visible in Wikimedia photo!)
    for ws in (-1, 1):
        wx = x + ws * 0.58
        m.beam((x + ws * 0.18, y, bz + 0.85), (wx + ws * 0.22, y - facing_y * 0.12, bz + 1.55),
               0.20, BRONZE, n=5, r2=0.14)
        m.beam((wx + ws * 0.18, y - facing_y * 0.12, bz + 1.52),
               (wx + ws * 0.42, y - facing_y * 0.18, bz + 0.92),
               0.16, BRONZE_HI, n=5, r2=0.07)
        if m.detail:
            m.beam((x + ws * 0.20, y, bz + 0.65),
                   (wx + ws * 0.32, y - facing_y * 0.15, bz + 0.78),
                   0.12, BRONZE, n=4, r2=0.06)


def build_arch_vault(m):
    """Freestanding semicircular pink quarry arch ring (z = 10.0..17.3 m) & keystone."""
    steps = 22 if m.detail else 12
    half_d = 1.72         # main arch ring half-depth (3.44 m deep)
    mould_d = 1.96        # projecting outer archivolt rim half-depth
    r_mid = R_OUT - 0.38

    for i in range(steps):
        a0 = pi * i / steps
        a1 = pi * (i + 1) / steps
        # Angles run from 0 (+X right spring) to pi (-X left spring)
        c0, s0 = cos(a0), sin(a0)
        c1, s1 = cos(a1), sin(a1)
        x0i, z0i = R_IN * c0, SPRING_Z + R_IN * s0
        x1i, z1i = R_IN * c1, SPRING_Z + R_IN * s1
        x0o, z0o = R_OUT * c0, SPRING_Z + R_OUT * s0
        x1o, z1o = R_OUT * c1, SPRING_Z + R_OUT * s1

        # Intrados (vault soffit facing down toward Pino Suárez)
        m.quad((x0i, -half_d, z0i), (x0i, half_d, z0i),
               (x1i, half_d, z1i), (x1i, -half_d, z1i), STONE_DARK)
        # Extrados (curved top back of arch ring)
        m.quad((x0o, half_d, z0o), (x0o, -half_d, z0o),
               (x1o, -half_d, z1o), (x1o, half_d, z1o), STONE_LIGHT)

        # South (-Y) and North (+Y) arch spandrel / voussoir faces
        m.quad((x0i, -half_d, z0i), (x1i, -half_d, z1i),
               (x1o, -half_d, z1o), (x0o, -half_d, z0o), STONE)
        m.quad((x1i, half_d, z1i), (x0i, half_d, z0i),
               (x0o, half_d, z0o), (x1o, half_d, z1o), STONE)

        # Projecting moulded outer archivolt band (gives crisp classical shadow line!)
        xm0, zm0 = r_mid * c0, SPRING_Z + r_mid * s0
        xm1, zm1 = r_mid * c1, SPRING_Z + r_mid * s1
        xe0, ze0 = (R_OUT + 0.24) * c0, SPRING_Z + (R_OUT + 0.24) * s0
        xe1, ze1 = (R_OUT + 0.24) * c1, SPRING_Z + (R_OUT + 0.24) * s1
        for sy in (-1, 1):
            y_face = sy * mould_d
            if sy < 0:
                m.quad((xm0, y_face, zm0), (xm1, y_face, zm1),
                       (xe1, y_face, ze1), (xe0, y_face, ze0), TRIM)
            else:
                m.quad((xm1, y_face, zm1), (xm0, y_face, zm0),
                       (xe0, y_face, ze0), (xe1, y_face, ze1), TRIM)
        # Top cap of outer archivolt cornice
        m.quad((xe0, mould_d, ze0), (xe0, -mould_d, ze0),
               (xe1, -mould_d, ze1), (xe1, mould_d, ze1), STONE_LIGHT)

        # Recessed intrados archivolt lip & coffer ribs in detail mode
        if m.detail:
            # Inner trim bead along intrados edge
            ri_b = R_IN + 0.32
            xb0, zb0 = ri_b * c0, SPRING_Z + ri_b * s0
            xb1, zb1 = ri_b * c1, SPRING_Z + ri_b * s1
            m.quad((x0i, -half_d - 0.10, z0i), (x1i, -half_d - 0.10, z1i),
                   (xb1, -half_d - 0.10, zb1), (xb0, -half_d - 0.10, zb0), TRIM)
            m.quad((x1i, half_d + 0.10, z1i), (x0i, half_d + 0.10, z0i),
                   (xb0, half_d + 0.10, zb0), (xb1, half_d + 0.10, zb1), TRIM)
            # Transverse vault rib every 2 segments
            if i % 2 == 0 and 0 < i < steps:
                m.beam((x0i, -half_d + 0.12, z0i), (x0i, half_d - 0.12, z0i),
                       0.09, TRIM, n=4)

    # Projecting central keystone & stepped sculptural crown pedestal (z = 14.5..19.0 m)
    m.box(0, 0, 14.55, 1.45, 4.15, 2.85, STONE_LIGHT, top=TRIM)
    m.box(0, 0, 17.15, 2.35, 3.00, 0.68, STONE, top=TRIM)
    m.box(0, 0, 17.83, 1.90, 2.30, 0.72, STONE_LIGHT, top=TRIM)
    m.box(0, 0, 18.55, 1.55, 1.75, 0.45, TRIM)


def build_allegory(m):
    """1910 sheet-copper Allegory of Liberty ('La Mona'), z = 19.0..25.0 m.

    Public-domain 1910 sculpture (John Segesman / W.H. Mullins Co.), facing
    south (-Y) down Av. Pino Suárez with upraised right arm holding an orb
    and lowered left hand holding broken chains.
    """
    z0 = 19.0
    n = 10 if m.detail else 6

    # Cast bronze base drum
    m.column(0, 0, z0, 0.62, 0.45, BRONZE, n=n, upper=0.52)
    # Flowing classical draped skirt & lower torso (z = 19.45..22.15 m)
    m.lathe(0, 0, [
        (0.56, z0 + 0.45),
        (0.50, z0 + 1.20),
        (0.42, z0 + 2.05),
        (0.34, z0 + 2.75),
        (0.46, z0 + 3.45),
        (0.44, z0 + 3.95),
        (0.24, z0 + 4.25),
    ], BRONZE, n=n)
    # Sculptural cape/drapery accent swept behind (+Y)
    m.beam((0.12, 0.25, z0 + 0.65), (0.05, 0.34, z0 + 3.70), 0.24, PATINA, n=6, r2=0.18)

    # Head & classical crown (z = 23.3..24.15 m)
    m.ellipsoid(0, -0.04, z0 + 4.62, 0.24, 0.26, 0.34, BRONZE_HI, n=n, rows=5)
    m.column(0, -0.04, z0 + 4.86, 0.26, 0.16, BRONZE_HI, n=n, upper=0.30)

    # Upraised right arm (-X when facing -Y) holding the dark sphere/laurel orb at z = 25.0 m!
    m.beam((-0.36, -0.05, z0 + 3.75), (-0.72, -0.18, z0 + 4.45), 0.14, BRONZE, n=6, r2=0.11)
    m.beam((-0.72, -0.18, z0 + 4.45), (-0.64, -0.22, z0 + 5.25), 0.11, BRONZE_HI, n=6, r2=0.09)
    # Iconic raised sphere/orb at z = 24.65 m (top ~25.0 m, matching Wikimedia silhouette!)
    m.ellipsoid(-0.62, -0.22, z0 + 5.62, 0.36, 0.36, 0.36, BRONZE, n=10 if m.detail else 6, rows=5)

    # Lowered left arm (+X when facing -Y) holding symbolic broken chains
    m.beam((0.36, -0.05, z0 + 3.75), (0.68, -0.14, z0 + 2.95), 0.13, BRONZE, n=6, r2=0.10)
    m.beam((0.68, -0.14, z0 + 2.95), (0.76, -0.22, z0 + 2.35), 0.10, BRONZE_HI, n=5, r2=0.08)
    if m.detail:
        m.wire((0.76, -0.22, z0 + 2.35), (0.86, -0.26, z0 + 1.55), 0.045, BRONZE_HI)


def build_lighting(m):
    """Restored 2025 warm architectural uplighting on piers, vault, and Allegory."""
    # Base uplights grazing the four faces of the twin pink quarry piers
    for side in (-1, 1):
        cx = side * PIER_X
        for sy in (-1, 1):
            m.light(cx, sy * 2.55, 1.2, 6.5, "ffb872")
        m.light(cx, 0, 10.9, 6.0, "ffc484")
    # Arch vault soffit & crowning keystone illumination
    m.light(0, 0, 13.8, 8.5, "ffbc74")
    m.light(0, -1.6, 19.6, 7.5, "ffd094")
    m.light(0, 1.6, 19.6, 6.5, "ffd094")


def build(m):
    build_pier(m, -1)
    build_pier(m, 1)
    build_arch_vault(m)
    build_allegory(m)
    build_lighting(m)
