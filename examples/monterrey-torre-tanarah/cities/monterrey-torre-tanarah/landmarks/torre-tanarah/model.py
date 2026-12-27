"""Torre Tanaráh · Av. José Vasconcelos 345 Ote., San Pedro Garza García, Nuevo León."""
from art import glass, glow, metal, silvered, warm


PLACE = dict(
    name='Torre Tanaráh',
    at=[-100.348285, 25.653595],
    angle=-2.0,
    group='building',
    view=[2.0, -1.0, 42.0, 16.9, 58, -32],
    detail=105,
    replace=[[[-16.4, -11.8], [20.1, -11.8], [20.1, 10.4], [-16.4, 10.4]]],
    lot={'ground': [[-17.0, -12.4], [20.7, -12.4], [20.7, 11.0], [-17.0, 11.0]],
         'surface': 'plaza'},
    anchor=[2.0, 0.0, 88.4],
)


# Ventilated architectural terracotta panels (Moeding Alphaton), dark aluminum and Low-E glass.
TERRA, TERRA_LIGHT, TERRA_DARK = "b56e4d", "c88462", "8f5238"
STONE, CONCRETE, ROOF = "d2cbc1", "a6a097", "5b5c5e"
ALU, DARK_ALU, RAIL = metal("8e959c"), metal("41474d"), metal("b8bec4")
GLASS, GLASS_DEEP = silvered("31536b"), silvered("254257")
SPANDREL = silvered("455c6b")
LOBBY_GLASS = glass("203645")
WARM_HOTEL, WARM_OFFICE, LOBBY_WARM = warm("3c5c72"), warm("35546a"), warm("9b7d54")
CROWN_WARM = glow("ffe2b8")

# Main tower envelope measured from G14C25C4 1.5 m DSM
TX0, TX1 = -14.4, 18.4   # 32.8 m E-W
TY0, TY1 = -9.2, 7.2     # 16.4 m N-S
TCX, TCY = (TX0 + TX1) / 2.0, (TY0 + TY1) / 2.0
TW, TD = TX1 - TX0, TY1 - TY0

LOBBY_H = 8.4
TERRACE_H = 60.0
ROOF_H = 84.1
CORE_H = 88.4


def podium_and_wings(m):
    # Street-facing retail & hotel lobby apron along Av. José Vasconcelos (-y)
    m.box(TCX, TY0 - 1.1, 0, TW - 1.0, 2.2, LOBBY_H, LOBBY_GLASS, top=CONCRETE)
    # Warm glowing glazed lobby bays proud of lobby backing
    for bx in (-9.5, -3.5, 2.5, 8.5, 14.0):
        m.box(bx, TY0 - 2.24, 0.7, 4.4, 0.12, LOBBY_H - 1.8, LOBBY_WARM)
    # Main tower ground base
    m.box(TCX, TCY, 0, TW, TD, LOBBY_H, CONCRETE, top=False)
    # Recessed glazed ground storefronts on east and north
    m.box(TCX, TY1 + 0.04, 0.5, TW - 6.0, 0.14, LOBBY_H - 1.4, LOBBY_GLASS)

    # Projecting porte-cochère entry canopy facing Vasconcelos
    m.box(TCX, TY0 - 2.6, 4.6, 15.0, 3.0, 0.42, ALU, top=STONE)
    if m.detail:
        m.box(TCX, TY0 - 2.6, 4.52, 13.8, 2.2, 0.1, LOBBY_WARM)
        for dx in (-6.2, 6.2):
            m.box(TCX + dx, TY0 - 3.6, 0, 0.65, 0.65, 4.6, STONE)
        m.light(TCX - 4.0, TY0 - 2.6, 4.1, 9.0, "ffd18c")
        m.light(TCX + 4.0, TY0 - 2.6, 4.1, 9.0, "ffd18c")

    # West 28 m stair/service shoulder (measured 28 m in DSM at x = -16)
    m.box(TX0 - 1.0, TCY - 0.3, 0, 2.2, TD - 0.6, 28.0, TERRA_DARK, top=ROOF)
    if m.detail:
        for z in range(4, 28, 4):
            m.box(TX0 - 2.12, TCY - 0.3, z, 0.12, TD - 2.2, 0.28, ALU)

    # East 12.5 m commercial podium wing (measured 12-13 m in DSM at x = +19.5)
    m.box(TX1 + 0.9, TCY - 0.4, 0, 2.0, TD - 0.8, 12.5, STONE, top=ROOF)
    if m.detail:
        for z in (3.8, 8.0):
            m.box(TX1 + 1.92, TCY - 0.4, z, 0.14, TD - 2.4, 2.4, LOBBY_GLASS)


