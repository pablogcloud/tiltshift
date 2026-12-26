"""Torre Alberi · Club Sonoma Residencial, Monterrey, Nuevo León."""
from art import ashlar, glass, lit, metal, pavers, silvered, warm


PLACE = dict(
    name='Torre Alberi',
    at=[-100.30556684, 25.61769563],
    angle=31.0,
    group='building',
    view=[4.0, 0.0, 60.0, 17.6, 58.0, -38.0],
    detail=90,
    replace=[[[-38.5, -10.8], [22.5, -8.8], [56.5, -3.5], [56.5, 16.5], [22.0, 14.5], [-38.5, 11.2]]],
    lot={'ground': [[-39.5, -11.5], [22.5, -9.5], [57.5, -4.2], [57.5, 17.2], [22.0, 15.2], [-39.5, 11.8]],
         'surface': 'plaza'},
    anchor=[6.0, 0.0, 128.0],
)


SAND = "d3af90"
SAND_STONE = ashlar("c79f7f")
WHITE = "e8e5de"
CREAM = "d8d4ca"
DARK = "23292e"
STEEL = metal("3c4348")
GLAZE = glass("1b303e")
RAIL = silvered("667d87")
LIGHTS = (warm("c9b186"), warm("e2cd9f"))
ROOMS = (glass("182d3a"), glass("223a49"), glass("1a2934"), glass("2a4554"))

DECK = 13.5
FLOOR = 3.55


def podium(m):
    # Central tower podium base.
    m.box(0.0, 0.0, 0, 45.0, 17.6, DECK - 1.2, SAND_STONE, top=CREAM)
    m.box(0.0, 0.0, DECK - 1.2, 45.6, 18.0, 1.2, WHITE, top=pavers("cbc7be"))

    # West crisp white terrace/podium wing (visible at lower right of club_alberi.png).
    m.box(-30.0, 0.4, 0, 16.0, 20.4, 12.6, WHITE, top=pavers("d0cdc5"))
    m.box(-30.0, 0.4, 12.6, 16.2, 20.6, 0.9, WHITE, top=False)
    if m.detail:
        for side in (-1, 1):
            for x in (-35.5, -31.5, -27.5):
                for z in (3.2, 7.6):
                    m.box(x, 0.4 + side * 10.25, z, 2.2, 0.16, 1.35, DARK)
        m.box(-30.0, 0.4, 12.6, 12.8, 16.5, 0.4, CREAM, top="6d8458", bottom=False)
        for x, y in ((-34.0, -5.0), (-26.5, 5.5), (-34.0, 5.5)):
            m.tree(x, y, 13.0, 4.0)

    # East terraced stone-and-white parking/amenity podium wing extending ENE toward gate 158.
    m.box(38.5, 6.2, 0, 34.5, 19.2, 12.2, SAND_STONE, top=CREAM)
    m.box(38.5, 6.2, 12.2, 35.0, 19.6, 1.3, WHITE, top=pavers("c8c4bb"))
    # Upper stepped arrival terrace closer to the tower.
    m.box(29.5, 4.2, 13.5, 15.0, 16.4, 3.2, CREAM, top=pavers("d0ccc3"))
    # Entry canopy and warm lobby arrival on the south face.
    m.box(8.0, -9.2, 0, 14.0, 1.2, 4.4, DARK)
    m.box(8.0, -8.8, 0.2, 10.5, 0.4, 3.6, warm("bd9e72"))
    m.box(8.0, -10.2, 4.2, 12.6, 3.0, 0.28, STEEL)
    m.light(8.0, -10.5, 3.7, 9.5, "ffd59a")

    if m.detail:
        for i in range(11):
            x = 24.0 + i * 2.85
            m.box(x, -3.45, 3.8, 0.52, 0.2, 6.2, DARK)
            m.box(x, 15.85, 3.8, 0.52, 0.2, 6.2, DARK)
        # Landscaped roof garden on the eastern podium wing.
        m.box(44.0, 6.2, 13.5, 17.0, 14.0, 0.45, WHITE, top="6b8356", bottom=False)
        for x, y in ((39.0, 2.0), (47.5, 2.0), (42.0, 10.5), (50.5, 9.5)):
            m.tree(x, y, 13.95, 4.5)
        m.light(33.0, 4.2, 17.4, 7.5, "ffcf8e")


