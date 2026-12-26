"""FORMM Studio and three set-back apartment levels, Calle 1B #325A, Campestre, Mérida.

Plan position, orientation (-17.2 deg) and stepped footprint follow two adjoining
Google Research Open Buildings v3 tile 8f5 polygons:
- 76HG298J+R84Q (front-west single-storey FORMM Studio wing, ~12.6 by 12.3 m)
- 76HG298J+R9G7 (deep east + rear 4-storey apartment block, ~31.8 by 13.4 m)
separated by a narrow interior courtyard slot (~2.2 m wide). Street entrance
details come from four contributor photographs; storey count (FORMM plus three
set-back apartment levels) and the small back courtyard come from the contributor.
Heights, balconies, glazing, low rooftop mechanical units and lighting are
estimates. Metres, with Calle 1B on -Y.
"""
from math import sin, cos
from art import circle, glass, metal, leaf, warm

PLACE = dict(
    name="FORMM Studio",
    at=[-89.61904719, 21.01705915],
    angle=-17.2,
    group="attraction",
    view=[-4.2, -3.8, 5.8, 19.7, 56, 32],
    detail=105,
    replace=[
        [
            [-7.70, 13.50], [5.69, 13.50], [5.69, -18.31],
            [-1.34, -18.31], [-1.38, -3.24], [-7.64, -3.24],
        ],
        [
            [-16.19, -2.10], [-4.07, -1.60], [-3.55, -13.38], [-15.67, -13.88],
        ],
    ],
    lot=dict(
        ground=[
            [-16.55, -22.6], [6.05, -22.6], [6.05, 18.4],
            [-8.05, 18.4], [-8.05, -1.5], [-16.55, -1.5],
        ],
        surface="lawn",
        driveway=dict(path=[[-9.5, -21.9], [-9.5, -22.5]], width=13.4, color="ccb9a0"),
    ),
)

WHITE = "f5f1e7"
CHALK = "e7e3d7"
EAVE = "d6d1c4"
ROOF = "e2ddd2"
STONE = "bab4a5"
EDGE = "8f8a7e"
SHADOW = "69665e"
DRIVE = "ccb9a0"
LINER = metal("262a2c")
TRIM = metal("43494a")
DOOR = glass("25473f")
MIST = glass("30554c")
DEPTH = glass("263e40")
PANE = glass("3a5154")
GLOW = warm("4b4a44")
ROOM = warm("464946")
ACCENT = warm("d0a16c")

# Floor levels: ground studio & base (0..3.35) + 3 set-back apartment levels (3.35..12.50)
Z0 = 0.08
Z1 = 3.35
Z2 = 6.40
Z3 = 9.45
Z4 = 12.50
PARAPET = 13.20


def block(m, x0, y0, x1, y1, bottom, top, paint, lid=None, underside=False):
    m.box((x0+x1)*.5, (y0+y1)*.5, bottom,
          x1-x0, y1-y0, top-bottom, paint, top=lid, bottom=underside)


def floor(m, x0, y0, x1, y1, h, paint):
    m.quad((x0, y0, h), (x1, y0, h), (x1, y1, h), (x0, y1, h), paint)


def concrete(m, a, b, z, top, width, n):
    """Jointed cast-in-place concrete wall with subtle panel variation."""
    plane = m.wall(a, b)
    length = plane.length
    plane.box(length*.5, z, length, width, top-z, EDGE, -width*.5)
    colors = ("b8b2a3", "bcb7ab", "b9b3a6", "bcb5a7", "b6b1a4")
    h = (top-z)*.5
    for j in range(2):
        for k in range(n):
            plane.panel((k+.5)*length/n, z+j*h+.015, length/n-.022, h-.026,
                        colors[(k+3*j)%5], .022)
    if m.detail:
        plane.box(length*.5, top-.05, length, width+.04, .06, STONE, -width*.5)
    return plane


