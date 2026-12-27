"""Torre Albia · Santa María, Monterrey, Nuevo León (Landa + Martínez, 2018)."""
from art import glass, metal, pavers, rectangle, silvered, warm


PLACE = dict(
    name="Torre Albia",
    at=[-100.393486, 25.673564],
    angle=-3.6,
    group="building",
    view=[0.0, 0.0, 34.0, 17.8, 54, 152.0],
    detail=85,
    replace=[rectangle(0, 0, 60.0, 23.4)],
    lot=dict(
        ground=[[-31.0, -12.6], [31.0, -12.6], [31.0, 12.6], [-31.0, 12.6]],
        surface="plaza",
    ),
    anchor=[0, 0, 76.5],
)

CONC = "c4bfb6"
CONC_DK = "9e9990"
CONC_TOP = "b8b3aa"
FRAME = metal("2c343c")
STEEL = metal("4a545e")
GLASS = silvered("4d7484")
GLASS_DK = glass("2b4856")
LOBBY = glass("395562")
LIT = warm("d8c49a")
LIT_SOFT = warm("9cb0ae")
PLAZA = pavers("c7c1b5")
STEP = "b4aea2"

W, D = 59.8, 23.2
BASE_H = 15.6
ROOF_Z = 73.6
TOP_Z = 76.5


def plaza(m):
    m.box(0, 0, 0, 60.6, 24.0, 0.24, STEP, top=PLAZA)
    if m.detail:
        m.box(-29.8, 0, 0.24, 1.4, 22.0, 0.45, CONC_DK, top="6b8656")
        for py in (-7.5, 0, 7.5):
            m.tree(-29.8, py, 0.7, 4.6)


def base_pavilions(m):
    # Quadruple-height base divided into three glazed volumes separated by two open plazas.
    pavilions = [
        (-21.2, 17.0),  # west retail & office pavilion
        (0.0, 13.4),    # central double-height lobby pavilion
        (21.2, 17.0),   # east retail & office pavilion
    ]
    for cx, pw in pavilions:
        m.box(cx, 0, 0.24, pw, D - 2.4, BASE_H - 0.24, LOBBY, top=CONC_TOP)
        # Concrete end piers & intermediate horizontal spandrels inside base
        for ex in (-pw / 2, pw / 2):
            m.box(cx + ex, 0, 0.24, 0.9, D - 1.2, BASE_H - 0.24, CONC)
        for z in (4.8, 8.6, 12.2):
            m.box(cx, 0, z, pw + 0.2, D - 1.8, 0.45, CONC_DK)
        if m.detail:
            for sy in (-1, 1):
                y_face = sy * ((D - 2.4) / 2 + 0.06)
                cols = max(3, round(pw / 3.0))
                for i in range(cols):
                    mx = cx - pw / 2 + (i + 0.5) * pw / cols
                    if (i + int(abs(cx))) % 3 != 1:
                        m.box(mx, y_face, 0.55, pw / cols * 0.72, 0.08, 3.8, LIT)
                    m.box(cx - pw / 2 + i * pw / cols, y_face, 0.24, 0.16, 0.22, BASE_H - 0.24, FRAME)

    # Level-3 glazed skybridges spanning the two open breezeways
    for bx in (-9.7, 9.7):
        m.box(bx, 0, 9.2, 6.2, 7.6, 3.6, GLASS, top=CONC_TOP)
        m.box(bx, 0, 8.95, 6.2, 7.8, 0.35, CONC)
        m.box(bx, 0, 12.8, 6.2, 7.8, 0.35, CONC)
        if m.detail:
            for sy in (-1, 1):
                m.box(bx, sy * 3.84, 9.6, 5.4, 0.08, 2.7, LIT)
        # Warm uplights illuminating the quadruple-height open breezeways
        m.light(bx, 0, 3.8, 8.5, "ffd49c")
        if m.detail:
            for sy in (-1, 1):
                m.light(bx, sy * 8.2, 4.2, 6.5, "ffcf92")

    # Monumental transfer slab & perimeter structural colonnade supporting the 16-floor box
    m.box(0, 0, BASE_H - 0.85, W, D, 1.15, CONC, top=CONC_TOP)
    for x in (-29.3, -12.7, -6.7, 6.7, 12.7, 29.3):
        for sy in (-1, 1):
            m.box(x, sy * (D / 2 - 0.55), 0.24, 1.15, 1.1, BASE_H - 0.6, CONC)


