"""Torre BH Lifework · Blvd. Antonio L. Rodríguez 3054, Santa María, Monterrey."""
from math import cos, pi, sin
from art import curtain, glass, lit, metal, pavers, silvered, warm


PLACE = dict(
    name='Torre BH Lifework',
    at=[-100.38584294, 25.67133285],
    angle=-18.4,
    group='building',
    view=[0.0, 10.0, 68.0, 17.5, 58.0, -32.0],
    detail=90,
    replace=[[[-20.8, -23.0], [20.0, -23.0], [20.0, 20.2], [18.0, 20.2], [18.0, 50.4], [-20.8, 50.4]]],
    lot={'ground': [[-21.2, -23.4], [20.4, -23.4], [20.4, 20.8], [18.4, 20.8], [18.4, 50.9], [-21.2, 50.9]],
         'surface': 'plaza'},
    anchor=[5.0, -5.0, 140.0],
)


CHARCOAL = metal("242a30")
GUNMETAL = metal("363f47")
SILVER_METAL = metal("8e9ba4")
CONCRETE = "8e908e"
CONCRETE_LT = "b5b6b2"
WOOD = "966f4a"
DARK = "1a2026"
SILVER_GLASS = silvered("5a7183")
WEST_CURTAIN = curtain("466175")
EAST_CURTAIN = curtain("263949")
EAST_GLASS = glass("1e303e")
LOBBY_GLOW = warm("cca876")
OFFICE_LIT = (warm("c5b69a"), warm("dbe0d8"))
OFFICE_DARK = (glass("1c2e3d"), glass("243848"), glass("2b4355"))

LOBBY_H = 10.6
GARAGE_H = 45.5
TOP_WEST = 136.4
TOP_EAST = 140.0
FLOOR = 3.74


def curved_east_ring(inset=0.0):
    # East blade with smoothly faceted/curved southeast corner facing Blvd. Antonio L. Rodríguez.
    x0 = -3.6 + inset
    x1 = 19.4 - inset
    y0 = -20.0 + inset
    y1 = 19.4 - inset
    r = max(1.0, 8.2 - inset)
    cx, cy = x1 - r, y0 + r
    pts = [(x0, y0), (cx, y0)]
    steps = 5
    for i in range(1, steps):
        a = -pi / 2 + (pi / 2) * i / steps
        pts.append((cx + r * cos(a), cy + r * sin(a)))
    pts.extend([(x1, cy), (x1, y1), (x0, y1)])
    return pts


def motor_lobby(m):
    # Ground arrival plinth and double-height glazed motor lobby with warm wood-slat core.
    m.box(-0.5, -0.5, 0, 39.2, 39.0, 0.35, pavers("686b6d"), top=pavers("7d8082"))
    # Recessed lobby glazing behind columns on south & west.
    m.box(-0.5, -1.0, 0.35, 34.4, 34.0, LOBBY_H - 0.35, EAST_GLASS, top=False)
    # Warmly illuminated double-height lobby & mezzanine interior backing (bh_plate_1.jpg).
    m.box(1.5, -17.6, 0.6, 26.0, 0.6, 4.6, LOBBY_GLOW)
    m.box(2.5, -17.6, 5.8, 22.0, 0.6, 3.8, warm("c19c6c"))
    m.box(-17.4, -4.0, 0.6, 0.6, 20.0, 4.4, warm("b8986b"))
    # Mezzanine slab ribbon across the lobby glass.
    m.box(1.0, -18.0, 5.25, 31.0, 1.2, 0.55, CHARCOAL)

    # Signature cantilevered timber-soffit motor-lobby canopy on Y-shaped dark steel piers.
    m.box(0.5, -20.4, 6.2, 24.5, 4.8, 0.25, WOOD, bottom=True)
    m.box(0.5, -20.4, 6.45, 24.8, 5.1, 0.52, CHARCOAL, top="464c52")
    # Y-shaped dark steel columns supporting the canopy (bh_plate_1.jpg).
    for x in (-8.4, -1.2, 6.0, 11.4):
        m.box(x, -21.2, 0.35, 0.52, 0.52, 3.2, CHARCOAL)
        if m.detail:
            m.box(x - 0.5, -21.2, 3.55, 0.4, 0.42, 2.7, CHARCOAL)
            m.box(x + 0.5, -21.2, 3.55, 0.4, 0.42, 2.7, CHARCOAL)
        else:
            m.box(x, -21.2, 3.55, 0.72, 0.48, 2.7, CHARCOAL)
    # Subtle warm downlights under the canopy and along entry steps.
    for x in (-5.5, 2.0, 9.5):
        m.light(x, -20.8, 5.9, 9.5, "ffd498")
    if m.detail:
        for i in range(4):
            m.box(8.5, -18.4 - i * 0.55, 0.35 + i * 0.14, 11.0, 0.52, 0.14, "6d7174")
        # Perimeter planters along the arrival forecourt, clear of the drop-off lane.
        for x in (-15.8, -12.4, 15.2):
            m.box(x, -20.6, 0, 2.8, 1.8, 0.55, CHARCOAL, top="5a7449")
            m.tree(x, -20.6, 0.55, 4.2)