def forecourt_and_yards(m):
    # Broad paved parking apron in front of FORMM Studio (west) + apartment entry (east).
    block(m, -16.15, -22.50, 5.65, -17.35, .02, .085, DRIVE)
    # Pale porcelain entry apron under the street fascia and tree court.
    block(m, -12.30, -17.35, -3.55, -13.95, .06, .12, "ded6c6")
    if m.detail:
        sand = ("d4c2a8", DRIVE, "d8c7ae", "cfc0a8", "c8b69d")
        for j in range(8):
            y = -22.45 + .62*j
            for k in range(20):
                x = -16.40 + 1.12*k + (0, .36, .72)[j%3]
                left, right = max(-16.12, x), min(x+1.08, 5.62)
                if right-left > .14:
                    floor(m, left, y, right, y+.58, .095, sand[(k*7+3*j)%5])
        for j in range(4):
            y = -17.28 + .82*j
            for k in range(9):
                x = -12.22 + .95*k
                floor(m, x, y, x+.92, y+.79, .132, ("e4ded0", "dbd6c9", "e3ded5")[(2*k+j)%3])

    # Narrow interior courtyard / lightwell slot between FORMM (west) and east wing.
    # Matches the ~2.2 m gap between 76HG298J+R84Q (x=-3.6) and 76HG298J+R9G7 (x=-1.35).
    floor(m, -3.62, -15.40, -1.32, -3.20, .095, "4f5b44")
    block(m, -3.55, -14.80, -1.42, -3.40, .06, .11, "5c6850")
    if m.detail:
        # Stepping stones running along the shaded courtyard slot.
        for j in range(9):
            y = -14.20 + j*1.18
            floor(m, -3.05, y, -1.95, y+.72, .125, "b8b0a0")

    # Small walled courtyard in the back (+Y behind the north facade at Y=13.50).
    floor(m, -7.65, 13.50, 5.65, 18.05, .085, "7a8759")
    block(m, -7.50, 13.50, 5.50, 15.45, .04, .11, "d2c9b8")
    if m.detail:
        for k in range(12):
            x = -7.38 + k*1.06
            floor(m, x, 13.60, x+1.01, 15.35, .122, ("ddd5c4", "d5cdbc", "e0d8c8")[k%3])

    # Perimeter walls following the stepped L-shaped property line.
    block(m, -16.18, -17.40, -15.96, -1.75, .03, 2.55, CHALK)
    block(m, -16.18, -1.95, -7.65, -1.75, .03, 2.55, CHALK)
    block(m, -7.72, -3.24, -7.52, 18.10, .03, 2.55, CHALK)
    block(m, -7.72, 17.90, 5.68, 18.10, .03, 2.55, CHALK)
    block(m, 5.48, -21.80, 5.68, 18.10, .03, 2.55, CHALK)


