"""Torre Vértice · Valle Oriente, San Pedro Garza García, Nuevo León."""
from art import glass, glow, metal, silvered, warm


PLACE = dict(
    name='Torre Vértice',
    at=[-100.32357934, 25.64658679],
    angle=55.0,
    group='building',
    view=[-6.0, 1.0, 32.0, 16.8, 58, 72],
    detail=100,
    replace=[[[-50.0, -14.4], [23.8, -14.4], [23.8, 16.1], [-50.0, 16.1]]],
    lot={'ground': [[-50.6, -15.0], [24.6, -15.0], [24.6, 16.7], [-50.6, 16.7]],
         'surface': 'plaza'},
    anchor=[2.0, 1.0, 65.2],
)


# Corporate Class A tower in silvered blue-grey glass, precast concrete piers and brushed metal.
CONCRETE, LIGHT_STONE, TRIM = "c7cbd0", "d9dde0", "8c9298"
DECK, DARK, ROOF = "989da3", "353b42", "5a6066"
MULLION, FIN, RAIL = metal("6a727a"), metal("adb5bc"), metal("c0c6cc")
GLASS, GLASS_ALT = silvered("355b70"), silvered("446c82")
SPANDREL = silvered("4d6574")
LOBBY_GLAZE = glass("233b4a")
WARM_OFFICE, WARM_SOFT, LOBBY_WARM = warm("3f6276"), warm("365669"), warm("947c5d")
CROWN_GLOW = glow("dce8f2")

# Main tower envelope: x in [-19.4, 23.6] (43.0 m), y in [-13.4, 15.4] (28.8 m)
TX0, TX1 = -19.4, 23.6
TY0, TY1 = -13.4, 15.4
TCX, TCY = (TX0 + TX1) / 2.0, (TY0 + TY1) / 2.0
TW, TD = TX1 - TX0, TY1 - TY0

# SW parking deck: x in [-49.8, -19.4] (30.4 m), y in [-14.2, 16.0] (30.2 m)
PX0, PX1 = -49.8, -19.4
PY0, PY1 = -14.2, 16.0
PCX, PCY = (PX0 + PX1) / 2.0, (PY0 + PY1) / 2.0
PW, PD = PX1 - PX0, PY1 - PY0

LOBBY_H = 8.4
TOWER_TOP = 62.4
PENT_TOP = 65.2
DECK_H = 15.2


def parking_deck(m):
    # 5-level above-grade structured parking podium (levels 1-5 of 7 including basement).
    m.box(PCX, PCY, 0, PW, PD, DECK_H - 0.8, DARK, top=False)
    m.box(PCX, PCY, DECK_H - 0.8, PW, PD, 0.8, DECK, top=ROOF)
    # Perimeter parapet wall
    for y in (PY0 + 0.35, PY1 - 0.35):
        m.box(PCX, y, DECK_H, PW, 0.7, 1.05, CONCRETE, top=LIGHT_STONE)
    m.box(PX0 + 0.35, PCY, DECK_H, 0.7, PD - 1.4, 1.05, CONCRETE, top=LIGHT_STONE)

    # Horizontal concrete parking slabs and vertical columns on the 3 exposed sides
    levels = 5
    for k in range(levels):
        z = 2.8 + k * 2.45
        for y in (PY0 - 0.08, PY1 + 0.08):
            m.box(PCX, y, z, PW + 0.2, 0.32, 0.95, CONCRETE, top=LIGHT_STONE)
        m.box(PX0 - 0.08, PCY, z, 0.32, PD + 0.2, 0.95, CONCRETE, top=LIGHT_STONE)
        # Subtle interior garage lighting strip on alternate levels
        if m.detail and k in (1, 3):
            for s in (-10.0, 0.0, 10.0):
                m.box(PCX + s, PY0 + 0.15, z + 1.1, 4.5, 0.12, 0.55, WARM_SOFT)
                m.box(PCX + s, PY1 - 0.15, z + 1.1, 4.5, 0.12, 0.55, WARM_SOFT)

    if m.detail:
        # Structural piers along the parking flanks
        for i in range(6):
            x = PX0 + 1.2 + i * (PW - 2.4) / 5.0
            m.box(x, PY0 - 0.05, 0, 0.75, 0.55, DECK_H + 0.8, LIGHT_STONE)
            m.box(x, PY1 + 0.05, 0, 0.75, 0.55, DECK_H + 0.8, LIGHT_STONE)
        for j in range(5):
            y = PY0 + 1.2 + j * (PD - 2.4) / 4.0
            m.box(PX0 - 0.05, y, 0, 0.55, 0.75, DECK_H + 0.8, LIGHT_STONE)
        # Rooftop stair/elevator access kiosk on NW corner of deck
        m.box(PX0 + 5.0, PY1 - 5.2, DECK_H, 6.2, 5.4, 3.2, CONCRETE, top=ROOF)
        m.box(PX0 + 5.0, PY1 - 2.45, DECK_H + 0.4, 3.6, 0.2, 2.2, LOBBY_GLAZE)
        # Subtle rooftop parking bay markings
        for i in range(7):
            x = PX0 + 4.5 + i * 3.8
            m.box(x, PCY - 7.5, DECK_H + 0.02, 0.14, 5.0, 0.04, LIGHT_STONE)
            m.box(x, PCY + 7.5, DECK_H + 0.02, 0.14, 5.0, 0.04, LIGHT_STONE)