def shaft(m):
    # 33-level residential tower (~128 m total) with warm sandstone-terracotta and crisp white
    # stepped masonry framing dark charcoal-blue glazing and cantilevered balcony stacks.
    z_step = DECK + 24 * FLOOR    # 98.7 m (west sandstone volume steps into bright white upper shaft)
    z_main = DECK + 30 * FLOOR    # 120.0 m (main roof parapet)
    z_sand = 125.6                # East sandstone vertical shear blade rises higher

    # Core glazed mass across the full 44.0 x 15.6 m shaft.
    m.box(0.0, 0.0, DECK, 43.2, 14.8, z_main - DECK, GLAZE, top="7c8386")

    # 1. EAST SANDSTONE-TERRACOTTA VOLUME (x=+10.5..+22.0, rising to 125.6 m).
    m.box(16.25, 0.0, DECK, 11.5, 15.6, z_sand - DECK, SAND, top="c5a487")
    # Recessed dark glazed vertical stack on south/north of the east volume.
    m.box(14.5, -7.84, DECK, 4.8, 0.2, z_main - DECK, GLAZE)
    m.box(14.5, 7.84, DECK, 4.8, 0.2, z_main - DECK, GLAZE)
    # Iconic stack of cantilevered dark balconies along the narrow east end face (club_alberi.png left).
    for f in range(30):
        z = DECK + f * FLOOR
        if f in (12, 13):
            continue  # Double-height mid-tower notch visible in club_alberi.png!
        if m.detail or f % 2 == 0:
            m.box(22.65, -0.4, z, 1.5, 7.6, 0.36, DARK)
            if m.detail:
                m.box(23.36, -0.4, z + 0.36, 0.1, 7.5, 1.0, RAIL)
    # Dark glazed backing behind the east-end balcony stack.
    m.box(22.02, -0.4, DECK, 0.2, 7.2, z_main - DECK, GLAZE)

    # 2. CENTRAL GLAZED & BALCONY SLOT (x=-9.0..+10.5) framed by crisp white piers.
    for px in (-9.0, -0.2, 9.8):
        m.box(px, -7.65, DECK, 1.4, 0.9, z_main - DECK, WHITE)
        m.box(px, 7.65, DECK, 1.4, 0.9, z_main - DECK, WHITE)
    # Projecting central balconies on floors 1..22 (south & north).
    for f in range(1, 22):
        z = DECK + f * FLOOR
        if f in (17, 18):
            continue  # Upper setback notch before the recessed upper glazing
        if m.detail or f % 2 == 0:
            m.box(4.8, -8.55, z, 8.8, 1.85, 0.35, CREAM)
            m.box(-4.6, 8.55, z, 7.8, 1.65, 0.35, CREAM)
            if m.detail:
                m.box(4.8, -9.44, z + 0.35, 8.8, 0.1, 1.0, RAIL)
                m.box(-4.6, 9.34, z + 0.35, 7.8, 0.1, 1.0, RAIL)

    # 3. WEST STEPPED SANDSTONE-TO-WHITE VOLUME (x=-22.0..-9.0, right side of club_alberi.png).
    # Lower/mid sandstone-terracotta sleeve (z=13.5..98.7 m).
    m.box(-15.5, 0.0, DECK, 13.0, 15.8, z_step - DECK, SAND, top=WHITE)
    # Upper crisp white stepped-back block (z=98.7..120.0 m).
    m.box(-14.6, 0.0, z_step, 11.2, 15.0, z_main - z_step, WHITE, top="d2d0ca")
    # Dark vertical window stack splitting the west volume on south, west, and north.
    m.box(-14.5, -7.94, DECK, 4.2, 0.22, z_main - DECK, GLAZE)
    m.box(-14.5, 7.94, DECK, 4.2, 0.22, z_main - DECK, GLAZE)
    m.box(-22.04, 0.0, DECK, 0.22, 4.8, z_step - DECK, GLAZE)
    m.box(-20.24, 0.0, z_step, 0.22, 4.6, z_main - z_step, GLAZE)

    # Small paired horizontal punch windows on the west sandstone flank (club_alberi.png right).
    for f in range(24):
        z = DECK + f * FLOOR + 1.35
        if m.detail or f % 2 == 0:
            m.box(-19.5, -7.96, z, 1.8, 0.14, 0.85, DARK)
            m.box(-22.06, -4.8, z, 0.14, 1.9, 0.85, DARK)
            m.box(-22.06, 4.8, z, 0.14, 1.9, 0.85, DARK)

    # Horizontal floor bands and sparse varied warm residential lights (2 units per floor).
    for f in range(30):
        z = DECK + f * FLOOR
        if m.detail:
            m.box(0.4, -7.46, z, 18.8, 0.24, 0.34, WHITE)
            m.box(0.4, 7.46, z, 18.8, 0.24, 0.34, WHITE)
            m.box(-14.5, -7.96, z, 4.4, 0.24, 0.32, CREAM)
            m.box(14.5, -7.86, z, 4.8, 0.24, 0.32, SAND)
        for bay, bx, bw, by in (
            (0, -14.5, 3.8, -7.98),
            (1, -4.6, 7.4, -7.48),
            (2, 4.8, 8.2, -7.48),
            (3, 14.5, 4.4, -7.88),
            (4, -4.6, 7.4, 7.48),
            (5, 4.8, 8.2, 7.48),
        ):
            q = (f * 23 + bay * 29 + f * bay * 11) % 47
            if q < 7:
                m.box(bx, by, z + 0.42, bw, 0.14, FLOOR - 0.62, LIGHTS[q % 2])
            elif m.detail and q % 3 == 0:
                m.box(bx, by, z + 0.42, bw, 0.12, FLOOR - 0.62, ROOMS[q % 4])


