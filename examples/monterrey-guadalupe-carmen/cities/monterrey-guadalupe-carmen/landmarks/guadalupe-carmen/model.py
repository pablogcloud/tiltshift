"""Parroquia de Nuestra Señora de Guadalupe · El Carmen, Nuevo León."""
from math import cos, pi, sin

from art import ashlar, brass, glass, metal, pavers, warm


# Local -Y faces West toward Madero 305 & Plaza Principal (at angle = -93 deg,
# +Y runs East at -3.0 deg along the nave, -X is North / left of facade,
# +X is South / right of facade).
NAVE_MASK = [
    (-7.2, -16.8), (6.8, -16.8), (6.8, 16.5), (-7.2, 16.5),
]
GROUND = [
    (-8.8, -24.2), (8.2, -24.2), (8.2, 17.5), (-8.8, 17.5),
]

PLACE = dict(
    name='Parroquia de Nuestra Señora de Guadalupe de El Carmen',
    at=[-100.36353837, 25.93289873],
    angle=-93.0,
    group='building',
    view=[0.5, -9.5, 5.5, 19.65, 62.0, 56.0],
    detail=104,
    replace=[NAVE_MASK],
    lot=dict(ground=GROUND, surface='plaza'),
)


# Palette from Turismo de Nuevo León photograph of Parroquia de El Carmen:
# warm earthy taupe stucco walls with crisp white baroque-revival trim and
# white ornamental wrought-iron atrium grille.
TAUPE = "8c7e6c"
TAUPE_DARK = "766a59"
TAUPE_ASH = ashlar("827563")
WHITE = "edeae2"
CREAM = "ded9cf"
ROOF = "a89f92"
ATRIUM = pavers("cbc5ba")
DOOR = "5a4334"
IRON = metal("e4e2dc")
DARK_IRON = metal("343230")
BELL = brass("6c5b3e")
GLASS = glass("2e353a")
GLOW = warm("e8be76")

FRONT = -16.0       # west facade plane
BACK = 16.0         # east sanctuary wall
NAVE_L = -6.2       # north exterior wall
NAVE_R = 6.0        # south exterior wall
NAVE_H = 7.4        # nave parapet height
AXIS = 1.6          # center of main portal & espadaña (shifted right of NW tower!)
TX, TY = -4.2, -13.8  # northwest two-stage bell tower center


def finial(m, x, y, z, h=0.85, r=0.18):
    """Baroque white stone finial / urn along gable and tower corners."""
    n = 6 if m.detail else 4
    m.box(x, y, z, r*2.1, r*2.1, h*0.35, WHITE)
    m.column(x, y, z + h*0.35, r*0.85, h*0.42, WHITE, n=n, upper=r*1.1)
    m.column(x, y, z + h*0.77, r*0.9, h*0.28, WHITE, n=n, upper=0.02)


def cross(m, x, y, z, h=1.25, w=0.68, t=0.11, tint=WHITE):
    m.box(x, y, z, t, t, h, tint)
    m.box(x, y, z + h*0.60, w, t, t, tint)


def build_nave(m):
    """Single-nave colonial church body, slightly raised sanctuary, and side portals."""
    # Main nave mass (y = FRONT..+9.0, x = NAVE_L..NAVE_R)
    nw = NAVE_R - NAVE_L
    nx = (NAVE_L + NAVE_R) / 2
    m.box(nx, (FRONT + 9.5)/2, 0, nw, 9.5 - FRONT, NAVE_H, TAUPE, top=ROOF, bottom=False)

    # Raised east sanctuary / presbytery volume (y = +9.5..BACK)
    m.box(nx, (9.5 + BACK)/2, 0, nw, BACK - 9.5, NAVE_H + 0.75, TAUPE_DARK,
          top=ROOF, bottom=False)
    # Subtle transverse parapet coping & low barrel-vault crown along nave roof
    m.box(nx, -3.2, NAVE_H, nw - 0.5, 25.0, 0.35, TAUPE_DARK, top=ROOF)
    if m.detail:
        # Roof parapet rim in crisp white coping along nave & sanctuary side walls
        for sx in (NAVE_L + 0.22, NAVE_R - 0.22):
            m.box(sx, -3.25, NAVE_H, 0.36, 25.5, 0.42, WHITE)
            m.box(sx, 12.75, NAVE_H + 0.75, 0.36, 6.5, 0.35, WHITE)
        m.box(nx, BACK - 0.2, NAVE_H + 0.75, nw, 0.36, 0.35, WHITE)
        # Molded cornice under nave eaves on south & north flanks
        for sx in (NAVE_L - 0.06, NAVE_R + 0.06):
            m.box(sx, 0.0, NAVE_H - 0.22, 0.22, 31.8, 0.24, WHITE)

    # Exterior buttresses and arched nave windows along the south (atrium-facing) wall
    for wy in (-6.5, -1.0, 4.5, 10.5):
        # Projecting masonry buttress pier
        m.box(NAVE_R + 0.32, wy + 2.5, 0, 0.64, 0.75, NAVE_H - 0.5, TAUPE_ASH, bottom=False)
        m.box(NAVE_L - 0.32, wy + 2.5, 0, 0.64, 0.75, NAVE_H - 0.5, TAUPE_ASH, bottom=False)
        # Tall recessed south clerestory/nave window
        pane = GLOW if wy in (-1.0, 10.5) else GLASS
        m.box(NAVE_R + 0.02, wy, 3.3, 0.14, 1.35, 2.35, pane)
        if m.detail:
            m.box(NAVE_R + 0.06, wy, 3.18, 0.18, 1.65, 0.16, WHITE)
            m.box(NAVE_R + 0.06, wy, 5.65, 0.18, 1.65, 0.18, WHITE)
            for dy in (-0.75, 0.75):
                m.box(NAVE_R + 0.06, wy + dy, 3.3, 0.18, 0.16, 2.35, WHITE)

    # Secondary arched side portal on the south wall (clearly visible in photo!)
    sy = -10.8
    m.box(NAVE_R + 0.10, sy, 0.1, 0.26, 2.1, 3.5, DOOR)
    m.box(NAVE_R + 0.16, sy - 1.25, 0.1, 0.32, 0.38, 4.1, WHITE)
    m.box(NAVE_R + 0.16, sy + 1.25, 0.1, 0.32, 0.38, 4.1, WHITE)
    m.box(NAVE_R + 0.18, sy, 3.9, 0.36, 3.1, 0.45, WHITE)


