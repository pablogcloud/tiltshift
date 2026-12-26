"""Estoa de la Universidad de Monterrey (UDEM) · Santa Catarina, Nuevo León."""
from math import cos, pi, radians, sin

from art import clear_glass, glass, metal, pavers, silvered, turf, warm, window


# Origin sits in the central arched-portico garden court between the north and
# south stacked concrete clusters, 37.5 m west of the San Pedro boundary.
# Local +X points East, +Y points North; the modular architectural grid turns
# -37.5 degrees CCW from East (local u ESE, local v NNE).
ROT = radians(-37.5)
CA, SA = cos(ROT), sin(ROT)


def en(u, v):
    """Transform Estoa modular grid (u, v) to local (east, north)."""
    return (u*CA - v*SA, u*SA + v*CA)


def uv_rect(u, v, du, dv):
    hu, hv = du/2, dv/2
    return [en(u+su*hu, v+sv*hv) for su, sv in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


# Replacement footprints tightly cover the north and south clusters plus the
# small west access pavilion seen in the June 2023 height field.
NORTH_MASK = [
    en(-56.5, 8.0), en(-56.5, 21.0), en(-51.5, 21.0), en(-51.5, 49.0),
    en(-35.5, 49.0), en(-35.5, 41.0), en(-16.5, 41.0), en(-16.5, 60.0),
    en(-1.0, 60.0), en(-1.0, 44.0), en(14.0, 44.0), en(14.0, 24.0),
    en(5.0, 24.0), en(5.0, 10.0), en(-11.0, 10.0), en(-11.0, 5.5),
    en(-29.0, 5.5), en(-29.0, 20.0), en(-40.5, 20.0), en(-40.5, 8.0),
]

SOUTH_MASK = [
    en(-2.5, -45.5), en(38.5, -45.5), en(40.5, -22.5), en(30.5, -22.5),
    en(30.5, -19.5), en(-2.5, -19.5),
]

GROUND = [
    (3.5, -62.5), (21.5, -43.5), (40.5, 26.5), (38.5, 50.0),
    (25.0, 60.5), (-11.5, 73.5), (-34.5, 53.0), (-43.0, 41.5),
    (-37.5, 18.0), (-32.5, -36.0),
]


PLACE = dict(
    name='Estoa de la Universidad de Monterrey',
    at=[-100.42158, 25.66398],
    angle=0,
    group='building',
    view=[-1.5, 4.0, 14.0, 18.25, 61.0, -32.0],
    detail=105,
    replace=[NORTH_MASK, SOUTH_MASK],
    lot=dict(ground=GROUND, surface='plaza'),
)


# Palette from Iwan Baan's photographs on tatianabilbao.com:
# warm mauve-taupe board-formed concrete boxes, terracotta-brown retaining
# plinth, pale cast-in-place arched stoa porticos, olive-green roofs and beds.
CONCRETE = "b5a59c"
CONC_DARK = "9f8f86"
PLINTH = "8d7469"
PLINTH_TOP = "a38c81"
STOA = "e2ded7"
STOA_SHADE = "ccc6bd"
ROOF_GRAVEL = "cac4bb"
ROOF_GREEN = turf("678343")
BED_GREEN = turf("586f3b")
PLAZA = pavers("cac6be")
PATH = pavers("d7d3cb")
GLASS = silvered("314652")
DARK = glass("23323b")
RAIL = metal("34393e")
LOUVER = metal("dad8d2")
LIT_WARM = warm("e8be72")
LIT_COOL = window("9db3bc")
MULLION = "3d4349"


def ubox(m, u, v, z, du, dv, h, tint, top=None, bottom=False):
    x, y = en(u, v)
    m.box(x, y, z, du, dv, h, tint, angle=ROT, top=top, bottom=bottom)


def face_point(u, v, du, dv, side, s, inset=0.0):
    """Point along one face of a box in Estoa (u, v) coordinates.
    side: 0=-v (SW), 1=+u (SE), 2=+v (NE), 3=-u (NW). s in [-0.5, 0.5].
    """
    hu, hv = du/2, dv/2
    if side == 0:
        return u + s*du, v - hv + inset
    if side == 1:
        return u + hu - inset, v + s*dv
    if side == 2:
        return u - s*du, v + hv - inset
    return u - hu + inset, v - s*dv


def window_band(m, u, v, z0, du, dv, h, side, s0, s1, lit_mode=None, mullions=3):
    """Recessed architectural opening on one side of a concrete module."""
    # Wall outward normal in (u, v)
    out = ((0, -1), (1, 0), (0, 1), (-1, 0))[side]
    # Pane slightly outside face (+0.04) or recessed frame (+0.10 frame, +0.04 glass)
    u0, v0 = face_point(u, v, du, dv, side, s0, inset=-0.04)
    u1, v1 = face_point(u, v, du, dv, side, s1, inset=-0.04)
    p0 = (*en(u0, v0), z0)
    p1 = (*en(u1, v1), z0)
    p2 = (*en(u1, v1), z0 + h)
    p3 = (*en(u0, v0), z0 + h)
    pane = LIT_WARM if lit_mode == "warm" else (LIT_COOL if lit_mode == "cool" else GLASS)
    m.quad(p0, p1, p2, p3, pane)
    if m.detail:
        # Thin dark sill, head, and mullions
        for k in range(mullions + 1):
            t = k / mullions
            um = u0 + (u1 - u0)*t + out[0]*0.04
            vm = v0 + (v1 - v0)*t + out[1]*0.04
            xm, ym = en(um, vm)
            m.box(xm, ym, z0, 0.14, 0.14, h, MULLION, angle=ROT, top=False, bottom=False)
        # Head and sill reveal bars
        uc = (u0 + u1)/2 + out[0]*0.04
        vc = (v0 + v1)/2 + out[1]*0.04
        span = abs(s1 - s0) * (du if side in (0, 2) else dv)
        bw, bd = (span + 0.18, 0.16) if side in (0, 2) else (0.16, span + 0.18)
        xc, yc = en(uc, vc)
        m.box(xc, yc, z0 - 0.08, bw, bd, 0.12, CONC_DARK, angle=ROT, bottom=False)
        m.box(xc, yc, z0 + h - 0.04, bw, bd, 0.14, CONC_DARK, angle=ROT, bottom=False)


def module(m, u, v, z0, du, dv, top_z, green=False, louvers=False,
           loggia=None, openings=()):
    """One board-formed concrete volume with recessed parapet roof and glazing."""
    h = top_z - z0
    parapet = 0.65
    body_h = max(1.0, h - parapet)
    roof_tint = ROOF_GREEN if green else ROOF_GRAVEL
    # Main concrete volume
    ubox(m, u, v, z0, du, dv, body_h, CONCRETE, top=roof_tint)
    # Recessed rooftop parapet rim (detail) or clean raised rim (far)
    if m.detail:
        pw = 0.42
        ubox(m, u, v - dv/2 + pw/2, z0 + body_h, du, pw, parapet, CONCRETE, top=CONC_DARK)
        ubox(m, u, v + dv/2 - pw/2, z0 + body_h, du, pw, parapet, CONCRETE, top=CONC_DARK)
        ubox(m, u - du/2 + pw/2, v, z0 + body_h, pw, dv - 2*pw, parapet, CONCRETE, top=CONC_DARK)
        ubox(m, u + du/2 - pw/2, v, z0 + body_h, pw, dv - 2*pw, parapet, CONCRETE, top=CONC_DARK)
        # Horizontal floor-line reveal seam halfway up tall boxes
        if body_h > 6.5:
            z_mid = z0 + body_h * 0.52
            ubox(m, u, v, z_mid, du + 0.08, dv + 0.08, 0.14, CONC_DARK, top=False)
    else:
        ubox(m, u, v, z0 + body_h, du, dv, parapet, CONCRETE, top=roof_tint)

    # Rooftop mechanical louver screen (as seen in Iwan Baan aerial)
    if louvers:
        lw, ld, lh = min(du*0.52, 6.2), min(dv*0.42, 4.4), 1.55
        ubox(m, u, v, z0 + body_h, lw, ld, lh, LOUVER, top=ROOF_GRAVEL)
        if m.detail:
            ubox(m, u + lw*0.18, v, z0 + body_h + 0.1, lw*0.55, ld*0.62, lh - 0.2,
                 "7f858a", top=False)

    # Deep recessed corner loggia / open upper terrace (signature Estoa feature)
    if loggia is not None:
        side, lz, lh, llit = loggia
        window_band(m, u, v, lz, du, dv, lh, side, -0.34, 0.34, lit_mode=llit, mullions=4)

    # Facade openings
    for side, oz, oh, s0, s1, llit, mulls in openings:
        window_band(m, u, v, oz, du, dv, oh, side, s0, s1, lit_mode=llit, mullions=mulls)


def stoa_frame(m, u1, v1, u2, v2, z0, h=4.4, arch_drop=1.05):
    """Tatiana Bilbao's signature pale concrete arched portico frame."""
    x1, y1 = en(u1, v1)
    x2, y2 = en(u2, v2)
    dx, dy = x2 - x1, y2 - y1
    span = (dx*dx + dy*dy) ** 0.5
    if span < 0.5:
        return
    # Angle of span vector
    from math import atan2
    ang = atan2(dy, dx)
    w = 0.42  # column / beam thickness
    # End square columns
    m.box(x1, y1, z0, w, w, h, STOA, angle=ang, bottom=False)
    m.box(x2, y2, z0, w, w, h, STOA, angle=ang, bottom=False)
    # Top lintel beam
    mx, my = (x1 + x2)/2, (y1 + y2)/2
    m.box(mx, my, z0 + h - 0.52, span + w, w, 0.52, STOA, angle=ang, top=STOA)
    # Curved haunches springing from each column into the horizontal lintel
    if m.detail:
        steps = 4
        haunch_l = min(span * 0.32, 2.3)
        for end_s in (-1, 1):
            for i in range(steps):
                t0 = i / steps
                t1 = (i + 1) / steps
                # Quarter-ellipse arch profile under beam
                r0 = haunch_l * t0
                r1 = haunch_l * t1
                z_a0 = z0 + h - 0.52 - arch_drop * ((1 - t0*t0) ** 0.5)
                z_a1 = z0 + h - 0.52 - arch_drop * ((1 - t1*t1) ** 0.5)
                # Offset along beam from end column
                d0 = (span/2 - r0) * end_s
                d1 = (span/2 - r1) * end_s
                # Build thin haunch spandrel box approximating the curve
                dm = (d0 + d1)/2
                seg_l = abs(d1 - d0) + 0.02
                zm = min(z_a0, z_a1)
                zh = (z0 + h - 0.52) - zm
                if zh > 0.08:
                    ux = mx + dm * cos(ang)
                    uy = my + dm * sin(ang)
                    m.box(ux, uy, zm, seg_l, w*0.92, zh, STOA_SHADE,
                          angle=ang, top=False, bottom=False)


def build_site_plaza(m):
    """Flat paved upper terrace deck, planted native beds, and sunken courts."""
    # Main flat plaza slab under the entire Estoa envelope (under 15 cm high at edges)
    m.cap(GROUND, 0.08, PLAZA)

    # Terracotta-brown semi-underground concrete plinth beneath the north cluster
    # (bridges the 2017 excavation pit up to the main campus plaza deck level).
    plinth_n = [
        en(-54.5, 8.5), en(-41.0, 8.5), en(-41.0, 6.5), en(-10.0, 6.5),
        en(-10.0, 10.8), en(4.2, 10.8), en(13.4, 24.5), en(13.4, 44.5),
        en(-2.0, 59.0), en(-16.5, 59.0), en(-35.5, 48.0), en(-51.0, 48.0),
        en(-54.5, 22.0),
    ]
    m.prism(plinth_n, 0.08, 3.85, PLINTH, cap=PATH)

    # Ground-level glazed student lobbies & entrances cut into the north plinth
    # (matches Iwan Baan photo estoa-04.jpg with warm interior glow!)
    lobby_bays = [
        (-21.0, 6.5, 11.0, 0, "warm"),
        (-3.0, 10.8, 9.2, 0, "warm"),
        (13.4, 31.0, 7.5, 1, None),
        (-48.0, 8.5, 8.5, 0, None),
    ]
    for lu, lv, lspan, side, llit in lobby_bays:
        if side == 0:
            window_band(m, lu, lv + 0.6, 0.25, lspan, 1.2, 3.15, 0, -0.46, 0.46,
                        lit_mode=llit, mullions=4)
            if llit == "warm":
                lx, ly = en(lu, lv - 0.8)
                m.light(lx, ly, 3.1, 6.5, "ffd18a")
        else:
            window_band(m, lu - 0.6, lv, 0.25, 1.2, lspan, 3.15, 1, -0.46, 0.46,
                        lit_mode=llit, mullions=3)

    # Low stepped terrace plinth under the south cluster (campus plaza level)
    plinth_s = [
        en(-2.0, -45.0), en(38.0, -45.0), en(39.8, -23.0), en(-2.0, -20.0),
    ]
    m.prism(plinth_s, 0.08, 1.45, PLINTH, cap=PATH)

    # Central stepped garden terrace and landscaped native-plant islands
    # between North Cluster and South Cluster (visible in estoa-02.jpg)
    beds = [
        ((-12.0, -10.5), 14.0, 9.0),
        ((-28.0, -3.5), 15.0, 10.5),
        ((6.0, -8.5), 11.5, 7.5),
        ((15.5, 4.5), 10.5, 8.5),
        ((-36.0, -16.5), 11.0, 8.0),
    ]
    for (bu, bv), bw, bd in beds:
        ubox(m, bu, bv, 0.08, bw, bd, 0.42, CONC_DARK, top=BED_GREEN)

    # Two sunken lightwells with warm golden lower-level glow and dark guardrails
    # (matches estoa-03.jpg!)
    wells = [(-17.5, -1.5, 6.2, 4.8), (1.0, -14.0, 5.4, 4.4)]
    for wu, wv, ww, wd in wells:
        ubox(m, wu, wv, 0.09, ww, wd, 0.16, LIT_WARM, top=LIT_WARM)
        wx, wy = en(wu, wv)
        m.light(wx, wy, 1.1, 5.5, "ffcb74")
        if m.detail:
            # Thin dark metal safety guardrail rim around each sunken lightwell
            for su, sv, rw, rd in (
                (wu, wv - wd/2, ww, 0.12), (wu, wv + wd/2, ww, 0.12),
                (wu - ww/2, wv, 0.12, wd), (wu + ww/2, wv, 0.12, wd),
            ):
                ubox(m, su, sv, 0.25, rw, rd, 0.95, RAIL, top=RAIL)

    # Broad pedestrian steps linking the lower north deck and central plaza
    if m.detail:
        for i in range(6):
            ubox(m, -14.0, 4.2 - i*0.65, 0.08, 12.0, 0.65, 3.55 - i*0.56, PATH, top=PATH)


def build_north_cluster(m):
    """Nine interlocking stacked board-formed concrete boxes over the north plinth."""
    z0 = 3.85

    # 1. NW Upper Cube (protruding NNW toward Morones Prieto)
    module(m, -43.0, 41.0, z0, 13.5, 12.5, 18.2,
           openings=[
               (0, 10.2, 3.6, -0.35, 0.25, None, 3),
               (2, 10.2, 3.6, -0.30, 0.35, "cool", 3),
               (3, 5.2, 3.4, -0.30, 0.30, None, 3),
           ])

    # 2. NW-Central Bridge Block (elevated over pillared stoa undercroft)
    module(m, -33.5, 30.0, z0 + 3.4, 15.0, 14.0, 17.6,
           openings=[
               (0, 10.0, 3.6, -0.36, 0.36, None, 4),
               (2, 10.0, 3.6, -0.36, 0.36, None, 4),
               (3, 10.0, 3.4, -0.28, 0.28, "warm", 3),
           ])
    # Undercroft concrete columns beneath NW-Central bridge
    for cu in (-39.5, -33.5, -27.5):
        for cv in (24.5, 35.5):
            ubox(m, cu, cv, z0, 0.85, 0.85, 3.45, STOA)

    # 3. Projecting West Wing (distinct yellow block at west edge in 2023 survey)
    module(m, -48.0, 14.5, z0, 14.0, 10.5, 15.2, green=True,
           openings=[
               (0, 8.8, 3.4, -0.35, 0.35, "cool", 3),
               (3, 8.8, 3.4, -0.32, 0.32, None, 3),
               (2, 5.0, 3.2, -0.30, 0.30, None, 3),
           ])

    # 4. Southwest Tall Finger (faces central stoa courtyard)
    module(m, -21.0, 14.5, z0, 12.5, 15.5, 16.4,
           loggia=(0, 9.6, 4.2, "warm"),
           openings=[
               (3, 5.2, 3.6, -0.35, 0.35, None, 3),
               (1, 5.2, 3.6, -0.30, 0.30, "warm", 3),
           ])

    # 5. Central Hub (highest core with rooftop louver screen & recessed patio)
    module(m, -18.5, 31.5, z0, 16.5, 15.0, 18.8, louvers=True,
           openings=[
               (2, 11.4, 3.8, -0.36, 0.36, None, 4),
               (0, 11.4, 3.8, -0.30, 0.30, None, 3),
           ])

    # 6. Northeast Tall Finger
    module(m, -8.5, 50.5, z0, 13.0, 16.5, 16.8,
           openings=[
               (1, 9.4, 3.6, -0.36, 0.36, None, 4),
               (2, 9.4, 3.6, -0.32, 0.32, "cool", 3),
               (3, 5.2, 3.4, -0.35, 0.35, None, 3),
           ])

    # 7. East Main Block (overlooking east campus promenade, rooftop louvers)
    module(m, -4.5, 34.5, z0, 15.0, 16.0, 17.9, louvers=True,
           loggia=(1, 10.6, 4.2, None),
           openings=[
               (1, 5.4, 3.6, -0.38, 0.38, "warm", 4),
               (2, 10.6, 3.6, -0.32, 0.32, None, 3),
           ])

    # 8. South-Central Prow (brightest ~19.2 m peak in 2023 survey, frames courtyard)
    module(m, -3.0, 18.5, z0, 13.5, 14.5, 19.2,
           loggia=(0, 11.4, 4.5, None),
           openings=[
               (0, 5.5, 3.8, -0.36, 0.36, "warm", 4),
               (1, 11.4, 4.2, -0.32, 0.32, "cool", 3),
               (3, 11.4, 3.8, -0.30, 0.30, None, 3),
           ])

    # 9. Southeast Green-Roof Terrace Wing (visible in right foreground of estoa-01.jpg)
    module(m, 7.5, 31.0, z0 - 0.5, 11.5, 11.5, 10.6, green=True,
           openings=[
               (0, 4.6, 3.5, -0.38, 0.38, "warm", 4),
               (1, 4.6, 3.5, -0.36, 0.36, None, 4),
           ])


def build_south_cluster(m):
    """Lower interlocking south pavilion cluster (8.5-11.2 m) beside campus plaza."""
    z0 = 1.45

    # S1. SE Corner Tall Cube (highest ~11.2 m south peak, rooftop mechanical screen)
    module(m, 31.5, -37.5, z0, 12.0, 12.0, 11.2, louvers=True,
           openings=[
               (0, 5.4, 3.4, -0.34, 0.34, "warm", 3),
               (1, 5.4, 3.4, -0.34, 0.34, None, 3),
               (0, 1.9, 2.8, -0.32, 0.32, None, 3),
           ])

    # S2. East Mid Cube
    module(m, 27.5, -26.0, z0, 11.5, 10.8, 9.3,
           openings=[
               (1, 4.2, 3.2, -0.34, 0.34, "cool", 3),
               (2, 4.2, 3.2, -0.32, 0.32, None, 3),
           ])

    # S3. Southwest Cube
    module(m, 19.0, -37.5, z0, 12.5, 11.5, 9.7,
           openings=[
               (0, 4.4, 3.2, -0.36, 0.36, None, 4),
               (0, 1.8, 2.2, -0.28, 0.28, "warm", 3),
           ])

    # S4. North-Central Cube (faces central arched stoa court)
    module(m, 15.5, -26.0, z0, 12.0, 10.8, 8.9,
           openings=[
               (2, 4.0, 3.2, -0.36, 0.36, "warm", 4),
               (3, 4.0, 3.0, -0.30, 0.30, None, 3),
           ])

    # S5. Northwest Green-Roof Cube
    module(m, 4.8, -27.5, z0, 11.5, 11.5, 8.4, green=True,
           openings=[
               (2, 3.6, 3.0, -0.34, 0.34, None, 3),
               (3, 3.6, 3.0, -0.34, 0.34, "cool", 3),
           ])

    # S6. East Green-Roof Low Terrace (seen clearly in estoa-01.jpg & estoa-02.jpg)
    module(m, 35.5, -28.0, z0, 8.2, 9.2, 6.2, green=True,
           openings=[
               (1, 2.2, 2.8, -0.36, 0.36, None, 3),
               (2, 2.2, 2.8, -0.32, 0.32, None, 3),
           ])

    # S7. SW Sloped/Stepped Green-Roof Entry Wedge facing the western plaza
    # (visible in foreground of estoa-01.jpg and estoa-02.jpg)
    ubox(m, 5.0, -39.0, z0, 12.0, 10.5, 4.5, CONCRETE, top=ROOF_GREEN)
    ubox(m, 2.5, -41.0, z0, 8.0, 7.5, 3.1, CONC_DARK, top=ROOF_GREEN)
    window_band(m, 5.0, -39.0, z0 + 0.5, 12.0, 10.5, 2.8, 0, -0.36, 0.36,
                lit_mode="warm", mullions=3)


def build_stoa_porticos(m):
    """Signature intersecting pale-concrete arched portico frames across the court."""
    # Central courtyard arched pergola network between North and South clusters
    # (crisscrossing X-shaped and linear white arched beams visible in estoa-02.jpg)
    frames = [
        # Main diagonal pergola spines crossing the garden court
        ((-28.0, 1.5), (-14.0, 1.5)),
        ((-14.0, 1.5), (0.0, 1.5)),
        ((0.0, 1.5), (14.0, 1.5)),
        ((-21.0, -7.5), (-7.0, -7.5)),
        ((-7.0, -7.5), (7.0, -7.5)),
        ((7.0, -7.5), (20.0, -7.5)),
        # Cross-bars forming the open-air stoa bays
        ((-14.0, 1.5), (-14.0, -12.0)),
        ((0.0, 1.5), (0.0, -14.0)),
        ((14.0, 1.5), (14.0, -12.0)),
        # Western entry stoa frames stepping down toward the entrance plaza
        ((-36.0, -8.0), (-24.0, -18.0)),
        ((-24.0, -18.0), (-12.0, -28.0)),
        ((-36.0, -18.0), (-26.0, -18.0)),
    ]
    for (u1, v1), (u2, v2) in frames:
        stoa_frame(m, u1, v1, u2, v2, 0.08, h=4.5, arch_drop=1.05)

    # Courtyard warm pathway lights under the arched stoa beams
    for lu, lv in ((-14.0, -3.5), (0.0, -3.5), (11.0, -3.5), (-22.0, -14.0)):
        lx, ly = en(lu, lv)
        m.light(lx, ly, 3.8, 7.0, "ffd798")

    # Small west plaza access pavilion (visible on west edge of estoa-02.jpg)
    ubox(m, -39.0, -2.5, 0.08, 7.5, 5.2, 3.4, STOA, top=ROOF_GRAVEL)
    window_band(m, -39.0, -2.5, 0.35, 7.5, 5.2, 2.5, 1, -0.38, 0.38,
                lit_mode="warm", mullions=3)


def build_trees(m):
    """Native Monterrey courtyard & promenade trees matching Iwan Baan's aerial."""
    trees = [
        # Central courtyard trees
        (-24.0, -2.0, 7.0), (-11.0, -9.5, 7.5), (-3.0, -2.0, 6.8),
        (8.0, -9.0, 7.2), (17.0, 3.5, 6.5), (-31.0, -15.0, 6.8),
        # East promenade border trees
        (24.0, 10.0, 7.2), (26.0, -5.0, 7.0), (20.0, -42.0, 6.5),
        # West entry grove
        (-36.0, 22.0, 7.0), (-26.5, -22.5, 6.5),
    ]
    for tu, tv, th in trees:
        tx, ty = en(tu, tv)
        m.tree(tx, ty, 0.45, th, "live oak")


def build(m):
    build_site_plaza(m)
    build_north_cluster(m)
    build_south_cluster(m)
    build_stoa_porticos(m)
    build_trees(m)