def formm_front_and_office(m):
    """Single-storey FORMM Studio wing on the front-west (76HG298J+R84Q)."""
    # Left concrete wall along Calle 1B forecourt + dark slatted side door.
    concrete(m, (-16.05, -17.32), (-12.20, -17.32), .04, 2.95, .28, 3)
    block(m, -12.40, -17.05, -12.20, -16.05, .05, 2.92, STONE)
    block(m, -16.02, -17.05, -15.65, -14.80, .05, 3.12, CHALK)

    # Long white street fascia above dark steel I-beam spanning FORMM's open tree court.
    block(m, -16.08, -17.38, -3.55, -16.98, 3.02, 4.18, WHITE, lid="faf5e9", underside=True)
    block(m, -16.09, -17.40, -3.54, -16.96, 2.77, 3.02, LINER, underside=True)
    if m.detail:
        for z in (2.76, 2.99):
            block(m, -16.11, -17.44, -3.52, -16.94, z, z+.04, TRIM, underside=True)
    # Return arms tying the white street fascia back to FORMM's office roof.
    block(m, -16.06, -16.98, -15.68, -13.90, 3.02, 4.18, WHITE, underside=True)
    block(m, -3.93, -16.98, -3.55, -13.90, 3.02, 4.18, WHITE, underside=True)
    block(m, -3.93, -16.98, -3.55, -13.90, 2.78, 3.02, LINER, underside=True)

    # Dark slatted side door just right of the left concrete wall.
    block(m, -12.20, -16.15, -11.45, -15.80, .12, 2.85, LINER)
    block(m, -12.26, -16.08, -11.45, -15.65, 2.85, 3.28, WHITE)
    if m.detail:
        for j in range(7):
            x = -12.15 + j*.098
            block(m, x, -16.18, x+.032, -16.15, .14, 2.77, TRIM)
        block(m, -11.58, -16.22, -11.54, -16.15, 1.08, 1.38, TRIM)

    # Concrete return wall on the right of FORMM's entrance, with three blank square
    # mounting plates (2-over-1) and the narrow dark gate separating FORMM from the east access.
    wall = concrete(m, (-3.62, -14.55), (-2.18, -21.25), .05, 3.05, .24, 4)
    for d, z in [(1.50, 1.88), (.80, 1.88), (.80, 1.18)]:
        wall.box(wall.length-d, z, .56, .06, .56, LINER, .065)
        if m.detail:
            wall.panel(wall.length-d, z+.05, .46, .46, metal("44413e"), .10)

    # Narrow dark gate at the outer south end of the concrete return wall.
    block(m, -2.04, -21.28, -0.95, -21.10, .06, 2.52, WHITE)
    gate = m.wall((-2.04, -21.29), (-0.95, -21.29))
    gate.panel(.545, .08, 1.02, 2.38, LINER)
    for k in range(2):
        gate.panel(.30 + .48*k, 1.02, .44, .80, glass("908e86"), .065)
    if m.detail:
        gate.box(.94, 1.01, .07, .05, .09, TRIM, .08)

    # Recessed FORMM entrance wall behind the open tree court.
    block(m, -11.48, -15.80, -8.50, -13.85, .08, Z1, WHITE)
    block(m, -8.50, -15.35, -6.18, -13.85, .08, Z1, WHITE, lid=EAVE)
    block(m, -6.34, -15.38, -6.06, -13.85, .08, Z1, WHITE)
    block(m, -4.02, -15.20, -3.60, -13.85, .09, Z1, CHALK)
    block(m, -6.06, -15.32, -4.02, -13.85, 2.92, Z1, WHITE, underside=True)

    # Recessed frameless double glass doors with translucent teal privacy band & metal pulls.
    block(m, -6.10, -14.65, -4.00, -13.75, .12, 2.95, SHADOW)
    block(m, -6.10, -14.96, -3.98, -14.58, .12, .16, STONE)
    f = m.wall((-6.06, -14.68), (-4.02, -14.68))
    f.panel(1.02, .16, 2.02, 2.72, DEPTH, .018)
    for j in range(2):
        s = .52 + j*1.00
        f.panel(s, .22, .96, 2.58, DOOR, .04)
        f.panel(s, .52, .95, 1.90, MIST, .055)
        f.panel(s, 2.46, .94, .31, GLOW, .068)
        if m.detail:
            x = .92 + j*.19
            f.box(x, 1.03, .032, .034, .44, metal("bbb9aa"), .165)
            for z in (1.08, 1.39):
                f.box(x, z, .042, .11, .045, TRIM, .105)
    f.box(1.02, .20, .025, .025, 2.62, TRIM, .076)
    for x in (.015, 2.025):
        f.box(x, .17, .04, .06, 2.70, LINER, .062)
    if m.detail:
        block(m, -6.26, -15.44, -6.16, -15.36, 1.31, 1.55, LINER)

    # White-edged planter bed for the leaning tree + planted border along return wall.
    block(m, -8.46, -16.52, -6.28, -15.36, .12, .21, "665442")
    block(m, -8.50, -16.58, -6.24, -16.48, .12, .30, WHITE)
    for x in (-8.50, -6.34):
        block(m, x, -16.48, x+.10, -15.38, .12, .30, CHALK)
    open_patch = [(-4.12, -17.45), (-3.05, -17.45), (-3.68, -14.62), (-3.95, -15.22)]
    m.prism(open_patch, .11, .16, "81785a")

    # Single-storey FORMM Studio main workspace roof (fills 76HG298J+R84Q: X=-16.0..-3.6, Y=-13.9..-1.9).
    block(m, -16.02, -13.90, -3.60, -1.90, Z0, Z1, WHITE, lid=ROOF)
    # Clean low parapet coping around FORMM's single-storey flat white roof.
    block(m, -16.04, -13.92, -3.58, -13.72, Z1, Z1+.42, WHITE)
    block(m, -16.04, -13.72, -15.84, -1.88, Z1, Z1+.42, WHITE)
    block(m, -15.84, -2.08, -3.58, -1.88, Z1, Z1+.42, WHITE)
    block(m, -3.78, -13.72, -3.58, -2.08, Z1, Z1+.42, WHITE)
    # Low frosted skylight + AC condensers on FORMM's flat roof.
    block(m, -11.40, -9.20, -8.60, -6.80, Z1, Z1+.32, EAVE, lid=glass("95a8a6"))
    if m.detail:
        for y in (-5.20, -3.90):
            block(m, -14.60, y, -13.70, y+.75, Z1, Z1+.55, STONE, lid=EAVE)

    # Glazed east wall of FORMM Studio looking straight into the narrow central courtyard slot.
    window_band(m, (-3.59, -12.90), (-3.59, -3.40), .45, 2.35, 5, (1, 3))
    # Rear glazed clerestory / courtyard windows at north end of FORMM Studio.
    window_band(m, (-14.80, -1.89), (-8.50, -1.89), 1.05, 1.75, 3, (1,))


