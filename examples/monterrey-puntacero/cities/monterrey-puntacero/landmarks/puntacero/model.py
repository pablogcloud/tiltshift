"""Puntacero Life Plaza · Avenida Fundidora 200, Monterrey, Nuevo León."""
from art import glass, metal, pavers, silvered, turf, warm


PLACE = dict(
    name='Puntacero Life Plaza',
    at=[-100.29037457, 25.67628253],
    angle=-3.0,
    group='building',
    view=[-4.0, 10.0, 56.0, 17.7, 57, 45],
    detail=125,
    replace=[[[-4.0, -48.0], [13.5, -48.0], [14.5, 70.0], [-19.5, 70.0],
              [-19.5, 16.0], [-13.5, -8.0], [-6.5, -34.0]]],
    lot={'ground': [[-5.2, -49.5], [15.0, -49.5], [16.0, 71.5], [-21.0, 71.5],
                    [-21.0, 16.0], [-14.8, -8.5], [-7.8, -34.5]],
         'surface': 'plaza'},
    anchor=[-1.0, 8.0, 128.5],
)


# Palette matched to completed photography (IMG_4085 & IMG_4067):
# Dark charcoal slate monoliths, crisp off-white & cream concrete framing,
# perforated pale-grey gallery fascias, terracotta louver accent, reflective blue office glass.
CHARCOAL, SLATE, DARK = "34373b", "494d52", "23262a"
WHITE, CREAM, FASCIA = "e2e0da", "d5d0c7", "c4c7c5"
ROOF_C, TERRACOTTA = "8b8a85", "a44e34"
OFFICE_GL, OFFICE_DARK = silvered("356279"), glass("214355")
TOWER_GL = glass("1b2f3d")
HOTEL_GL = glass("1d2b36")
RAIL = silvered("536975")
STEEL = metal("4b5056")
PAVE = pavers("beb9b0")
GREEN = turf("4b6c45")
OCCUPIED = (warm("3f5360"), warm("51656f"))
SHOP_WARM = warm("8c7456")

POD_H = 14.4  # 3 stepped commercial gallery levels


def is_lit(fl, bay, side):
    return (fl * 13 + bay * 7 + side * 11 + fl * bay * 3) % 29 < 5