def south_stepped_facade(m):
    # Distinctive 60 m central south projection flanked by full-height 84.1 m end piers
    # West full-height pier: x in [-14.4, -10.2], y in [-10.5, -9.2]
    m.box(-12.3, -9.85, LOBBY_H, 4.2, 1.4, ROOF_H - LOBBY_H, TERRA, top=STONE)
    # East full-height pier: x in [10.6, 18.4], y in [-10.5, -9.2]
    m.box(14.5, -9.85, LOBBY_H, 7.8, 1.4, ROOF_H - LOBBY_H, TERRA, top=STONE)
    # Central 60 m stepped hotel front: x in [-10.2, 10.6], y in [-10.4, -9.2]
    m.box(0.2, -9.8, LOBBY_H, 20.8, 1.3, TERRACE_H - LOBBY_H, GLASS, top=ROOF)

    # Terrace glass guard rail at 60.0 m
    m.box(0.2, -10.35, TERRACE_H, 20.6, 0.18, 1.15, GLASS_DEEP)
    m.box(0.2, -10.35, TERRACE_H + 1.15, 20.6, 0.24, 0.12, RAIL)

    # Terracotta horizontal spandrels & hotel bay articulation on the 60 m front
    hotel_floors = 15
    fh = (TERRACE_H - LOBBY_H) / hotel_floors
    for i in range(hotel_floors):
        zf = LOBBY_H + i * fh
        # Terracotta horizontal band across center + relief grooves on end piers
        m.box(0.2, -10.48, zf + fh - 0.95, 21.0, 0.22, 0.95, TERRA_LIGHT)
        if m.detail:
            m.box(-12.3, -10.58, zf + fh - 0.95, 4.3, 0.14, 0.32, DARK_ALU)
            m.box(14.5, -10.58, zf + fh - 0.95, 7.9, 0.14, 0.32, DARK_ALU)
        # Sparse realistic hotel guestroom windows lit at night
        for b in range(7):
            bx = -8.7 + b * 2.95
            if (i * 11 + b * 7) % 17 in (2, 8, 13):
                m.box(bx, -10.52, zf + 0.25, 2.2, 0.1, fh - 1.35, WARM_HOTEL)
        # End pier punched windows (east wide pier has 2 bays, west narrow pier has 1 bay)
        for bx in (-12.3, 12.6, 16.4):
            win_t = WARM_HOTEL if (i * 5 + int(bx)) % 13 == 1 else GLASS_DEEP
            m.box(bx, -10.58, zf + 0.35, 1.85, 0.12, fh - 1.45, win_t)


def main_tower(m):
    # Main tower shaft (8.4 to 84.1 m)
    m.box(TCX, TCY, LOBBY_H, TW, TD, ROOF_H - LOBBY_H, GLASS, top=ROOF)

    # Lower hotel zone (8.4 - 60.0 m): 15 floors on North, East, West facades
    hotel_floors = 15
    fh = (TERRACE_H - LOBBY_H) / hotel_floors
    for i in range(hotel_floors):
        zf = LOBBY_H + i * fh
        # Terracotta Alphaton horizontal spandrel wrap
        m.box(TCX, TY1 + 0.1, zf + fh - 0.95, TW + 0.2, 0.24, 0.95, TERRA)
        m.box(TX0 - 0.1, TCY, zf + fh - 0.95, 0.24, TD + 0.2, 0.95, TERRA)
        m.box(TX1 + 0.1, TCY, zf + fh - 0.95, 0.24, TD + 0.2, 0.95, TERRA)
        # Lit guestroom windows on N/E/W
        for b in range(9):
            bx = TX0 + 2.2 + b * 3.55
            if (i * 7 + b * 11) % 19 in (3, 10) and not (-1.8 < bx < 6.8):
                m.box(bx, TY1 + 0.12, zf + 0.25, 2.5, 0.1, fh - 1.35, WARM_HOTEL)
        for b in range(4):
            by = TY0 + 2.4 + b * 3.85
            if (i * 13 + b * 5) % 17 in (1, 9):
                m.box(TX1 + 0.12, by, zf + 0.25, 0.1, 2.6, fh - 1.35, WARM_HOTEL)
            if zf >= 28.0 and (i * 9 + b * 7) % 17 in (4, 11):
                m.box(TX0 - 0.12, by, zf + 0.25, 0.1, 2.6, fh - 1.35, WARM_HOTEL)

    # Upper corporate office zone (60.0 - 84.1 m): 6 taller floors (4.0 m each)
    office_floors = 6
    oh = (ROOF_H - 1.1 - TERRACE_H) / office_floors
    for i in range(office_floors):
        zf = TERRACE_H + i * oh
        m.box(TCX, TCY, zf + oh - 1.05, TW + 0.28, TD + 0.28, 1.05, SPANDREL, top=False, bottom=False)
        if m.detail:
            # Horizontal terracotta & aluminum brise-soleil shade fin
            m.box(TCX, TCY, zf + oh - 1.12, TW + 0.56, TD + 0.56, 0.16, TERRA_LIGHT, top=False, bottom=False)
        # Lit executive office suites (south recessed face + north + east + west)
        for b in range(8):
            bx = TX0 + 2.6 + b * 3.95
            if (i * 9 + b * 5) % 11 in (1, 4) or (i == 4 and b in (2, 3, 4)):
                m.box(bx, TY0 - 0.12, zf + 0.25, 3.0, 0.1, oh - 1.45, WARM_OFFICE)
            if (i * 7 + b * 9) % 13 in (2, 7) and not (-1.8 < bx < 6.8):
                m.box(bx, TY1 + 0.12, zf + 0.25, 3.0, 0.1, oh - 1.45, WARM_OFFICE)
        for b in range(4):
            by = TY0 + 2.4 + b * 3.85
            if (i * 11 + b * 3) % 13 in (0, 6):
                m.box(TX1 + 0.12, by, zf + 0.25, 0.1, 2.8, oh - 1.45, WARM_OFFICE)
            if (i * 5 + b * 11) % 13 in (2, 8):
                m.box(TX0 - 0.12, by, zf + 0.25, 0.1, 2.8, oh - 1.45, WARM_OFFICE)

    # Vertical terracotta corner fins and aluminum mullions
    for x in (TX0 + 0.6, TX1 - 0.6):
        m.box(x, TY1 + 0.18, LOBBY_H, 1.4, 0.45, ROOF_H - LOBBY_H, TERRA_LIGHT)
    if m.detail:
        for b in range(1, 8):
            bx = TX0 + b * TW / 8.0
            m.box(bx, TY0 - 0.14, TERRACE_H, 0.22, 0.3, ROOF_H - TERRACE_H, DARK_ALU)
            if not (-1.8 < bx < 6.8):
                m.box(bx, TY1 + 0.16, LOBBY_H, 0.22, 0.3, ROOF_H - LOBBY_H, DARK_ALU)
        for b in range(1, 4):
            by = TY0 + b * TD / 4.0
            m.box(TX1 + 0.16, by, LOBBY_H, 0.3, 0.22, ROOF_H - LOBBY_H, DARK_ALU)
            m.box(TX0 - 0.16, by, 28.0, 0.3, 0.22, ROOF_H - 28.0, DARK_ALU)