def window_band(m, a, b, z, h, count, lit_bays=(), rail=False):
    """Modular glazing band with deterministic room lighting at both detail levels."""
    f = m.wall(a, b)
    pitch = f.length / count
    f.panel(f.length*.5, z-.04, f.length+.08, h+.08, LINER, .025)
    for k in range(count):
        x = (k+.5)*pitch
        pane = (DEPTH, PANE, DOOR)[k%3]
        f.panel(x, z, pitch-.05, h, pane, .046)
        if k in lit_bays:
            f.panel(x, z+.06, pitch-.12, h-.14, ROOM, .066)
        if m.detail:
            f.box(x-pitch*.5, z-.02, .04, .05, h+.04, TRIM, .072)
    f.box(f.length*.5, z-.08, f.length+.12, .14, .06, EAVE, .078)
    if rail:
        f.box(f.length*.5, z+.96, f.length+.06, .045, .045, LINER, .76)
        f.box(f.length*.5, z+.02, f.length+.06, .04, .04, LINER, .76)
        if m.detail:
            posts = max(3, count+1)
            for j in range(posts):
                px = j * f.length / (posts-1)
                f.box(px, z+.02, .035, .035, .96, TRIM, .76)
            f.panel(f.length*.5, z+.08, f.length, .84, glass("495e5c"), .74)


