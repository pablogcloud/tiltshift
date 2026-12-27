"""Seamen's Bank for Savings, 72-76 Wall Street. +X runs up Pearl toward Pine."""
from math import cos, pi, sin
from art import ashlar, brick, glass, masonry, metal, room_window

PLACE = dict(name="Seamen's Bank for Savings Building", at=[-74.0079113, 40.7059818],
             angle=54.2, group="building", view=[-3, -3, 40, 18.8, 41, -34],
             anchor=[0, 0, 69], detail=80, replace=[[1, 0, 12, 12]])

STONE = ashlar("ccb796")
RIB = "dcc59a"
TRIM = "dccdb0"
SPANDREL = "a38d6a"
PALE = brick("c6b097")
ROOF = "bfae94"
GRANITE = "57534c"
FRAME = metal("3b3a38")
DARK = glass("37434b")
PANES = ["41525d", "4b5d67", "394852"]

BASE = 14.6       # top of the banking hall
RISE = 3.7        # typical office storey

# City footprint, starting where the Wall Street front meets the west wall.
SITE = [(-33.0, 8.0), (-33.2, -10.6), (-33.3, -18.5), (-29.6, -18.5), (-29.6, -19.3),
        (-20.5, -19.4), (-20.5, -18.6), (15.7, -19.0), (25.9, -19.1), (25.4, 11.4),
        (25.1, 26.9), (21.6, 26.7), (-2.9, 25.4), (-2.9, 7.6)]
FRONT = SITE[:7]
REAR = [(12.8, 16.5), (12.8, 14.9), (3.7, 14.9), (3.7, 16.0), (-2.9, 16.0), (-2.9, 7.6)]


def tiers():
    """Nested outlines and roof levels simplified from the city roof survey."""
    yield SITE, 0, 30.1
    yield FRONT+[(15.7, -19.0), (25.9, -19.1), (25.4, 16.5)]+REAR, 30.1, 31.9
    yield FRONT+[(16.8, -19.0), (16.8, -15.8), (22.6, -15.9), (22.6, -2.0),
                 (25.6, -2.0), (25.4, 16.5)]+REAR, 31.9, 35.7
    yield FRONT+[(5.9, -18.9), (5.9, -15.7), (22.6, -15.9), (22.5, 16.5)]+REAR, 35.7, 46.6
    yield FRONT+[(1.0, -18.8), (1.0, -15.6), (13.2, -15.8), (13.2, -13.2), (20.0, -13.3),
                 (20.0, 2.1), (22.6, 2.1), (22.5, 16.5)]+REAR, 46.6, 47.9
    yield [(-30.2, 7.9), (-30.4, -15.4), (5.9, -15.7), (5.9, -13.1), (20.0, -13.3),
           (19.9, 16.5)]+REAR, 47.9, 53.4
    yield [(-25.4, 7.85), (-25.0, -12.2), (-.1, -12.5), (-.1, -11.0), (6.0, -11.0),
           (6.0, -13.1), (20.0, -13.3), (19.9, 16.5)]+REAR, 53.4, 57.5


def rooms(m, w, bays, z, top, width=1.32, rise=RISE, arched=False, trim=SPANDREL):
    """Sash with recessed-looking dark spandrels in vertical bays."""
    count = max(1, int((top-z)/rise+.25))
    rise = (top-z)/count
    for s in bays:
        if trim is SPANDREL:
            w.panel(s, z, width+.18, top-z-.45, trim, .04)
        for k in range(count):
            y = z+k*rise+.85
            h = rise-1.45
            tint = room_window(PANES[(k*7+int(s*3)) % 3], *w.pt(s, y))
            if arched and k == 0:
                w.arch(s, y, width, h+.25, tint, .09, 6)
            else:
                w.panel(s, y, width, h, tint, .09)
            if m.detail:
                w.panel(s, y+h*.5, width, .08, FRAME, .12)
                w.panel(s, y-.16, width+.22, .16, RIB, .13)


def pier(w, s, z, top, width, depth, tint, point=0):
    """A shaft that finishes above the parapet, making the broken skyline."""
    w.model.box(*w.xy(s), z, width, depth*2, top-z, tint, w.angle,
                top=False if point else None, bottom=False)
    if point:
        a = [w.xy(s-width/2, depth), w.xy(s+width/2, depth),
             w.xy(s+width/2, -.45), w.xy(s-width/2, -.45)]
        x, y = sum(p[0] for p in a)/4, sum(p[1] for p in a)/4
        w.model.prism(a, top, top+point, tint,
                      roof=[(x+(u-x)*.38, y+(v-y)*.38) for u, v in a])