def west_silver_blade(m):
    # Offset recessed western blade in cool silver-blue reflective glass (bh_eb.jpg left).
    # Runs x=-19.4..-3.8, y=-18.0..+19.4, stepping cleanly behind the east curved blade.
    m.box(-11.6, 0.7, LOBBY_H, 15.6, 37.4, TOP_WEST - LOBBY_H, WEST_CURTAIN, top="6d7b85")
    # Thin silver reflective glass outer skin on south and west faces.
    m.box(-11.6, -18.04, LOBBY_H, 15.5, 0.12, TOP_WEST - LOBBY_H, SILVER_GLASS)
    m.box(-19.44, 0.7, LOBBY_H, 0.12, 37.3, TOP_WEST - LOBBY_H, SILVER_GLASS)
    # Signature projecting thin upper fin rising above the west roof parapet (bh_eb.jpg).
    m.box(-11.6, -18.0, TOP_WEST, 15.6, 0.55, 2.4, SILVER_GLASS, top=SILVER_METAL)
    m.box(-19.3, 0.7, TOP_WEST, 0.45, 37.4, 2.1, SILVER_METAL)

    # Fine horizontal spandrel bands; curtain shader provides sparse varied corporate night lights.
    floors = int((TOP_WEST - LOBBY_H) / FLOOR)
    for f in range(floors):
        z = LOBBY_H + f * FLOOR
        if m.detail or f % 2 == 0:
            m.box(-11.6, -18.08, z, 15.6, 0.14, 0.28, SILVER_METAL)
            m.box(-19.48, 0.7, z, 0.14, 37.4, 0.28, SILVER_METAL)
    if m.detail:
        for i in range(1, 5):
            x = -19.4 + i * (15.6 / 5)
            m.box(x, -18.07, LOBBY_H, 0.12, 0.14, TOP_WEST - LOBBY_H, GUNMETAL)
        for i in range(1, 9):
            y = -18.0 + i * (37.4 / 9)
            m.box(-19.47, y, LOBBY_H, 0.14, 0.12, TOP_WEST - LOBBY_H, GUNMETAL)