def build_facade(m):
    """Baroque-revival west front with white fluted pilasters & scrolled espadaña."""
    fy = FRONT
    # Main frontispiece panel right of the bell tower (x in [-1.8, +6.0])
    # Base socle
    m.box(AXIS, fy - 0.12, 0.0, 8.2, 0.30, 0.95, CREAM, bottom=False)

    # Four white fluted pilasters (paired on each side of doorway, matching photo!)
    pxs = (AXIS - 3.05, AXIS - 2.05, AXIS + 2.05, AXIS + 3.05)
    for px in pxs:
        # Pedestal + tall white shaft + moulded capital + upper stepped finial
        m.box(px, fy - 0.18, 0.0, 0.56, 0.38, 1.05, WHITE, bottom=False)
        m.box(px, fy - 0.16, 1.05, 0.42, 0.32, 5.95, WHITE, bottom=False)
        m.box(px, fy - 0.20, 6.95, 0.58, 0.40, 0.32, WHITE)
        if m.detail:
            # Fine vertical fluting grooves & horizontal ornamental band
            m.box(px, fy - 0.31, 1.4, 0.10, 0.06, 5.2, CREAM)
            m.box(px, fy - 0.22, 4.15, 0.52, 0.38, 0.24, WHITE)
    # Outer south corner pilaster
    m.box(NAVE_R - 0.15, fy - 0.12, 0.0, 0.52, 0.42, NAVE_H, WHITE, bottom=False)
    if m.detail:
        for px in pxs:
            finial(m, px, fy - 0.16, 7.27, h=0.95, r=0.16)
        finial(m, NAVE_R - 0.15, fy - 0.12, NAVE_H, h=0.95, r=0.18)

    # Main arched entrance doorway with white architrave and ornamental grille
    m.box(AXIS, fy - 0.06, 0.1, 2.35, 0.22, 3.55, DOOR)
    # Curved white doorway arch ring
    steps = 10 if m.detail else 6
    for i in range(steps):
        a0 = pi * i / steps
        a1 = pi * (i + 1) / steps
        r_in, r_out = 1.15, 1.48
        z_sp = 2.65
        m.quad(
            (AXIS + r_in*cos(a0), fy - 0.24, z_sp + r_in*sin(a0)),
            (AXIS + r_in*cos(a1), fy - 0.24, z_sp + r_in*sin(a1)),
            (AXIS + r_out*cos(a1), fy - 0.24, z_sp + r_out*sin(a1)),
            (AXIS + r_out*cos(a0), fy - 0.24, z_sp + r_out*sin(a0)),
            WHITE,
        )
    if m.detail:
        # White wrought-iron grille bars over the arched entrance
        for gx in (-0.8, -0.4, 0.0, 0.4, 0.8):
            m.box(AXIS + gx, fy - 0.19, 0.2, 0.06, 0.06, 3.2, IRON)
        # Historic twin facade lantern brackets flanking the portal
        for sx in (-1.55, 1.55):
            m.box(AXIS + sx, fy - 0.38, 3.3, 0.18, 0.35, 0.45, DARK_IRON)
            m.light(AXIS + sx, fy - 0.65, 3.3, 4.8, "ffd088")

    # Scrolled-frame square choir window above portal (z = 4.65..6.05 m)
    m.box(AXIS, fy - 0.08, 4.75, 1.15, 0.16, 1.25, GLOW)
    m.box(AXIS, fy - 0.16, 4.58, 1.55, 0.24, 0.20, WHITE)
    m.box(AXIS, fy - 0.16, 6.00, 1.65, 0.26, 0.24, WHITE)
    for sx in (-0.68, 0.68):
        m.box(AXIS + sx, fy - 0.16, 4.75, 0.22, 0.24, 1.25, WHITE)

    # Baroque sinuous stepped espadaña gable (z = 7.2..10.5 m)
    # Stepped curved silhouette mimicking the mixtilinear scrolled gable in photo
    gable_tiers = [
        (7.2, 8.25, 7.8),
        (8.25, 9.20, 5.2),
        (9.20, 10.05, 3.0),
        (10.05, 10.60, 1.5),
    ]
    for z0, z1, gw in gable_tiers:
        m.box(AXIS, fy + 0.18, z0, gw, 0.65, z1 - z0, TAUPE)
        # Crisp white coping cornice outlining the scrolled profile
        m.box(AXIS, fy + 0.10, z1 - 0.14, gw + 0.38, 0.80, 0.22, WHITE)

    # Central baroque devotional niche in the gable (warm gilded recessed panel)
    m.box(AXIS, fy - 0.16, 7.65, 1.15, 0.18, 1.65, "6c5640")
    m.box(AXIS, fy - 0.22, 7.50, 1.55, 0.26, 0.22, WHITE)
    m.box(AXIS, fy - 0.22, 9.25, 1.55, 0.26, 0.26, WHITE)
    for sx in (-0.66, 0.66):
        m.box(AXIS + sx, fy - 0.22, 7.65, 0.22, 0.24, 1.65, WHITE)
    # Crowning stone cross on espadaña apex
    cross(m, AXIS, fy + 0.14, 10.60, h=1.25, w=0.72, t=0.14, tint=TAUPE_DARK)