def commercial_podium(m):
    # Tapered 3-level open commercial gallery following block 1903900012716073 cleanly inside street lines.
    # North & central broad podium (Y=[-8, +70], X=[-19.2, +14.2]) + narrow south prow (Y=[-47.5, -8], X=[-3.8, +13.2])
    ring_p = [(-3.8, -47.5), (13.2, -47.5), (14.2, 70.0), (-19.2, 70.0),
              (-19.2, 16.0), (-13.2, -8.0), (-6.2, -34.0)]
    ring_core = [(-2.4, -46.0), (11.6, -46.0), (12.4, 68.4), (-17.4, 68.4),
                 (-17.4, 15.5), (-11.6, -8.0), (-4.8, -33.5)]

    m.prism(ring_p, 0, 0.14, PAVE)
    m.prism(ring_core, 0.14, POD_H, TOWER_GL, ROOF_C)

    # 3 open cantilevered commercial deck fascias (perforated pale-grey slabs + glass balustrades)
    for lv, z in enumerate((4.6, 9.4, POD_H)):
        m.prism(ring_p, z - 0.55, z + 0.35, FASCIA if lv < 2 else WHITE, PAVE)
        if m.detail:
            # Dark cylindrical walkway columns along eastern (Fundidora) and western (Francisco Márquez) edges
            if lv == 0:
                for cy in range(-42, 68, 10):
                    m.column(13.2 if cy > -10 else 12.4, cy, 0.14, 0.32, POD_H - 0.4, DARK, 6)
                for cy in range(18, 68, 10):
                    m.column(-18.2, cy, 0.14, 0.32, POD_H - 0.4, DARK, 6)
            # Glass gallery balustrades along east frontage
            m.box(13.8, 12.0, z + 0.35, 0.1, 110.0, 1.02, RAIL)

    # Selective warm lit retail shops along Fundidora (+X) & Francisco Márquez (-X)
    for j in range(6):
        sy = -34.0 + j * 18.0
        if j in (0, 2, 3, 5):
            m.box(12.2, sy, 0.3, 0.16, 7.5, 3.6, SHOP_WARM, bottom=False)
            m.light(13.6, sy, 3.0, 9.5, "ffc87d")
        if j in (1, 3, 4):
            m.box(12.2, sy, 5.1, 0.16, 6.8, 3.3, SHOP_WARM, bottom=False)
    # West-side (Francisco Márquez) selective warm retail storefronts aligned via m.wall() for flush fit
    w_north = m.wall((-17.4, 68.4), (-17.4, 15.5))
    for s_pos in (14.0, 42.0):
        w_north.panel(s_pos, 0.3, 6.8, 3.5, SHOP_WARM, 0.08)
        w_north.panel(s_pos, 5.1, 5.8, 3.2, SHOP_WARM, 0.08)
        m.light(*w_north.xy(s_pos, 1.5), 3.2, 8.5, "ffc87d")
    w_mid = m.wall((-17.4, 15.5), (-11.6, -8.0))
    w_mid.panel(12.0, 0.3, 6.2, 3.5, SHOP_WARM, 0.08)
    w_mid.panel(12.0, 5.1, 5.4, 3.2, SHOP_WARM, 0.08)
    m.light(*w_mid.xy(12.0, 1.5), 3.2, 8.5, "ffc87d")
    w_sw = m.wall((-11.6, -8.0), (-4.8, -33.5))
    w_sw.panel(13.0, 0.3, 6.2, 3.5, SHOP_WARM, 0.08)
    w_sw.panel(13.0, 5.1, 5.4, 3.2, SHOP_WARM, 0.08)
    m.light(*w_sw.xy(13.0, 1.5), 3.2, 8.5, "ffc87d")

    # Terracotta vertical louver screen on level 3 flush along the angled SW gallery wall (IMG_4085!)
    w_sw.box(12.5, 9.75, 17.0, 0.45, 4.05, DARK, 0.22)
    if m.detail:
        for k in range(11):
            w_sw.box(4.8 + k * 1.54, 9.8, 0.24, 0.32, 3.95, TERRACOTTA, 0.5)
    else:
        w_sw.panel(12.5, 9.8, 16.8, 3.95, TERRACOTTA, 0.52)

    # Stepped white upper commercial terrace mezzanine at south-west junction (Z=14.4..20.2 m, IMG_4085)
    m.box(2.0, -11.0, POD_H, 16.0, 16.0, 5.6, WHITE, top=PAVE)
    m.box(-4.2, -14.0, POD_H + 5.6, 6.2, 7.2, 3.8, OFFICE_GL, top=SLATE)


def north_slate_cube(m):
    # Monolithic dark-slate northern commercial/parking box (X=[-19.0, +13.8], Y=[+41.5, +69.6], Z=14.4..29.6 m)
    nx, ny, nw, nd = -2.6, 55.5, 32.8, 28.0
    ntop = 29.6
    m.box(nx, ny, POD_H, nw, nd, ntop - POD_H, CHARCOAL, top=ROOF_C, bottom=False)
    m.box(nx, ny, ntop, nw + 0.2, nd + 0.2, 0.85, DARK, top=PAVE)
    # Subtle pale-grey horizontal slot relief stripes on dark box (IMG_4085 far left!)
    if m.detail:
        for k, (dy, dz) in enumerate(((-8, 4.2), (-2, 8.5), (5, 5.5), (9, 11.2), (-5, 12.0))):
            m.box(nx - nw / 2 - 0.08, ny + dy, POD_H + dz, 0.14, 3.8, 0.72, FASCIA)
            m.box(nx + nw / 2 + 0.08, ny - dy, POD_H + dz, 0.14, 3.8, 0.72, FASCIA)
    # Planted rooftop garden terrace on north cube
    m.box(nx, ny, ntop + 0.15, nw - 3.6, nd - 3.6, 0.35, GREEN)
    m.box(nx + 4.0, ny - 4.0, ntop + 0.5, 8.5, 11.0, 3.2, SLATE, top=DARK)
    for tx, ty in ((nx - 9.0, ny + 6.0), (nx - 8.0, ny - 6.0), (nx + 8.0, ny + 7.0)):
        m.tree(tx, ty, ntop + 0.5, 4.8, "live oak")