def romanesque(m, w, groups, z, top, crest=.7, arched=False, wide=.95):
    """Grouped windows between slim buff ribs and heavy rubble piers."""
    for bays in groups:
        gap = bays[1]-bays[0] if len(bays) > 1 else 1.9
        rooms(m, w, bays, z, top, min(1.36, gap*.7), arched=arched)
        for a, b in zip(bays, bays[1:]):
            if m.detail:
                pier(w, (a+b)/2, z, top+crest*.45, .42, .22, RIB)
            else:
                w.panel((a+b)/2, z, .42, top-z, RIB, .2)
        for s in (bays[0]-gap/2-wide/2+.12, bays[-1]+gap/2+wide/2-.12):
            if wide/2 < s < w.length-wide/2+.1:
                pier(w, s, z, top+crest, wide, .32, STONE, .55)


def balcony(m, w, a, b):
    w.box((a+b)/2, BASE-.55, b-a, 1.1, 1.05, TRIM)
    if m.detail:
        n = max(2, round((b-a)/1.9))
        for i in range(n+1):
            w.box(a+.2+(b-a-.4)*i/n, BASE-1.25, .34, .8, .72, TRIM)
        for i in range(n):
            w.panel(a+(b-a)*(i+.5)/n, BASE-.36, .72, .66, "ab9a7b", .59)


def grid(m, w, z, top, spacing=3.2, rise=RISE, skip=()):
    """Plain punched windows of the later Pine Street wing."""
    n = max(1, round((w.length-1)/spacing))
    bays = [.5+(w.length-1)*(i+.5)/n for i in range(n) if i not in skip]
    rooms(m, w, bays, z, top, 1.5, rise, trim=PALE)


def tall_window(m, w, s, width=3.0, z=2.75, top=12.2):
    w.panel(s, z-.2, width+.44, top-z+.4, FRAME, .07)
    split = z+(top-z)*.43
    for a, b in ((z, split), (split+1.7, top)):
        for i in (-1, 1):
            x = s+i*width/4
            w.panel(x, a, width/2-.1, b-a, room_window(PANES[1], *w.pt(x, a)), .12)


def portal(m, w, s, width, height):
    r = width/2
    w.arch(s, 0, width+2.3, height+1.15, TRIM, .12, 20)
    w.arch(s, 0, width+.7, height+.35, "a99777", .18, 16)
    w.arch(s, 0, width, height, DARK, .24, 16)
    w.panel(s, 0, width, 3.7, FRAME, .28)
    for i in (-1, 1):
        w.panel(s+i*.78, .15, 1.35, 2.9, room_window("5d6158", *w.pt(s, 0)), .33)
    if m.detail:
        w.panel(s, 3.7, .13, height-3.7, FRAME, .3)
        w.panel(s, height-r, width, .13, FRAME, .31)
        # Plain blocks stand in for the carved voussoirs.
        for j in range(17):
            a = pi*j/16
            q = r+.76
            x, y = s+cos(a)*q, height-r+sin(a)*q
            w.panel(x, y-.24, .48, .48, "a3906f", .17)
        for j in range(5):
            for i in (-1, 1):
                w.panel(s+i*(r+.76), 1.1+j*1.15, .48, .48, "a3906f", .17)


def screen(m, w, a, b, z, spring, top, openings):
    """Open arches in the roof parapet, with real depth and sky behind."""
    step = (b-a)/openings
    thick = .75
    steps = 8 if m.detail else 5
    for i in range(openings):
        s = a+step*(i+.5)
        r = step*.29
        for lo, hi in ((s-step/2, s-r), (s+r, s+step/2)):
            w.box((lo+hi)/2, z, hi-lo, thick, top-z, STONE, -thick/2+.03)
        pts = [(s-r*cos(pi*j/steps), spring+r*sin(pi*j/steps)) for j in range(steps+1)]
        for (p, u), (q, v) in zip(pts, pts[1:]):
            f, k = .03, .03-thick
            m.quad(w.pt(p, u, f), w.pt(q, v, f), w.pt(q, top, f), w.pt(p, top, f), STONE)
            m.quad(w.pt(q, v, k), w.pt(p, u, k), w.pt(p, top, k), w.pt(q, top, k), STONE)
            m.quad(w.pt(p, u, k), w.pt(q, v, k), w.pt(q, v, f), w.pt(p, u, f), SPANDREL)
        m.quad(w.pt(s-r, top, .03), w.pt(s+r, top, .03),
               w.pt(s+r, top, .03-thick), w.pt(s-r, top, .03-thick), TRIM)
        w.box(s, z, 2*r, thick, 1.0, STONE, -thick/2+.03)
    for i in range(openings+1):
        pier(w, a+step*i, z-1, top+.7, 1.0, .4, STONE, 1.15)