def north_core_and_crown(m):
    # Projecting north elevator/service core rising to 88.4 m (measured in G14C25C4 DSM)
    # x in [-1.6, 6.6] (8.2 m wide), y in [6.8, 10.2] (3.4 m proud)
    m.box(2.5, 8.5, 0, 8.2, 3.4, CORE_H, TERRA_DARK, top=ROOF)
    if m.detail:
        # Vertical louver strip on north face of core
        m.box(2.5, 10.24, 10.0, 3.2, 0.18, CORE_H - 12.0, DARK_ALU)
        for z in range(14, 86, 6):
            m.box(2.5, 10.28, z, 7.6, 0.14, 0.26, TERRA_LIGHT)

    # Crown cornice parapet around main 84.1 m roof
    m.box(TCX, TCY, ROOF_H - 1.1, TW + 0.5, TD + 0.5, 1.1, TERRA, top=ROOF)
    for y in (TY0 + 0.4, TY1 - 0.4):
        m.box(TCX, y, ROOF_H, TW + 0.3, 0.8, 0.95, TERRA_LIGHT)
    for x in (TX0 + 0.4, TX1 - 0.4):
        m.box(x, TCY, ROOF_H, 0.8, TD - 1.4, 0.95, TERRA_LIGHT)

    # Warm crown accent band along top cornice
    m.box(TCX, TY0 - 0.26, ROOF_H - 0.25, TW - 1.5, 0.12, 0.24, CROWN_WARM)
    m.box(TCX, TY1 + 0.26, ROOF_H - 0.25, TW - 1.5, 0.12, 0.24, CROWN_WARM)
    m.box(TX1 + 0.26, TCY, ROOF_H - 0.25, 0.12, TD - 1.5, 0.24, CROWN_WARM)
    m.box(TX0 - 0.26, TCY, ROOF_H - 0.25, 0.12, TD - 1.5, 0.24, CROWN_WARM)

    # Rooftop mechanical enclosure & chillers
    if m.detail:
        m.box(TCX - 5.5, TCY, ROOF_H, 7.0, 6.2, 2.4, DARK_ALU, top=ROOF)
        m.box(TCX + 8.0, TCY, ROOF_H, 5.2, 5.0, 1.8, ALU, top=ROOF)
        m.light(2.5, 8.5, CORE_H + 0.6, 3.5, "ff4a3a", bulb=True)


def build(m):
    podium_and_wings(m)
    south_stepped_facade(m)
    main_tower(m)
    north_core_and_crown(m)