def blue_office_cube(m):
    # Reflective blue-teal glass mid-rise office cube (X=[-18.2, +12.4], Y=[+13.5, +41.5], Z=14.4..57.6 m)
    ox, oy, ow, od = -2.9, 27.5, 30.6, 28.0
    otop = 57.6
    off_fl = 11
    fh = (otop - POD_H) / off_fl

    m.box(ox, oy, POD_H, ow, od, otop - POD_H, OFFICE_GL, top=PAVE, bottom=False)
    for fl in range(off_fl + 1):
        z = POD_H + fl * fh
        if m.detail or fl % 2 == 0 or fl == off_fl:
            m.box(ox, oy, z - 0.12, ow + 0.24, od + 0.24, 0.26, OFFICE_DARK)
        if fl < off_fl:
            # Sparse lit office floors (same in near & far)
            for b in range(4):
                by = oy - od / 2 + 3.5 + b * 7.0
                if is_lit(fl, b, 0):
                    m.box(ox + ow / 2 + 0.08, by, z + 0.35, 0.1, 4.6, fh - 0.8, OCCUPIED[b % 2], bottom=False)
                if is_lit(fl, b, 1):
                    m.box(ox - ow / 2 - 0.08, by, z + 0.35, 0.1, 4.6, fh - 0.8, OCCUPIED[(fl + b) % 2], bottom=False)
            for b in range(4):
                bx = ox - ow / 2 + 3.8 + b * 7.6
                if is_lit(fl, b, 2):
                    m.box(bx, oy + od / 2 + 0.08, z + 0.35, 4.8, 0.1, fh - 0.8, OCCUPIED[fl % 2], bottom=False)
    if m.detail:
        # Fine vertical curtain-wall mullions
        for k in range(9):
            my = oy - od / 2 + 1.5 + k * (od - 3.0) / 8
            for sx in (-1, 1):
                m.box(ox + sx * (ow / 2 + 0.06), my, POD_H, 0.12, 0.14, otop - POD_H, STEEL)
        for k in range(9):
            mx = ox - ow / 2 + 1.5 + k * (ow - 3.0) / 8
            m.box(mx, oy + od / 2 + 0.06, POD_H, 0.14, 0.12, otop - POD_H, STEEL)

    # Lush planted rooftop terrace on the office cube (Z=57.6 m)
    m.box(ox, oy + 4.5, otop, ow - 0.6, 17.5, 0.35, GREEN)
    m.box(ox, oy + od / 2 - 0.2, otop, ow, 0.12, 1.15, RAIL)
    for tx, ty in ((ox - 9.0, oy + 8.0), (ox + 2.0, oy + 10.0), (ox + 9.0, oy + 7.0)):
        m.tree(tx, ty, otop + 0.35, 4.6, "live oak")