def crown(m):
    # Asymmetrical sandstone fin + dark glazed penthouse crown (club_alberi.png top).
    z_main = DECK + 30 * FLOOR   # 120.0 m
    # White upper parapet lip across central and west roof.
    m.box(-3.5, 0.0, z_main, 33.4, 15.0, 1.3, WHITE, top="94989a")
    # Tall sandstone-terracotta parapet fin rising to 128.0 m on the east-center crown.
    m.box(10.0, 0.5, z_main, 9.5, 13.8, 128.0 - z_main, SAND, top="c4a386")
    # Recessed dark glazed rooftop mechanical / sky-penthouse box beside the sandstone fin.
    m.box(-1.5, 0.0, z_main + 1.3, 14.5, 11.8, 5.9, GLAZE, top="3a4349")
    m.box(-1.5, -5.94, z_main + 1.6, 11.0, 0.16, 2.4, LIGHTS[0])
    if m.detail:
        for i in range(6):
            m.box(-7.5 + i * 2.4, -5.96, z_main + 1.3, 0.22, 0.22, 5.9, STEEL)
        m.box(-12.5, 0.0, z_main + 1.3, 6.2, 7.4, 2.8, CREAM, top="9a9e9f")
    # Subtle red aviation beacons.
    for x, y, z in ((14.5, -6.2, 128.1), (-19.5, 6.8, 121.4)):
        m.light(x, y, z, 2.0, "ff5a44", True)


def build(m):
    podium(m)
    shaft(m)
    crown(m)