def apartment_building(m):
    """Deep east + rear 4-storey block (ground + 3 set-back apartment levels, 76HG298J+R9G7)."""
    # === LEVEL 0: Ground-floor base of the apartment building (z = 0.08 .. 3.35) ===
    # Front-east ground floor extends to Y=-18.25 (with recessed entry/garage apron on south face).
    block(m, -1.35, -18.25, 5.65, -3.24, Z0, Z1, CHALK, lid=ROOF)
    # Full-width rear ground floor (X=[-7.65, 5.65], Y=[-3.24, 13.48]).
    block(m, -7.65, -3.24, 5.65, 13.48, Z0, Z1, CHALK, lid=EAVE)
    # Parapet on the slight 2.4 m ground-floor projection in front of the set-back apartments.
    block(m, -1.38, -18.28, 5.68, -18.08, Z1, Z1+.36, WHITE)
    block(m, -1.38, -18.08, -1.18, -15.65, Z1, Z1+.36, WHITE)
    block(m, 5.48, -18.08, 5.68, -15.65, Z1, Z1+.36, WHITE)

    # South ground-floor apartment entry/parking portal + courtyard & rear courtyard glazing.
    block(m, -0.60, -18.28, 4.90, -17.55, .10, 2.75, LINER)
    if m.detail:
        for j in range(10):
            x = -0.42 + j*.52
            block(m, x, -18.30, x+.05, -18.26, .14, 2.70, TRIM)
    window_band(m, (-1.36, -4.20), (-1.36, -14.20), .45, 2.35, 5, (2,))
    window_band(m, (4.90, 13.49), (-6.90, 13.49), .35, 2.45, 6, (1, 4))

    # === LEVELS 1, 2, 3: Three set-back apartment levels (z = 3.35 .. 12.50) ===
    # Set back cleanly behind the street fascia (Y=-15.75 on east wing) and wrapping
    # full width from Y=-3.24 to Y=13.48 behind FORMM's single-storey roof.
    # Main stucco core behind recessed south and north balconies:
    block(m, -1.35, -14.80, 5.65, -3.24, Z1, Z4, WHITE, lid=False)
    block(m, -7.65, -2.50, 5.65, 12.55, Z1, Z4, WHITE, lid=False)

    # Framing vertical piers on south (east wing), central-court south face, and north rear face.
    block(m, -1.35, -15.75, -0.80, -14.78, Z1, Z4, WHITE)
    block(m, 5.10, -15.75, 5.65, -14.78, Z1, Z4, WHITE)
    block(m, -7.65, -3.24, -7.08, -2.48, Z1, Z4, WHITE)
    block(m, -7.65, 12.52, -7.08, 13.48, Z1, Z4, WHITE)
    block(m, -1.28, 12.52, -0.72, 13.48, Z1, Z4, CHALK)
    block(m, 5.10, 12.52, 5.65, 13.48, Z1, Z4, WHITE)

    levels = [
        (Z1, Z2, (1,),   (0, 2), (1, 4), (1,), (0,)),
        (Z2, Z3, (2,),   (1,),   (0, 3), (2,), (1,)),
        (Z3, Z4, (0, 2), (2,),   (2,),   (),   (0,)),
    ]
    for zb, zt, lit_s, lit_w, lit_n, lit_court, lit_side in levels:
        # Clean horizontal white slab edges across south, interior-court, and north terraces.
        block(m, -1.42, -15.82, 5.72, -14.75, zb, zb+.26, WHITE, lid=EAVE, underside=True)
        block(m, -7.70, -3.30, -1.35, -2.45, zb, zb+.26, WHITE, lid=EAVE, underside=True)
        block(m, -7.70, 12.50, 5.72, 13.55, zb, zb+.26, WHITE, lid=EAVE, underside=True)
        # Subtle shadow-reveal slab bands along the long east & west stucco flanks.
        block(m, 5.65, -15.75, 5.72, 13.48, zb, zb+.20, EAVE)
        block(m, -7.72, -3.24, -7.65, 13.48, zb, zb+.20, EAVE)

        # South balconies on east apartment wing.
        window_band(m, (-0.74, -14.82), (5.04, -14.82), zb+.32, 2.38, 3, lit_s, rail=True)
        # West windows overlooking the narrow central courtyard & FORMM's low roof.
        window_band(m, (-1.36, -3.80), (-1.36, -14.10), zb+.65, 1.95, 4, lit_w)
        # South-facing windows/balconies on the rear block looking over FORMM's single-storey roof.
        window_band(m, (-7.02, -2.52), (-1.45, -2.52), zb+.32, 2.38, 3, lit_court, rail=True)
        # North balconies overlooking the small back courtyard.
        window_band(m, (5.04, 12.57), (-0.66, 12.57), zb+.32, 2.38, 3, [b for b in lit_n if b < 3], rail=True)
        window_band(m, (-1.34, 12.57), (-7.02, 12.57), zb+.32, 2.38, 3, [b-3 for b in lit_n if b >= 3], rail=True)
        # Restrained high clerestory windows on east & west zero-lot-line walls.
        window_band(m, (5.66, 1.60), (5.66, 10.20), zb+1.45, 1.00, 3, lit_side)
        window_band(m, (-7.66, 10.20), (-7.66, 1.60), zb+1.45, 1.00, 3, ())

        if m.detail:
            for x in (1.18, 3.12):
                block(m, x, -15.65, x+.09, -14.90, zb+.26, zt, EAVE)
            for x in (-4.18, 2.18):
                block(m, x, 12.62, x+.09, 13.38, zb+.26, zt, EAVE)

    # === FLAT WHITE ROOF & LOW PARAPET (matches clean flat roof profile in overhead checks) ===
    block(m, -1.42, -15.82, 5.72, -3.24, Z4, Z4+.30, WHITE, lid=ROOF, underside=True)
    block(m, -7.70, -3.30, 5.72, 13.55, Z4, Z4+.30, WHITE, lid=ROOF, underside=True)
    # Continuous L-shaped white roof parapet.
    block(m, -1.42, -15.82, 5.72, -15.62, Z4+.30, PARAPET, WHITE)
    block(m, 5.52, -15.62, 5.72, 13.55, Z4+.30, PARAPET, WHITE)
    block(m, -7.70, 13.35, 5.52, 13.55, Z4+.30, PARAPET, WHITE)
    block(m, -7.70, -3.30, -7.50, 13.35, Z4+.30, PARAPET, WHITE)
    block(m, -7.50, -3.30, -1.42, -3.10, Z4+.30, PARAPET, WHITE)
    block(m, -1.42, -15.62, -1.22, -3.10, Z4+.30, PARAPET, WHITE)

    # Discreet low rooftop mechanical / AC condenser & water-tank clusters kept low inside parapet.
    block(m, 0.40, 2.20, 3.60, 4.40, Z4+.30, Z4+1.15, CHALK, lid=EAVE)
    if m.detail:
        for x, y in [
            (-5.40, 2.80), (-3.50, 2.80), (-1.40, 2.80),
            (-5.20, 8.20), (-3.10, 8.20), (1.80, 8.40),
            (1.40, -6.50), (3.20, -6.50), (1.60, -11.50),
        ]:
            block(m, x, y, x+.85, y+.70, Z4+.30, Z4+.85, STONE, lid=EAVE)