def residential_tower(m):
    # Tall 128.5 m residential tower (X=[-13.2, +11.4] = 24.6 m E-W, Y=[-7.5, +22.5] = 30.0 m N-S)
    # Modeled after completed photo IMG_4085: charcoal vertical pier bay + recessed tall blue-glass spine +
    # crisp white concrete horizontal & vertical residential grid + solid white rear/north-east blade.
    tx, ty, tw, td = -0.9, 7.5, 24.6, 30.0
    t_base = 20.0
    t_top = 126.2
    fl_cnt = 29
    fh = (t_top - t_base) / fl_cnt  # 3.66 m

    m.box(tx, ty, POD_H, tw - 0.4, td - 0.4, t_top - POD_H, TOWER_GL, top=ROOF_C, bottom=False)
    # Crown parapet & concealed mechanical penthouse to 128.5 m
    m.box(tx, ty, t_top, tw + 0.2, td + 0.2, 2.3, WHITE, top=ROOF_C)
    m.box(tx, ty + 1.0, t_top + 0.6, 12.0, 14.0, 1.7, SLATE, top=ROOF_C)

    # South facade (-Y = -7.5, directly visible in IMG_4085!):
    # Dark charcoal outer bay (west), tall recessed blue-glass vertical spine (center-west),
    # crisp white-framed residential grid + dark-charcoal center accent box (center/east)!
    sy_s = ty - td / 2
    m.box(-9.6, sy_s - 0.15, t_base, 7.2, 0.7, t_top - t_base + 2.3, CHARCOAL, bottom=False)
    m.box(-1.5, sy_s - 0.06, t_base, 8.2, 0.3, t_top - t_base, OFFICE_GL, bottom=False)
    m.box(7.0, sy_s - 0.12, t_base, 8.8, 0.6, t_top - t_base + 2.3, WHITE, bottom=False)
    # Dark charcoal vertical recessed balcony strip on the upper east-south face (IMG_4085!)
    m.box(3.8, sy_s - 0.25, 58.0, 4.6, 0.35, t_top - 58.0, CHARCOAL, bottom=False)

    # North facade (+Y = +22.5): crisp white framing & dark recessed balcony bays
    sy_n = ty + td / 2
    for px in (-13.0, -5.0, 3.0, 11.2):
        m.box(px, sy_n + 0.12, 57.6, 0.75, 0.65, t_top - 57.6 + 2.3, WHITE, bottom=False)

    # Broad East (+X = +11.4, facing Fundidora) & West (-X = -13.2, facing Francisco Márquez) facades:
    # Crisp white concrete outer vertical frame & floor slabs, dark recessed balcony stacks,
    # and a solid charcoal-slate vertical service band toward the south end (IMG_4085!).
    for s_idx, sx in enumerate((1, -1)):
        xf = tx + sx * (tw / 2)
        # Solid white vertical end-blade on northern half + dark charcoal vertical band on southern third
        m.box(xf, ty + 9.0, 57.6, 0.65, 11.8, t_top - 57.6 + 2.3, WHITE, bottom=False)
        m.box(xf, ty - 11.5, t_base, 0.65, 7.2, t_top - t_base + 2.3, CHARCOAL, bottom=False)

        # Horizontal residential slab edges & sparse warm apartment lights
        for fl in range(fl_cnt):
            z = t_base + fl * fh
            if z < 57.6 and sx < 0:
                continue  # behind blue office cube on west side
            if m.detail or fl % 2 == 0:
                m.box(xf, ty - 1.5, z - 0.14, 0.72, 16.5, 0.32, WHITE)
                if z >= 57.6:
                    m.box(tx, sy_n + 0.1, z - 0.14, tw + 0.2, 0.55, 0.3, WHITE)
            # Balcony bays (3 main bays along the central 16 m section)
            for b in range(3):
                by = ty - 6.8 + b * 5.3
                if is_lit(fl, b, s_idx):
                    m.box(xf + sx * 0.12, by, z + 0.32, 0.1, 3.4, fh - 0.75,
                          OCCUPIED[(fl + b) % 2], bottom=False)
                if m.detail and fl % 2 == 0:
                    m.box(xf + sx * 0.28, by, z + 0.18, 0.08, 4.4, 1.0, RAIL)
            # South-face recessed lit windows (in the glazed & white-framed zones)
            if fl >= 10:
                for b, bx in enumerate((-9.6, -1.5, 7.8)):
                    if is_lit(fl, b, 2):
                        m.box(bx, sy_s - 0.36, z + 0.35, 3.2, 0.1, fh - 0.8, OCCUPIED[b % 2], bottom=False)
            # North-face sparse lit windows above office cube
            if z >= 58.0:
                for b, bx in enumerate((-9.0, -1.0, 7.0)):
                    if is_lit(fl, b, 3):
                        m.box(bx, sy_n + 0.14, z + 0.35, 3.8, 0.1, fh - 0.8, OCCUPIED[(fl + b) % 2], bottom=False)


