"""Torre Levant Dinastía · Av. Puerta del Sol 205, Dinastía / Cumbres, Monterrey."""
from art import glass, metal, pavers, rectangle, silvered, warm, water


PLACE = dict(
    name="Torre Levant Dinastía",
    at=[-100.37622, 25.70032],
    angle=-43.7,
    group="building",
    view=[0.0, 0.0, 44.0, 17.5, 53, 25.0],
    detail=88,
    replace=[rectangle(0, 0, 76.0, 23.0)],
    lot=dict(
        ground=[-38.6, -12.0, 38.6, 12.0],
        surface="plaza",
    ),
    anchor=[20.5, 0, 94.0],
)

WHITE = "e0dcd4"
GREY = "9c9a96"
CHARCOAL = "43484e"
COPING = "cac5bc"
ALUM = metal("363e46")
GLASS = silvered("456878")
SHOP = glass("334c58")
RAIL = glass("678793")
LIT = warm("f2cf94")
LIT_DIM = warm("b9ae95")
DECK = pavers("c8c0b3")
WOOD = "9c7d5a"
POOL = water("3aa8b8")

POD_W, POD_D, POD_H = 75.6, 22.6, 10.6


def podium(m):
    # Shared 3-level commercial plaza & parking base with elevated resident amenity deck
    m.box(0, 0, 0, POD_W, POD_D, POD_H, GREY, top=DECK)
    # Architectural white slab bands & dark commercial storefront arcade facing Puerta del Sol (-Y)
    for z in (4.8, 7.8, POD_H - 0.5):
        m.box(0, 0, z, POD_W + 0.3, POD_D + 0.3, 0.45, WHITE)
    # Recessed double-height retail shops on the SW avenue facade (-Y)
    m.box(0, -POD_D / 2 - 0.02, 0.2, POD_W - 4.0, 0.14, 4.5, SHOP)
    for i in range(11):
        px = -35.0 + i * 7.0
        m.box(px, -POD_D / 2 - 0.08, 0, 0.72, 0.45, POD_H, WHITE)
        if m.detail and i < 10 and i % 3 != 1:
            m.box(px + 3.5, -POD_D / 2 - 0.1, 0.45, 5.4, 0.08, 3.8, LIT)
    # Warm plaza lighting along commercial arcade
    for lx in (-24.0, 0.0, 24.0):
        m.light(lx, -POD_D / 2 - 1.2, 3.8, 7.5, "ffd49c")

    # Parking louver vents along NE service face (+Y)
    if m.detail:
        for z in (2.2, 5.6, 8.6):
            m.box(0, POD_D / 2 + 0.08, z, POD_W - 6.0, 0.14, 1.55, CHARCOAL)

    # Central elevated amenity terrace (between the twin towers at z = POD_H)
    m.box(0, 0, POD_H + 0.04, 15.6, 16.0, 0.14, WOOD)
    m.box(0, -1.0, POD_H + 0.12, 10.6, 10.5, 0.12, POOL)
    m.box(0, 7.6, POD_H, 13.0, 4.2, 3.4, CHARCOAL, top=WHITE)
    if m.detail:
        m.light(0, -1.0, POD_H + 1.4, 7.5, "9de6f0")
        for sy in (-1, 1):
            m.box(0, sy * (POD_D / 2 - 0.25), POD_H, 16.0, 0.32, 1.05, RAIL)
        for tx in (-5.5, 5.5):
            m.tree(tx, -9.2, POD_H + 0.1, 3.6)


def residential_tower(m, cx, cy, tw, td, top_h, floors, seed):
    # Sleek 29-story diagonal tower with charcoal vertical frames & cantilevered balconies
    shaft_top = top_h - 4.2
    m.box(cx, cy, POD_H, tw - 0.8, td - 0.8, shaft_top - POD_H, GLASS, top=COPING)

    # Bold contrasting charcoal & white vertical architectural frames on corners & center spine
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(cx + sx * (tw / 2 - 1.2), cy + sy * (td / 2 - 0.9), POD_H,
                  2.4, 1.8, shaft_top - POD_H, WHITE, top=COPING)
        m.box(cx + sx * (tw / 2 - 0.45), cy, POD_H, 0.95, td - 4.0, shaft_top - POD_H, CHARCOAL, top=COPING)
    # Central vertical dark spine breaking the long facades into two luminous glass wings
    for sy in (-1, 1):
        m.box(cx, cy + sy * (td / 2 - 0.35), POD_H, 3.6, 0.9, shaft_top - POD_H, CHARCOAL, top=COPING)

    fh = (shaft_top - POD_H) / floors
    for fl in range(floors):
        z = POD_H + fl * fh
        # Crisp white horizontal floor slab band (every 3rd floor in far LOD to stay < 4000 tris)
        if m.detail or fl % 3 == 0:
            m.box(cx, cy, z, tw + 0.15, td + 0.15, 0.36 if m.detail else 0.55, WHITE)
        # Panoramic cantilevered balconies on SW (Sierra Madre) & NE (city) faces
        for sy in (-1, 1):
            by = cy + sy * (td / 2 + 0.6)
            for side in (-1, 1):
                bx = cx + side * (tw * 0.27)
                bw = tw * 0.32
                if m.detail:
                    m.box(bx, by, z, bw, 1.25, 0.26, WHITE)
                    m.box(bx, cy + sy * (td / 2 + 1.18), z + 0.26, bw - 0.2, 0.1, 0.92, RAIL)
                    m.box(bx, cy + sy * (td / 2 + 1.18), z + 1.18, bw - 0.2, 0.12, 0.08, ALUM)
                # Varied warm apartment lighting (kept in both LODs on sampled floors)
                h_val = fl * 13 + seed * 7 + (3 if side > 0 else 1) + (5 if sy > 0 else 0)
                if h_val % 7 in (0, 2, 5) and (m.detail or fl % 2 == 0):
                    m.box(bx, cy + sy * (td / 2 - 0.36), z + 0.42, bw - 0.5, 0.1, fh - 0.64,
                          LIT if h_val % 3 != 0 else LIT_DIM)

    # Stepped double-height penthouse & clean mechanical crown
    m.box(cx, cy, shaft_top, tw - 4.4, td - 3.6, top_h - shaft_top, CHARCOAL, top=COPING)
    m.box(cx, cy, top_h - 0.7, tw - 3.8, td - 3.0, 0.7, WHITE, top=COPING)
    # Perimeter roof frame crown
    for sy in (-1, 1):
        m.box(cx, cy + sy * (td / 2 - 0.3), shaft_top, tw + 0.15, 0.6, 1.85, WHITE, top=COPING)
    if m.detail:
        for sy in (-1, 1):
            m.box(cx, cy + sy * ((td - 3.6) / 2 + 0.05), shaft_top + 0.6, tw - 8.5, 0.1, 2.2, LIT_DIM)
        m.light(cx, cy, top_h + 0.4, 9.0, "ffdcb0")


def build(m):
    podium(m)
    # NW Tower (91.2 m) and SE Tower (94.0 m)
    residential_tower(m, -21.0, 0.4, 29.0, 18.2, 91.2, 26, seed=1)
    residential_tower(m, 21.0, -0.4, 30.0, 18.2, 94.0, 27, seed=4)