def build_tower(m):
    """Two-stage square northwest bell tower (z = 0..16.0 m) matching photo."""
    # Stage 0: Solid base shaft (z = 0..7.3 m, 4.5 x 4.5 m)
    w0 = 4.5
    m.box(TX, TY, 0.0, w0, w0, 7.3, TAUPE, top=CREAM, bottom=False)
    # Crisp white corner pilasters & horizontal stage cornice
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(TX + sx*(w0/2 - 0.16), TY + sy*(w0/2 - 0.16), 0.0,
                  0.42, 0.42, 7.3, WHITE, bottom=False)
    m.box(TX, TY, 7.15, w0 + 0.48, w0 + 0.48, 0.34, WHITE, top=CREAM)

    # Iconic star/diamond oculus vent on the west face of tower base (z = 2.6 m)
    m.box(TX, TY - w0/2 - 0.04, 2.45, 0.65, 0.10, 0.65, WHITE)
    m.box(TX, TY - w0/2 - 0.06, 2.58, 0.36, 0.10, 0.36, DOOR)

    # Stage 1: First open arched belfry (z = 7.49..10.75 m, 4.3 x 4.3 m)
    w1 = 4.3
    z1 = 7.49
    h1 = 3.25
    # Four corner piers framing open round-arched bell bays on all 4 sides
    pw1 = 1.05
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(TX + sx*(w1/2 - pw1/2), TY + sy*(w1/2 - pw1/2), z1,
                  pw1, pw1, h1, TAUPE)
            m.box(TX + sx*(w1/2 - 0.12), TY + sy*(w1/2 - 0.12), z1,
                  0.32, 0.32, h1, WHITE)
    # Upper spandrel lintel + white arch crown on each face
    m.box(TX, TY, z1 + h1 - 0.62, w1, w1, 0.62, TAUPE)
    m.box(TX, TY, z1 + h1, w1 + 0.46, w1 + 0.46, 0.32, WHITE, top=CREAM)
    # Low parapet sill & dark iron bell-chamber railing on all 4 openings
    m.box(TX, TY, z1, w1 - 0.3, w1 - 0.3, 0.55, TAUPE_DARK)
    if m.detail:
        m.box(TX, TY, z1 + 0.55, w1 - 0.5, w1 - 0.5, 0.48, DARK_IRON, top=False)
    # Suspended bronze bell & soft amber belfry glow at night
    m.column(TX, TY, z1 + 1.35, 0.44, 0.72, BELL, n=10 if m.detail else 6, upper=0.22)
    m.box(TX, TY, z1 + 2.08, 1.4, 0.22, 0.22, DOOR)
    m.light(TX, TY, z1 + 1.8, 5.2, "ffc778")

    # Four white corner pinnacles framing Stage 1 cornice (clearly seen in photo!)
    for sx in (-1, 1):
        for sy in (-1, 1):
            finial(m, TX + sx*(w1/2 - 0.12), TY + sy*(w1/2 - 0.12), z1 + h1 + 0.32,
                   h=1.05, r=0.18)

    # Stage 2: Second narrower arched belfry (z = 11.06..13.85 m, 3.3 x 3.3 m)
    w2 = 3.3
    z2 = 11.06
    h2 = 2.75
    pw2 = 0.85
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(TX + sx*(w2/2 - pw2/2), TY + sy*(w2/2 - pw2/2), z2,
                  pw2, pw2, h2, TAUPE)
            m.box(TX + sx*(w2/2 - 0.10), TY + sy*(w2/2 - 0.10), z2,
                  0.26, 0.26, h2, WHITE)
    m.box(TX, TY, z2 + h2 - 0.50, w2, w2, 0.50, TAUPE)
    m.box(TX, TY, z2 + h2, w2 + 0.40, w2 + 0.40, 0.28, WHITE, top=CREAM)
    m.light(TX, TY, z2 + 1.4, 4.0, "ffc778")

    # Four small corner finials atop Stage 2
    for sx in (-1, 1):
        for sy in (-1, 1):
            finial(m, TX + sx*(w2/2 - 0.10), TY + sy*(w2/2 - 0.10), z2 + h2 + 0.28,
                   h=0.65, r=0.13)

    # Small cupola dome, miniature lantern, and wrought-iron cross (z = 14.09..16.2 m)
    z3 = z2 + h2 + 0.28
    m.dome(TX, TY, z3, 1.12, 0.88, CREAM, n=14 if m.detail else 8, steps=5)
    m.column(TX, TY, z3 + 0.82, 0.36, 0.55, WHITE, n=8 if m.detail else 6)
    m.dome(TX, TY, z3 + 1.37, 0.36, 0.26, WHITE, n=8 if m.detail else 6, steps=3)
    cross(m, TX, TY, z3 + 1.60, h=1.10, w=0.62, t=0.07, tint=DARK_IRON)