def main_slab(m):
    # 16 office floors (15.6 m to 73.6 m, 3.625 m floor-to-floor) inside exposed-concrete fin frame.
    floors = 16
    fh = (ROOF_Z - BASE_H) / floors
    # Recessed reflective glass core
    m.box(0, 0, BASE_H, W - 0.9, D - 1.1, ROOF_Z - BASE_H, GLASS, top=CONC_TOP)

    # Perimeter structural frame: slab bands + end shear frames
    for sy in (-1, 1):
        y_edge = sy * (D / 2 - 0.28)
        # Crown transfer beam and intermediate floor bands
        m.box(0, y_edge, ROOF_Z - 1.05, W, 0.72, 1.15, CONC)
        for fl in range(floors):
            z = BASE_H + fl * fh
            m.box(0, y_edge, z, W, 0.62, 0.42, CONC)
            # Lit office bands for realistic corporate night presence
            if (fl * 7 + (1 if sy > 0 else 3)) % 5 in (0, 2):
                for seg in range(5):
                    if (fl * 3 + seg * 5 + (1 if sy > 0 else 0)) % 4 != 0:
                        sx = -23.4 + seg * 11.7
                        m.box(sx, sy * (D / 2 - 0.52), z + 0.52, 9.8, 0.12, fh - 0.78,
                              LIT if (fl + seg) % 3 != 0 else LIT_SOFT)

    # Signature exposed-concrete vertical structural fins (parteluces) on N and S facades
    n_bays = 18 if m.detail else 9
    for i in range(n_bays + 1):
        fx = -W / 2 + i * W / n_bays
        is_end = i in (0, n_bays)
        fw = 1.05 if is_end else (0.46 if m.detail else 0.58)
        fd = 1.25 if is_end else 1.18
        for sy in (-1, 1):
            m.box(fx, sy * (D / 2 - fd / 2 + 0.25), BASE_H, fw, fd, ROOF_Z - BASE_H, CONC)

    # East & west narrow elevations: exposed concrete shear piers flanking central recessed glazing slot
    for sx in (-1, 1):
        x_end = sx * (W / 2 - 0.45)
        for sy in (-1, 1):
            m.box(x_end, sy * 7.6, BASE_H, 0.95, 7.8, ROOF_Z - BASE_H, CONC)
        m.box(sx * (W / 2 - 0.2), 0, BASE_H, 0.25, 7.6, ROOF_Z - BASE_H, GLASS_DK)
        if m.detail:
            for fl in range(floors):
                z = BASE_H + fl * fh
                m.box(sx * (W / 2 - 0.15), 0, z, 0.35, 7.6, 0.38, FRAME)
                if fl % 4 in (1, 2):
                    m.box(sx * (W / 2 - 0.08), 0, z + 0.5, 0.08, 6.2, fh - 0.85, LIT_SOFT)


def roof(m):
    # Clean parapet and recessed mechanical penthouse with louvered metal screen
    for sy in (-1, 1):
        m.box(0, sy * (D / 2 - 0.25), ROOF_Z, W, 0.5, 1.35, CONC, top=CONC_TOP)
    for sx in (-1, 1):
        m.box(sx * (W / 2 - 0.25), 0, ROOF_Z, 0.5, D, 1.35, CONC, top=CONC_TOP)
    # Recessed mechanical penthouse rising to 76.5 m
    m.box(0, 0, ROOF_Z, 38.0, 12.2, TOP_Z - ROOF_Z, STEEL, top=CONC_DK)
    if m.detail:
        for sy in (-1, 1):
            for k in range(3):
                m.box(0, sy * 6.18, ROOF_Z + 0.55 + k * 0.78, 36.2, 0.16, 0.28, FRAME)
        # Subtle warm crown wash
        for lx in (-18, 0, 18):
            m.light(lx, 0, ROOF_Z + 1.2, 9.0, "ffdcb0")


def build(m):
    plaza(m)
    base_pavilions(m)
    main_slab(m)
    roof(m)
