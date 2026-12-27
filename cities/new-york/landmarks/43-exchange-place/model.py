"""43 Exchange Place, built as the Wall Street Exchange Building.

Local axes stay on east and north. The street front faces south by southwest.
"""
from math import atan2, cos, pi, sin
from art import ashlar, brick, glass, metal, room_window, warm

PLACE = dict(name="43 Exchange Place", at=[-74.0103182, 40.7061475], angle=0,
             group="building", detail=58, replace=[[0, 0, 4, 4]],
             anchor=[-1, 0, 104], view=[-1, -5, 88, 18.7, 45, 17])

# Street corner to corner, then the two party lines and the rear court.
WEST, EAST = (-17.6, -5), (9.7, -17.6)
PLAN = [WEST, EAST, (18.1, .8), (3.5, 7.5), (6.4, 13.7), (-6.4, 19.6)]
# Roof deck, bulkhead and plant levels from the survey faces.
DECK, HOUSE, PLANT = 100.1, 103.3, 102.9
BULKHEAD = [(-10.7, 2.2), (-7.9, .9), (-6.7, 3.8), (-2.9, 2.1),
            (-.6, 7.1), (-3.4, 8.4), (-4.4, 6.3), (-8, 7.9)]
YARD = [(.1, 1.5), (6.6, -1.5), (3.5, -8.2), (11.4, -12), (17.3, 0), (2.7, 6.7)]

BASE, SHAFT, CROWN = 13.2, 21.2, 80.3
BAYS = 5

GRANITE = ashlar("aaa59b")
STONE = ashlar("d9d0bf")
TRIM = "e3dac8"
SHADE = "b7ac99"
BRICK = brick("b7a288")
SASH = metal("4a4c4b")
PANE = "566a76"
DARK = glass("35434c")
DECKING = "bbb3a5"


def pair(m, w, s, z, h, width=1.55, gap=.95):
    """Two sash windows, each occupied or dark on its own."""
    for side in (-1, 1):
        x = s + side*(width+gap)/2
        if m.detail:
            w.panel(x, z-.1, width+.2, h+.2, SASH, .05)
        w.panel(x, z, width, h, room_window(PANE, *w.pt(x, z)), .09)
        if m.detail:
            w.panel(x, z+h*.5, width, .1, SASH, .13)
            w.panel(x, z-.28, width+.42, .2, TRIM, .16)


def street(m, w):
    pitch = w.length / BAYS
    centre = [pitch*(i+.5) for i in range(BAYS)]

    # Banded granite piers with deep, tall openings between them.
    for i in range(BAYS+1):
        s = min(max(i*pitch, .95), w.length-.95)
        if m.detail:
            w.box(s, -.8, 2.05, .95, 2.1, GRANITE, .3)
            for j in range(9):
                w.box(s, 1.42+j*1.1, 1.85, .7, .98, GRANITE, .3)
        else:
            w.panel(s, -.8, 1.9, 12.1, GRANITE, .62)
    for i, s in enumerate(centre):
        door = i == BAYS//2
        w.panel(s, .1 if door else 1.4, 3.7, 9.9 if door else 8.6, SASH, .06)
        for j, (z, h) in enumerate([(.3, 3.4), (4.4, 2.7), (7.6, 2.2)]):
            if not door and not j:
                z, h = 1.6, 2.4
            lamp = (door and not j) or (i == 0 and j == 1) or (i == 3 and j == 2)
            w.panel(s, z, 3.35, h, warm("8f7a5b") if lamp else DARK, .12)
        if m.detail:
            for u in (-.6, .6):
                w.panel(s+u, 1.6, .11, 8.2, SASH, .18)
            if door:
                w.box(s, 4, 3.7, 1.3, .32, TRIM, .55)
            else:
                w.panel(s, -.8, 3.7, 2.1, GRANITE, .16)
            w.box(s, 10.2, 1, .8, 1.35, TRIM, .45)
    w.box(w.length/2, 11.3, w.length, 1.1, 1.3, STONE, .35)
    w.box(w.length/2, 12.6, w.length, 1.7, .6, TRIM, .5)

    # Two transition storeys, fifteen in the shaft and five in the crown.
    ranges = [(BASE, SHAFT, 2), (SHAFT+.9, CROWN, 15), (CROWN+.9, 98.6, 5)]
    for k, (low, high, rows) in enumerate(ranges):
        step = (high-low)/rows
        for i in range(BAYS+1):
            s = min(max(i*pitch, .6), w.length-.6)
            width = 1.2 if k != 2 else 1.05
            if m.detail:
                w.box(s, low, width, .5, high-low, STONE, .16)
                if k == 2:
                    w.box(s, high-1.1, 1.35, .75, .8, TRIM, .25)
            else:
                w.panel(s, low, width, high-low, STONE, .36)
        for s in centre:
            for j in range(rows):
                z = low+j*step
                if m.detail:
                    if k == 2 and j < rows-1:
                        w.panel(s, z+step-.62, 4.05, .72, SHADE, .1)
                    elif k == 0:
                        w.panel(s, z+.12, 4.1, .55, SHADE, .1)
                pair(m, w, s, z+(.72 if k == 2 else 1.08), 2.15)
    for z in (SHAFT, CROWN):
        w.box(w.length/2, z, w.length, 1.05, .9, TRIM, .3)
        if m.detail:
            for i in range(24):
                w.box((i+.5)*w.length/24, z-.42, .5, .6, .42, STONE, .28)
    # A shallow cornice under a plain rebuilt parapet.
    w.box(w.length/2, 98.6, w.length, 1.5, .75, TRIM, .45)
    if m.detail:
        for i in range(30):
            w.box((i+.5)*w.length/30, 98.12, .42, .85, .48, STONE, .38)