def fan(m, x, y, base, h, phase):
    colors = ("547447", "819048", "436242", "909b55")
    n = 10 if m.detail else 4
    for j in range(n):
        a = phase + j*2.39996
        dx, dy = cos(a), sin(a)
        spread = h*(.30 + .08*(j%4))
        w = .05*h
        z = base + h*(.62 + .16*(j%3))
        foot = (x, y, base)
        u, v = x+dx*spread*.5, y+dy*spread*.5
        left, right = (u-dy*w, v+dx*w, z*.96), (u+dy*w, v-dx*w, z)
        tip = (x+dx*spread, y+dy*spread, z-h*.20)
        m.quad(foot, right, tip, left, leaf(colors[j%4]))


def planting(m):
    # Leaning broadleaf tree rising through FORMM's open front court behind the steel beam.
    wood, bark = "73583c", "866747"
    nodes = [
        (-7.42, -16.00, .19), (-7.32, -16.02, .98), (-7.12, -15.99, 2.05),
        (-7.18, -16.11, 2.86), (-7.30, -16.19, 3.80), (-7.00, -16.01, 4.65),
    ]
    rings = [circle(x, y, .18-.017*i, 8 if m.detail else 5)
             for i, (x, y, z) in enumerate(nodes)]
    for i, (p, q) in enumerate(zip(nodes, nodes[1:])):
        m.sides(rings[i], p[2], rings[i+1], q[2], wood)
    limbs = [
        (2, (-7.92, -16.20, 3.50), (-8.45, -16.09, 4.22)),
        (2, (-6.38, -16.00, 3.54), (-5.65, -15.75, 3.82)),
        (3, (-6.75, -16.65, 3.92), (-6.40, -16.63, 4.50)),
        (3, (-7.62, -15.70, 4.35), (-7.84, -15.27, 4.92)),
        (4, (-6.58, -16.23, 4.62), (-6.08, -16.05, 5.02)),
    ]
    for i, a, b in limbs:
        m.beam(nodes[i], a, .08, wood, 5 if m.detail else 4, .058)
        m.beam(a, b, .062, bark, 5 if m.detail else 4, .025)

    canopy = [
        (-7.28, -15.81, 4.72, 1.32, 1.00, 1.10, "4a703e"),
        (-8.02, -16.01, 4.16, 1.10, .88, .90, "587e39"),
        (-6.42, -16.07, 4.14, 1.22, .78, .92, "4b7139"),
        (-7.04, -15.97, 5.26, 1.34, 1.18, 1.12, "65863b"),
        (-7.92, -15.69, 5.18, 1.12, .94, .88, "6d903f"),
        (-6.04, -15.89, 4.78, 1.16, .88, .96, "527e37"),
        (-6.52, -16.70, 4.92, 1.08, .78, .72, "638d46"),
        (-7.60, -16.53, 4.76, 1.18, .78, .62, "597f39"),
        (-5.40, -16.09, 4.08, .96, .72, .72, "54793f"),
        (-7.98, -16.17, 3.36, .84, .54, .68, "497338"),
        (-7.18, -16.09, 3.32, 1.08, .62, .80, "476c39"),
        (-6.42, -16.33, 3.02, .92, .52, .70, "466e39"),
        (-5.32, -16.01, 3.24, .72, .52, .60, "41683b"),
    ]
    for i, (x, y, z, u, v, w, hue) in enumerate(canopy):
        m.ellipsoid(x, y, z, u, v, w, leaf(hue), 7 if m.detail else 5, 5 if m.detail else 3, .58*i)
        if m.detail:
            a = i*2.399
            m.ellipsoid(x+.72*u*cos(a), y+.68*v*sin(a), z+.28*w,
                        .48*u, .44*v, .56*w, leaf(("6c8c40", "58783c", "769941")[i%3]), 5, 3, a)

    # Low planting around tree planter, along the concrete return wall & in the narrow central court.
    for x, y, h in [
        (-8.15, -16.10, .32), (-7.50, -16.30, .24), (-6.92, -16.20, .58),
        (-3.82, -15.70, 1.20), (-3.72, -16.35, .62), (-3.50, -17.00, .56),
        (-2.50, -12.60, .85), (-2.45, -8.50, .95), (-2.55, -5.00, .80),
    ]:
        fan(m, x, y, .21 if x < -6 else .15, h, x*.77)

    curb = [(-4.02, -17.48), (-3.15, -17.48), (-2.30, -20.85), (-3.02, -20.85)]
    m.prism(curb[::-1], .085, .155, "837a53")
    for k in range(5):
        fan(m, -3.52 + k*.20, -17.85 - k*.56, .16, [.52, .40, .58, .38, .48][k], k*.87)

    # Tall palms at FORMM's front-left (SW) corner + trees/palms in the small back courtyard.
    for x, y, h, kind in [
        (-14.75, -15.40, 8.80, "palm"),
        (-15.10, -16.30, 5.80, "palm"),
        # Small back courtyard (+Y = 15.6 .. 17.5)
        (-5.60, 16.65, 6.20, "tree"),
        (-1.40, 17.00, 7.20, "palm"),
        (3.30, 16.60, 5.80, "tree"),
        (4.55, 17.25, 4.50, "palm"),
    ]:
        m.tree(x, y, .085, h, kind)


def lighting(m):
    # Subtle warm architectural lighting at FORMM's fascia, entrance, central court & back courtyard.
    for x in (-10.80, -7.50, -4.60):
        block(m, x-.14, -17.16, x+.14, -17.06, 2.72, 2.77, ACCENT, underside=True)
        m.light(x, -17.05, 2.48, 3.1, "ffda99")
    for x, y, z, r, paint in [
        (-5.05, -15.35, 2.12, 3.6, "ffd590"),
        (-7.45, -16.25, .48, 2.6, "ffd299"),
        (-13.80, -17.60, .42, 4.4, "ffe0af"),
        (-3.00, -19.80, .40, 3.8, "ffca90"),
        (-2.45, -9.20, 1.20, 3.8, "ffd9a6"),
        (2.10, -18.50, 2.20, 3.4, "ffda99"),
        (-3.20, 15.80, 1.10, 4.4, "ffcf92"),
        (2.40, 15.80, 1.10, 4.4, "ffd8a6"),
    ]:
        m.light(x, y, z, r, paint)


def build(m):
    forecourt_and_yards(m)
    formm_front_and_office(m)
    apartment_building(m)
    planting(m)
    lighting(m)