def south_hotel_wing(m):
    # Narrower southern Holiday Inn Express hotel wing (X=[-3.2, +12.2] = 15.4 m E-W, Y=[-47.0, -7.5] = 39.5 m N-S)
    # Modeled directly from IMG_4085: dark charcoal south monolith + alternating cream & charcoal vertical piers!
    hx, hy, hw, hd = 4.5, -27.25, 15.4, 39.5
    h_base = POD_H
    h_top = 67.5
    h_fl = 16
    fh = (h_top - h_base) / h_fl  # 3.32 m

    # Dark charcoal core & monolithic southern prow (Y=[-47.0, -35.5], full height to 68.5 m)
    m.box(hx, hy, h_base, hw, hd, h_top - h_base, CHARCOAL, top=ROOF_C, bottom=False)
    m.box(hx, -41.2, h_base, hw + 0.4, 11.8, h_top - h_base + 1.5, CHARCOAL, top=ROOF_C, bottom=False)
    # Cream concrete parapet cap along main hotel body
    m.box(hx, -21.5, h_top, hw + 0.2, 28.0, 1.1, CREAM, top=ROOF_C)

    # Alternating vertical pale-cream & charcoal piers on east (+X) and west (-X) hotel walls (IMG_4085!)
    bays_h = 6
    by0 = -34.0
    bw = 25.2 / bays_h  # 4.2 m
    for s_idx, sx in enumerate((1, -1)):
        xf = hx + sx * (hw / 2)
        for b in range(bays_h):
            cy = by0 + (b + 0.5) * bw
            # Crisp pale cream concrete pier strips framing dark vertical window columns
            m.box(xf + sx * 0.06, by0 + b * bw, h_base, 0.28, 1.45, h_top - h_base, CREAM, bottom=False)
            for fl in range(h_fl):
                z = h_base + fl * fh
                mat = OCCUPIED[(fl + b) % 2] if is_lit(fl, b, 4 + s_idx) else HOTEL_GL
                if m.detail or mat != HOTEL_GL:
                    m.box(xf + sx * 0.14, cy, z + 0.45, 0.1, 2.0, fh - 1.05, mat, bottom=False)
        # Narrow column of recessed windows on dark south prow side return (IMG_4085!)
        for fl in range(h_fl):
            if m.detail or fl % 2 == 0:
                z = h_base + fl * fh
                mat = OCCUPIED[fl % 2] if (fl * 7 + s_idx * 5) % 19 == 3 else HOTEL_GL
                m.box(xf + sx * 0.26, -38.5, z + 0.5, 0.1, 1.35, 1.9, mat, bottom=False)

    # Dark charcoal south end-wall (-Y = -47.0) with upper clerestory glazing strip (no logo/lettering!)
    m.box(hx, -47.25, h_top - 4.2, hw - 4.5, 0.12, 2.2, HOTEL_GL, bottom=False)
    m.box(hx, -47.25, POD_H + 2.0, hw - 3.6, 0.12, 12.0, DARK, bottom=False)


def build(m):
    commercial_podium(m)
    north_slate_cube(m)
    blue_office_cube(m)
    residential_tower(m)
    south_hotel_wing(m)