def cooling(m, x, y, z):
    m.box(x, y, z, 6.3, 5.8, 3.0, metal("9ca8a6"), top="aeb8b5", bottom=False)
    for i in (-1, 1):
        m.column(x, y+i*1.45, z+3, 1.22, .42, metal("7f8b8a"), 14 if m.detail else 8, cap="4c5555")
        if m.detail:
            for a in (0, pi/2):
                m.box(x, y+i*1.45, z+3.43, 2.1, .2, .05, "a8b1ae", a, bottom=False)


def build(m):
    for ring, z, top in tiers():
        m.prism(ring, z if z else -2, top, STONE, ROOF)
        for w in m.walls(ring):
            if w.length > 2.2 and (m.detail or z > 46.5):
                m.box(*w.xy(w.length/2, -.2), top, w.length, .4, .55,
                      TRIM if z > 40 else STONE, w.angle, bottom=False)

    front = m.wall((-33.0, 8.0), (-33.3, -18.5))
    pearl = m.wall((-33.3, -18.5), (25.9, -19.1))
    bump = m.wall((-29.6, -19.3), (-20.5, -19.4))
    px = lambda *xs: [x+33.3 for x in xs]

    # The five-bay centre and its flanking pairs above the banking hall.
    wall_groups = [[1.9, 3.8], [7.0, 8.9], [12.0, 13.75, 15.5, 17.25, 19.0], [21.9, 23.8]]
    romanesque(m, front, wall_groups, BASE+.4, 47.9, arched=True)
    pier(front, 25.75, 0, 48.9, 1.5, .3, STONE, .7)
    for a, b in ((.7, 5), (5.8, 10.1), (10.9, 20.1), (20.7, 25)):
        balcony(m, front, a, b)

    romanesque(m, bump, [[3.1, 5.6]], BASE+.4, 50.9, arched=True)
    balcony(m, bump, .3, 8.8)
    romanesque(m, pearl, [px(-17.9, -15.8), px(-12.4, -10.5, -8.6, -6.7)],
               BASE+.4, 47.6, arched=True)
    romanesque(m, pearl, [px(-3.7, -1.4)], BASE+.4, 50.7, arched=True)
    romanesque(m, pearl, [px(2.6, 4.6)], BASE+.4, 46.4, arched=True)
    balcony(m, pearl, *px(-19.9, 5.9))

    # Banking hall. The modern tall windows keep their older rubble surrounds.
    portal(m, front, 15.5, 5.3, 10.2)
    front.arch(2.7, 0, 2.7, 5.7, TRIM, .1, 10)
    front.arch(2.7, 0, 2.1, 5.3, DARK, .17, 10)
    tall_window(m, front, 7.9, 2.1, 3, 8.2)
    tall_window(m, front, 22.9, 3.0)
    tall_window(m, bump, 4.55, 3.4)
    for s in px(-16.9, -11.6, -6.3, -1.0, 4.1):
        tall_window(m, pearl, s)
    for w, a, b in ((pearl, 0, 3.6), (bump, 0, 9.1), (pearl, 12.9, 39.2)):
        w.panel((a+b)/2, -1.5, b-a, 3.75, GRANITE, .06)
        w.box((a+b)/2, 2.15, b-a, .5, .28, TRIM)
    for a, b in ((0, 1.2), (4.2, 11.6), (19.4, 26.5)):
        front.panel((a+b)/2, -1.5, b-a, 3.2, GRANITE, .06)

    # Raised pavilions on Pearl, and the smaller shoulders in the north wing.
    for x1, x2, y1, y2, z, top in ((-28.4, -22.3, -19.3, -15.4, 47.9, 51.4),
                                   (-5.3, 1.0, -18.7, -15.5, 47.9, 51.0),
                                   (5.95, 13.2, -15.8, -13.1, 47.9, 50.5),
                                   (19.95, 22.55, 2.1, 16.5, 47.9, 49.9)):
        m.box((x1+x2)/2, (y1+y2)/2, z, x2-x1, y2-y1, top-z, STONE, top=ROOF, bottom=False)

    # Later wing: buff brick skin and evenly spaced sash.
    def skin(a, b, z, top, start=None, spacing=3.2, blank=False):
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length, top-z, PALE, .025)
        if not blank:
            grid(m, w, z if start is None else start, top-.3, spacing)
    skin((5.95, -18.9), (16.8, -19.0), 0, 35.7, 5.2)
    skin((16.8, -19.0), (25.9, -19.1), 0, 31.9, 5.2)
    skin((25.9, -19.1), (25.6, -2.0), 0, 31.9, 5.2)
    skin((25.6, -2.0), (25.4, 16.5), 0, 35.7, 5.2)
    skin((25.4, 16.5), (25.1, 26.9), 0, 30.1, 5.2)
    skin((16.8, -15.8), (22.6, -15.9), 31.9, 46.6)
    skin((5.9, -15.7), (16.8, -15.8), 35.7, 46.6)
    skin((22.6, -15.9), (22.55, -2.0), 31.9, 46.6)
    skin((22.55, -2.0), (22.5, 16.5), 35.7, 46.6)
    skin((13.2, -13.2), (20.0, -13.3), 46.6, 57.5)
    skin((20.0, -13.3), (20.0, 2.1), 46.6, 57.5)
    skin((20.0, 2.1), (19.9, 16.5), 49.9, 57.5)
    skin((25.1, 26.9), (-2.9, 25.4), 0, 30.1, 8.5, 5)
    skin((19.9, 16.5), (12.8, 16.5), 30.1, 57.5, 31)
    skin((-2.9, 25.4), (-2.9, 16), 0, 30.1, 12, 4.4)
    wing = m.wall((5.95, -18.9), (25.9, -19.1))
    for i in range(3):
        s = 3+i*4.4
        wing.panel(s, 0, 3.4, 4.2, FRAME, .07)
        for j in range(4 if m.detail else 0):
            wing.panel(s, .5+j*.9, 3.2, .07, "777873", .1)
    pine = m.wall((25.9, -19.1), (25.1, 26.9))
    for i in range(8):
        s = 3.4+i*5.6
        pine.panel(s, .2, 3.8, 3.9, FRAME, .07)
        pine.panel(s, .7, 3.3, 3.0, room_window(PANES[0], *pine.pt(s, .7)), .11)
    pine.box(pine.length/2, 4.55, pine.length, .5, .3, TRIM)

    # Lightwell side, plainer and set against the neighboring block.
    west = m.wall((-2.9, 7.6), (-33.0, 8.0))
    rooms(m, west, [4+i*4.4 for i in range(6)], 18.8, 47.7, 1.45, trim=PALE)

    # Two attic storeys, stepped up behind the lower street parapet.
    attic = m.wall((-30.2, 7.9), (-30.4, -15.4))
    romanesque(m, attic, [[4.4, 6.3], [9.2, 10.95, 12.7, 14.45, 16.2], [19.2, 21.1]], 48.3, 53.4)
    side = m.wall((-30.4, -15.4), (5.9, -15.7))
    romanesque(m, side, [[10.7+i*1.95 for i in range(7)], [32.6, 34.5]], 48.3, 53.4)
    top = m.wall((-25.4, 7.85), (-25.0, -12.2))
    romanesque(m, top, [[2.8, 4.7], [8.6, 10.5, 12.4, 14.3, 16.2]], 53.6, 57.5)
    flank = m.wall((-25.0, -12.2), (-.1, -12.5))
    romanesque(m, flank, [[1.9, 3.8], [8.5+i*2 for i in range(8)]], 53.6, 57.5)

    # Open Romanesque crest around the Wall and Pearl corner of the upper block.
    screen(m, top, 7.3, 19.6, 57.5, 60.1, 62.3, 2)
    screen(m, flank, .5, 6.4, 57.5, 60.1, 62.3, 1)

    # Roof housings use the two highest surveyed planes.
    low = [(12.85, 8.3), (12.85, 14.9), (3.7, 14.9), (3.7, 16), (-2.9, 16), (-2.9, 8.3)]
    high = [(-16.95, 7.8), (-16.95, .9), (4.95, .6), (5.05, 8.3), (-2.9, 8.35)]
    m.prism(low, 57.5, 61.2, PALE, ROOF)
    m.prism(high, 57.5, 67.0, masonry("c2ac8d"), ROOF)
    for w in m.walls(high)[:3]:
        w.box(w.length/2, 66.8, w.length, .35, .4, TRIM, -.12)
    cooling(m, 11.0, -1.0, 57.5)
    cooling(m, 2.6, -6.7, 57.5)
    m.box(16.7, 5.2, 57.5, 3.4, 9.8, 2.7, metal("d9d2bb"), bottom=False)
    m.box(1.8, 11.4, 61.2, 2.6, 2.6, 1.5, metal("9ca8a6"), bottom=False)
    if m.detail:
        m.box(16.7, 1.4, 60.2, 2.8, 2, .12, "697373", bottom=False)
        for y in (10.4, 12.2):
            m.beam((6, y, 61.9), (11.8, y, 61.9), .42, "93705d", 6)
        m.box(-13.6, 4.3, 67.0, 1.4, 1.4, .5, "8f5a48", bottom=False)
        m.box(-9.5, 4.3, 67.0, 1.8, 1.4, .3, "8eb0a1", bottom=False)