def east_curved_blade(m):
    # Bold forward-stepping eastern blade with curved SE corner and dark charcoal spandrel ribbons.
    ring = curved_east_ring(0.0)
    m.prism(ring, LOBBY_H, TOP_EAST - 5.2, EAST_CURTAIN, cap="4d575e")
    # Recessed deep vertical shadow slot separating the west and east blades.
    m.box(-3.75, -18.9, LOBBY_H, 0.85, 2.2, TOP_WEST - LOBBY_H, DARK)

    # Strong dark gunmetal horizontal spandrel ribbons wrapping the curved SE blade.
    floors = int((TOP_EAST - 5.2 - LOBBY_H) / FLOOR)
    walls = m.walls(ring)
    for k, w in enumerate(walls):
        length = w.length
        # Skip interior west junction wall where it meets the west blade except the exposed south reveal.
        if k == len(walls) - 1:
            continue
        for f in range(floors):
            z = LOBBY_H + f * FLOOR
            if m.detail or f % 2 == 0:
                w.panel(length * 0.5, z, length + 0.1, 0.56, CHARCOAL, 0.14)
        if m.detail and length > 4.0:
            n_mull = max(2, round(length / 3.4))
            for j in range(1, n_mull):
                w.panel(j * length / n_mull, LOBBY_H, 0.14, TOP_EAST - 5.2 - LOBBY_H, GUNMETAL, 0.11)

    # Solid dark charcoal eastern/northeastern vertical service core spine (bh_eb.jpg right).
    m.box(17.5, 9.6, 0.35, 4.4, 19.8, TOP_EAST - 0.35, CHARCOAL, top="464d52")
    if m.detail:
        for f in range(34):
            m.box(19.76, 9.6, 6.0 + f * FLOOR, 0.14, 1.4, 1.6, DARK)

    # Sculpted curved crown screen and planted sky-garden terrace (bh_plate_3.jpg).
    z_cr = TOP_EAST - 5.2   # 134.8 m
    m.prism(ring, z_cr, TOP_EAST, EAST_GLASS, cap=False)
    m.prism(curved_east_ring(0.55), z_cr, TOP_EAST - 0.5, CHARCOAL, cap="4e585f")
    for k, w in enumerate(m.walls(ring)):
        if k == len(walls) - 1:
            continue
        w.panel(w.length * 0.5, TOP_EAST - 0.55, w.length + 0.1, 0.55, SILVER_METAL, 0.16)
    # Recessed rooftop penthouse & signature green planted rooftop garden (bh_plate_3.jpg).
    m.box(-2.0, 4.0, z_cr, 18.0, 14.0, 4.4, GUNMETAL, top="596268")
    m.box(4.5, -10.5, z_cr, 14.0, 10.0, 0.5, CHARCOAL, top="5d7c4c", bottom=False)
    if m.detail:
        for x, y in ((1.0, -11.5), (6.5, -11.5), (10.5, -8.0), (2.5, -7.5)):
            m.tree(x, y, z_cr + 0.5, 4.8)
    # Subtle red aviation lights at the crown.
    for x, y, z in ((18.8, 18.8, TOP_EAST + 0.2), (-18.8, -17.5, TOP_WEST + 2.5)):
        m.light(x, y, z, 2.2, "ff5a44", True)


def north_parking_garage(m):
    # Contiguous 12-level north structured parking garage (y=+19.4..+50.2, height 45.5 m)
    # matching the June 2023 Temporal return and VFO precast concrete parking cladding.
    m.box(-1.2, 34.8, 0, 37.2, 30.8, GARAGE_H, DARK, top=pavers("989b99"))
    # Precast concrete horizontal spandrel ribbons across all 12 parking levels.
    levels = 12
    pitch = GARAGE_H / levels
    for i in range(levels + 1):
        z = i * pitch
        h = 1.45 if i < levels else 1.15
        if m.detail or i % 2 == 0 or i == levels:
            m.box(-1.2, 34.8, z, 37.6, 31.2, h, CONCRETE_LT if i == levels else CONCRETE, top=CONCRETE_LT if i == levels else False)
    if m.detail:
        # Vertical precast structural piers along west, east, and north garage facades.
        for y in (23.5, 29.2, 35.0, 40.8, 46.5):
            m.box(-19.95, y, 0, 0.55, 0.85, GARAGE_H, CONCRETE_LT)
            m.box(17.55, y, 0, 0.55, 0.85, GARAGE_H, CONCRETE_LT)
        for x in (-15.0, -8.0, -1.0, 6.0, 13.0):
            m.box(x, 50.35, 0, 0.85, 0.55, GARAGE_H, CONCRETE_LT)

    # Level 12-14 executive amenity deck atop the parking garage (gym/business center terrace).
    z_deck = GARAGE_H + 1.15
    m.box(-1.2, 26.0, z_deck, 24.0, 8.5, 3.8, EAST_GLASS, top=CHARCOAL)
    m.box(-1.2, 30.28, z_deck + 0.4, 18.0, 0.14, 2.8, warm("c6a87d"))
    m.box(-1.2, 41.5, z_deck, 28.0, 13.0, 0.45, CONCRETE_LT, top="698256", bottom=False)
    if m.detail:
        for x, y in ((-11.0, 39.0), (-2.0, 44.0), (8.5, 39.5), (10.0, 45.5)):
            m.tree(x, y, z_deck + 0.45, 4.4)
    m.light(-1.2, 34.0, z_deck + 2.4, 9.0, "ffd296")


def build(m):
    motor_lobby(m)
    west_silver_blade(m)
    east_curved_blade(m)
    north_parking_garage(m)