def lobby_base(m):
    # Recessed double-height glazed lobby base with concrete colonnade piers.
    m.box(TCX, TCY, 0, TW - 1.6, TD - 1.6, LOBBY_H, LOBBY_GLAZE, top=False)
    # Warm lit lobby glazing panels on exterior of lobby glass along Frida Kahlo (+x) and flanks
    m.box(TX1 - 0.72, TCY, 0.6, 0.22, TD - 4.2, LOBBY_H - 1.4, LOBBY_WARM)
    m.box(TCX + 4.0, TY0 + 0.72, 0.6, TW - 12.0, 0.22, LOBBY_H - 1.4, LOBBY_WARM)
    m.box(TCX + 4.0, TY1 - 0.72, 0.6, TW - 12.0, 0.22, LOBBY_H - 1.4, LOBBY_WARM)

    # Perimeter structural piers & transfer beam
    for i in range(7):
        x = TX0 + 1.1 + i * (TW - 2.2) / 6.0
        m.box(x, TY0 + 0.45, 0, 1.1, 1.1, LOBBY_H, LIGHT_STONE)
        m.box(x, TY1 - 0.45, 0, 1.1, 1.1, LOBBY_H, LIGHT_STONE)
    for j in range(5):
        y = TY0 + 1.1 + j * (TD - 2.2) / 4.0
        m.box(TX1 - 0.45, y, 0, 1.1, 1.1, LOBBY_H, LIGHT_STONE)

    # Transfer fascia belt at top of lobby
    m.box(TCX, TCY, LOBBY_H - 0.75, TW + 0.4, TD + 0.4, 1.15, CONCRETE, top=LIGHT_STONE)

    # Cantilevered corporate entry canopy on NE face (+x, toward Frida Kahlo)
    m.box(TX1 + 1.8, TCY, 4.4, 3.8, 12.6, 0.42, FIN, top=LIGHT_STONE)
    if m.detail:
        m.box(TX1 + 1.8, TCY, 4.32, 3.2, 11.4, 0.12, LOBBY_WARM)
        for y in (TCY - 4.5, TCY + 4.5):
            m.beam((TX1, y, 6.6), (TX1 + 3.2, y, 4.75), 0.08, MULLION)
        # Subtle entry lighting pools
        m.light(TX1 + 2.0, TCY - 3.0, 4.0, 9.0, "ffd59a")
        m.light(TX1 + 2.0, TCY + 3.0, 4.0, 9.0, "ffd59a")
        m.light(TCX + 8.0, TY0 - 1.5, 4.2, 8.0, "ffd59a")