def build_atrium(m):
    """Walled west & south atrium courtyard, white iron fence, and Madero 305 gate."""
    # Paved flat atrium floor (under 15 cm high)
    m.cap(GROUND, 0.08, ATRIUM)

    # Low taupe masonry perimeter wall along west frontage (y = -23.0) & south side
    wy = -23.0
    m.box(2.0, wy, 0.08, 11.4, 0.42, 1.05, TAUPE, top=CREAM)
    # White ornamental wrought-iron fence atop the front atrium wall
    m.box(2.0, wy, 1.13, 11.2, 0.08, 0.95, IRON, top=IRON)
    if m.detail:
        for i in range(11):
            m.box(-3.2 + i*1.04, wy, 1.13, 0.07, 0.12, 0.95, IRON)

    # Tall arched west atrium entrance gateway on the north-west corner (Madero 305!)
    gx = -6.0
    # Twin gate piers with white pilasters & crowning urns
    for sx in (-1, 1):
        m.box(gx + sx*1.75, wy, 0.08, 0.92, 0.72, 4.15, TAUPE, top=WHITE)
        m.box(gx + sx*1.75, wy - 0.34, 0.08, 0.62, 0.16, 4.05, WHITE)
        finial(m, gx + sx*1.75, wy, 4.23, h=0.95, r=0.22)
    # Arched spandrel lintel over gate + curved white coping + stone cross
    m.box(gx, wy, 3.65, 3.2, 0.64, 0.95, TAUPE, top=WHITE)
    m.box(gx, wy, 4.60, 2.2, 0.68, 0.32, WHITE)
    cross(m, gx, wy, 4.92, h=0.95, w=0.56, t=0.12, tint=TAUPE_DARK)
    if m.detail:
        # White wrought-iron gate leaves inside portal
        for kx in (-0.9, -0.45, 0.0, 0.45, 0.9):
            m.box(gx + kx, wy, 0.12, 0.06, 0.08, 2.95, IRON)
        # Gate lantern & south side atrium wall
        m.light(gx + 2.35, wy - 0.5, 2.8, 4.5, "ffd492")

    # South side atrium return wall & ornamental white fence
    m.box(7.6, -15.5, 0.08, 0.42, 15.2, 1.05, TAUPE, top=CREAM)
    m.box(7.6, -15.5, 1.13, 0.08, 15.0, 0.95, IRON)

    # Signature shade tree in the south-west atrium corner (prominent in photo!)
    m.tree(6.2, -19.2, 0.10, 7.2, "live oak")


def build(m):
    build_nave(m)
    build_facade(m)
    build_tower(m)
    build_atrium(m)