def court(m, w, count):
    """Plain buff brick with single windows around the light court."""
    for i in range(count):
        s = 1.1+(i+.5)*(w.length-2.2)/count
        for j in range(24):
            z = 5.2+j*3.92
            if m.detail:
                w.panel(s, z-.2, 1.65, .2, TRIM, .1)
                w.panel(s, z, 1.45, 2, SASH, .05)
                w.panel(s, z+.98, 1.25, .09, SASH, .13)
            w.panel(s, z+.1, 1.25, 1.8, room_window(PANE, *w.pt(s, z)), .09)


def coping(m, ring, z, top, thick, paint, cap=TRIM):
    """An upright wall with an inner face, set inside the given outline."""
    for w in m.walls(ring):
        w.box(w.length/2, z, w.length, thick, top-z, paint, -thick/2, top=cap)


def roof(m):
    coping(m, PLAN, DECK, 101.1, .42, STONE)
    m.prism(BULKHEAD, DECK, HOUSE, "ddd6c8", "c9c2b4")
    coping(m, YARD, DECK, PLANT, .3, SHADE)

    # House tank on its steel stand, at the northwest end of the plant yard.
    x, y = 3.9, 2.75
    m.column(x, y, DECK, 1.7, .8, SASH, 8, cap=False)
    m.column(x, y, DECK+.8, 2.25, 2.9, "9d7c5a", 16, cap=False)
    m.column(x, y, DECK+3.7, 2.4, .75, "c39c6c", 16, upper=.12)
    if m.detail:
        for z in (101.5, 102.4, 103.2):
            m.column(x, y, z, 2.29, .08, SASH, 16, cap=False)

    # The twin-cell cooling tower keeps its surveyed plan and bearing.
    turn = atan2(EAST[1]-WEST[1], EAST[0]-WEST[0])
    cx, cy = 9.73, -6.86
    m.box(cx, cy, DECK+.45, 6.9, 5.3, 2.65, metal("a9afae"), turn, top="8f9695", bottom=False)
    axis = m.wall((cx, cy), (cx+cos(turn), cy+sin(turn)))
    for s in (-1.7, 1.7):
        a, b = axis.xy(s)
        m.column(a, b, DECK+3.1, 1.45, .4, metal("c3c8c6"), 14, cap="3f474a")
        if m.detail:
            for q in (0, pi/2):
                m.box(a, b, DECK+3.51, 2.5, .14, .06, metal("9aa19f"), turn+q, bottom=False)
            m.column(a, b, DECK+3.51, .34, .16, metal("b3b8b6"), 8)
    # Air handlers inside the yard, then two units along its west wall.
    for a, b, sx, sy, h in [(13.4, -1.4, 3, 2, 1.7), (9.3, 1, 2.4, 1.7, 1.3),
                            (1.7, -2.3, 1.9, 1.7, 1.7), (1.4, -5, 2, 1.9, 1.5)]:
        m.box(a, b, DECK, sx, sy, h, "a7aba6", turn, bottom=False)
    if not m.detail:
        return
    # Low planters on the terrace, by the street parapet.
    front = m.wall(WEST, EAST)
    for s in (3.5, 7.5, 11.5, 15.5, 19.5):
        front.box(s, DECK, 1.8, .6, .5, "8b7a66", -1.2, top="647a4e")
    door = m.wall(BULKHEAD[0], BULKHEAD[1])
    door.panel(1.5, DECK+.05, 1.1, 2.1, SASH, .04)


def build(m):
    m.prism(PLAN, -.8, DECK, BRICK, DECKING)
    walls = m.walls(PLAN)
    front = walls[0]
    front.panel(front.length/2, -.8, front.length, DECK+.8, STONE, .02)
    street(m, front)
    # The east and west sides are blank party walls.
    court(m, walls[2], 5)
    court(m, walls[3], 2)
    court(m, walls[4], 4)
    roof(m)