def tower_shaft(m):
    # Main glazed curtain-wall volume: 12 structural tiers (11 office floors + top crown band)
    z0, z1 = LOBBY_H + 0.4, TOWER_TOP - 1.2
    floors = 12
    fh = (z1 - z0) / floors

    # Solid inner glass core
    m.box(TCX, TCY, z0, TW - 0.4, TD - 0.4, z1 - z0, GLASS, top=ROOF)

    # Corner vertical precast concrete / alucobond accent frames (distinctive Torre Vértice corners)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx = (TX1 - 1.3) if sx > 0 else (TX0 + 1.3)
            cy = (TY1 - 1.3) if sy > 0 else (TY0 + 1.3)
            m.box(cx, cy, LOBBY_H, 2.8, 2.8, TOWER_TOP - LOBBY_H + 0.4, LIGHT_STONE, top=CONCRETE)

    # Horizontal spandrels, glazing rhythm & selective night lighting on all 4 facades
    for i in range(floors):
        zf = z0 + i * fh
        is_top = (i == floors - 1)
        band_h = 1.15 if not is_top else 1.45
        # Continuous wrap-around spandrel band
        m.box(TCX, TCY, zf + fh - band_h, TW + 0.12, TD + 0.12, band_h, SPANDREL, top=False, bottom=False)
        if m.detail:
            # Fine brushed aluminum drip ledge below each spandrel
            m.box(TCX, TCY, zf + fh - band_h - 0.08, TW + 0.28, TD + 0.28, 0.12, FIN, top=False, bottom=False)
            if i % 3 == 1:
                m.box(TCX, TCY, zf + 0.1, TW - 0.22, TD - 0.22, fh - band_h - 0.1, GLASS_ALT, top=False, bottom=False)

        # Selective realistic lit office bays (approx 24% lit, grouped naturally by tenant suites)
        # Long sides (-y and +y): 9 bays each
        bay_w = (TW - 6.0) / 9.0
        for b in range(9):
            bx = TX0 + 3.0 + (b + 0.5) * bay_w
            for side_idx, (by, out_y) in enumerate(((TY0 - 0.14, -1), (TY1 + 0.14, 1))):
                hval = (i * 11 + b * 7 + side_idx * 13) % 23
                if hval in (2, 3, 9, 14) or (i == 9 and b in (2, 3, 4) and side_idx == 0):
                    tint = WARM_OFFICE if hval in (2, 9) else WARM_SOFT
                    m.box(bx, by, zf + 0.22, bay_w - 0.55, 0.12, fh - band_h - 0.42, tint)

        # Short sides (+x and -x): 6 bays each (skip -x below parking deck)
        bay_d = (TD - 6.0) / 6.0
        for b in range(6):
            by = TY0 + 3.0 + (b + 0.5) * bay_d
            for side_idx, bx in enumerate((TX1 + 0.14, TX0 - 0.14)):
                if side_idx == 1 and zf < DECK_H + 1.0:
                    continue
                hval = (i * 13 + b * 5 + side_idx * 17) % 19
                if hval in (1, 6, 12) or (i == 10 and b in (1, 2, 3) and side_idx == 0):
                    tint = WARM_OFFICE if hval == 1 else WARM_SOFT
                    m.box(bx, by, zf + 0.22, 0.12, bay_d - 0.55, fh - band_h - 0.42, tint)

    # Vertical architectural mullions & central feature fins in detail LOD
    if m.detail:
        for b in range(1, 9):
            bx = TX0 + 3.0 + b * (TW - 6.0) / 9.0
            is_major = (b in (3, 6))
            w_fin = 0.42 if is_major else 0.14
            d_fin = 0.52 if is_major else 0.22
            col = LIGHT_STONE if is_major else MULLION
            m.box(bx, TY0 - 0.08, LOBBY_H + 0.4, w_fin, d_fin, TOWER_TOP - LOBBY_H - 0.4, col)
            m.box(bx, TY1 + 0.08, LOBBY_H + 0.4, w_fin, d_fin, TOWER_TOP - LOBBY_H - 0.4, col)
        for b in range(1, 6):
            by = TY0 + 3.0 + b * (TD - 6.0) / 6.0
            is_major = (b in (2, 4))
            w_fin = 0.52 if is_major else 0.22
            d_fin = 0.42 if is_major else 0.14
            col = LIGHT_STONE if is_major else MULLION
            m.box(TX1 + 0.08, by, LOBBY_H + 0.4, w_fin, d_fin, TOWER_TOP - LOBBY_H - 0.4, col)
            m.box(TX0 - 0.08, by, DECK_H, w_fin, d_fin, TOWER_TOP - DECK_H, col)


def crown_and_roof(m):
    # Crown parapet cornice & recessed roof deck
    m.box(TCX, TCY, TOWER_TOP - 1.2, TW + 0.35, TD + 0.35, 1.2, CONCRETE, top=ROOF)
    for y in (TY0 + 0.45, TY1 - 0.45):
        m.box(TCX, y, TOWER_TOP, TW + 0.2, 0.9, 1.0, LIGHT_STONE)
    for x in (TX0 + 0.45, TX1 - 0.45):
        m.box(x, TCY, TOWER_TOP, 0.9, TD - 1.6, 1.0, LIGHT_STONE)

    # Subtle architectural linear crown accent strip
    for y in (TY0 - 0.18, TY1 + 0.18):
        m.box(TCX, y, TOWER_TOP + 0.15, TW - 5.2, 0.12, 0.22, CROWN_GLOW)
    for x in (TX0 - 0.18, TX1 + 0.18):
        m.box(x, TCY, TOWER_TOP + 0.15, 0.12, TD - 5.2, 0.22, CROWN_GLOW)

    # Central mechanical penthouse (measured 65.2 m peak in INEGI G14C26A3)
    m.box(TCX + 0.5, TCY, TOWER_TOP, 11.4, 8.6, PENT_TOP - TOWER_TOP, CONCRETE, top=ROOF)
    if m.detail:
        # Louvered chiller screen beside the penthouse
        m.box(TCX - 9.0, TCY, TOWER_TOP, 5.8, 7.2, 2.2, MULLION, top=DARK)
        # Mechanical parapet coping & small rooftop exhaust units
        m.box(TCX + 0.5, TCY, PENT_TOP, 11.7, 8.9, 0.25, LIGHT_STONE)
        for dx in (-2.2, 2.2):
            m.column(TCX - 9.0 + dx * 0.6, TCY, TOWER_TOP + 2.2, 0.75, 0.65, FIN, n=10)
        # Subtle aviation obstruction beacon
        m.light(TCX + 0.5, TCY, PENT_TOP + 0.6, 3.5, "ff4a3a", bulb=True)


def build(m):
    parking_deck(m)
    lobby_base(m)
    tower_shaft(m)
    crown_and_roof(m)
