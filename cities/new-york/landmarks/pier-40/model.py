"""Pier 40, Houston Street and the Hudson. A square cargo terminal of 1962 wrapped
around a sunken court of playing fields, with parking and more fields on its roof.

Local x runs east along the north wall and y north. Heights are above the pier
deck, which stands at 2.4 m NAVD88 in the lidar survey.
"""
from math import cos, hypot, pi, sin
from art import brick, circle, glass, lit, metal, pavers, room_window, turf, washed

ROOF, LOFT = 11.6, 6.0             # parking roof, upper roadway round the court
SW, SE, NE, NW = (-98.4,-109.3), (148.8,-109.3), (142.5,125.9), (-97.4,125.9)
OUTER = [SW, SE, NE, NW]
FX0, FX1, FY0, FY1 = -41.5, 89.5, -39.4, 69.7      # playing field
RX0, RX1, RY0, RY1 = -57.3, 99, -68, 84            # opening in the roof
BAND = 4.2

CONCRETE = "cbc4b5"
DECK = "d3cbbb"
PATCH = "9b9b9b"
FRAME = "b9ae9d"
WHITE = "e6e4db"
PALE = "a9d2e2"
AQUA = "6fb4d3"
NAVY = "34599a"
ENAMEL = "8595a8"
BLANK = "6485a8"
TAN = brick("c79a72")
ORANGE = brick("c07d55")
BUFF = brick("d3b590")
RUST = "744a3c"
ASPHALT = "77777a"
GRAVEL = "a89c93"
LINE = washed("f1f1e6")
YELLOW = washed("e0b548")
CLAY = washed("a94f3e")
GRASS = turf("3a7345")               # floodlit at night
ROOFGRASS = "4f9355"
DARKGRASS = "3f7d5c"
SHADE = "4b5560"
PANE = "56707f"
STEEL = metal("9ba3a6")
CARS = ("e9e9e6", "3b4048", "8d949b", "b7bcc0", "2c3138", "5d7890", "d8d9d6", "6d747b", "4a5058",
        "c9cbc8", "8e4039")

PLACE = dict(name="Pier 40", at=[-74.0130,40.7294], angle=-5.6987, group="park",
             order=20, anchor=[24,15,14], view=[2,-2,4,17.05,54,-32], detail=110,
             area=[(-147,-114),(149,-114),(142.5,130),(-103,130),(-104.5,-98),(-147,-98)],
             replace=[[(-144,-111),(150,-111),(143.5,127),(-99,127),(-100,-97),(-144,-97)]],
             clear=[[(-144,-111),(148.6,-111),(142.3,127),(-99,127),(-100,-97),(-144,-97)]])


def rect(x0, y0, x1, y1):
    return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]


def slab(m, x0, y0, x1, y1, z, tint):
    m.quad((x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z),tint)


def block(m, x0, y0, x1, y1, z, top, tint, cap=None):
    m.box((x0+x1)/2,(y0+y1)/2,z,x1-x0,y1-y0,top-z,tint,top=cap,bottom=False)


def stripe(m, x0, y0, x1, y1, z, tint=LINE, w=.22):
    k = w/2/hypot(x1-x0,y1-y0)
    u, v = -(y1-y0)*k, (x1-x0)*k
    m.quad((x0-u,y0-v,z),(x1-u,y1-v,z),(x1+u,y1+v,z),(x0+u,y0+v,z),tint)


def outline(m, x0, y0, x1, y1, z, tint=LINE):
    p = rect(x0,y0,x1,y1)
    for a, b in zip(p,p[1:]+p[:1]):
        stripe(m,*a,*b,z,tint)


def arc(m, x, y, r, a, b, z, tint, n=12):
    p = [(x+r*cos(a+(b-a)*i/n),y+r*sin(a+(b-a)*i/n)) for i in range(n+1)]
    for q, s in zip(p,p[1:]):
        stripe(m,*q,*s,z,tint)


def goal(m, x, y, z, dx, dy):
    """White goal frame. dx,dy is half its width; the net leans back."""
    a, b = (x-dx,y-dy), (x+dx,y+dy)
    for p in (a,b):
        m.beam((*p,z),(*p,z+2.4),.09,"f7f7f2",3)
    m.beam((*a,z+2.4),(*b,z+2.4),.09,"f7f7f2",3)


# ---------------------------------------------------------------- facades

def freight(m, w, bays, brick_from=None, brick_to=None, dado=None):
    """Two cargo floors in a concrete frame: roller doors below, ribbon windows above."""
    step = w.length/bays
    for i in range(bays):
        s = (i+.5)*step
        solid = i in (7,8,15)               # plain infill bays break the ribbon
        masonry = brick_from is not None and brick_from <= i < brick_to
        if masonry:
            w.panel(s,-1.6,step,6.8,ORANGE,.06)
            w.panel(s,6,step,4.7,ORANGE,.06)
        else:
            if dado:
                w.panel(s,-1.6,step,3.2,dado,.07)
            if i%4 != 3:
                w.panel(s,1.6 if dado else -1.2,step*.8,2.7 if dado else 4.9,PALE if i%3 else AQUA,.09)
            if not solid:
                w.panel(s,6.35,step*.92,1.45,PALE,.07)
        if solid and not masonry:
            continue
        for j in range(3):
            q = s+(j-1)*step*.29
            paint = room_window(PANE,*w.pt(q,8.1))
            if m.detail:
                w.panel(q,7.95,step*.25,1.75,paint,.11)
            elif paint.kind != 66:
                w.panel(q,7.95,step*.25,1.75,paint,.16)
        if not m.detail:
            w.panel(s,7.95,step*.83,1.75,glass(PANE),.11)
        elif not masonry and i%4 != 3:
            w.panel(s,4.4,step*.8,.65,glass(PANE),.11)
    w.box(w.length/2,5.2,w.length,.36,.75,FRAME,.06)
    w.box(w.length/2,10.75,w.length,.4,1.2,FRAME,.06)
    if m.detail:
        for i in range(bays+1):
            s = min(max(i*step,.35),w.length-.35)
            m.box(*w.xy(s,.12),-1.6,.65,.5,12.35,FRAME,w.angle,top=False,bottom=False)


def street_front(m, w):
    """West Street: tan brick at grade, blue-grey enamel panels over it, two drives in."""
    y = lambda north: north-SE[1]           # distance along the wall, from the south corner
    drives = [(y(-24.2),y(-15.8)),(y(-11.8),y(-3.4))]
    cuts = [0]+[t for d in drives for t in d]+[w.length]
    for a, b in zip(cuts[::2],cuts[1::2]):
        m.quad(w.pt(a,-1),w.pt(b,-1),w.pt(b,4.4),w.pt(a,4.4),TAN)
    m.quad(w.pt(0,4.4),w.pt(w.length,4.4),w.pt(w.length,ROOF),w.pt(0,ROOF),ENAMEL)
    for a, b in drives:
        for s in (a,b):
            m.quad(w.pt(s,0,0),w.pt(s,0,-9),w.pt(s,4.4,-9),w.pt(s,4.4,0),"8b7663")
            m.quad(w.pt(s,0,0),w.pt(s,4.4,0),w.pt(s,4.4,-9),w.pt(s,0,-9),"8b7663")
        m.quad(w.pt(a,0,-9),w.pt(b,0,-9),w.pt(b,4.4,-9),w.pt(a,4.4,-9),SHADE)
        m.quad(w.pt(a,4.4,0),w.pt(b,4.4,0),w.pt(b,4.4,-9),w.pt(a,4.4,-9),"70706c")
        m.light(*w.xy((a+b)/2,-3),3.6,9,"ffcf92")
    # Blank panels stand where the printed banners hang.
    w.box(y(-14),4.6,21.5,.3,6.6,BLANK,.12)
    w.box(y(-34),4.7,9.5,.3,6.3,BLANK,.12)
    w.box(w.length/2,11,w.length,.36,.95,"d9d9d2",.06)
    w.box(w.length/2,4.25,w.length,.22,.3,"d9d9d2",.05)
    n = 60
    for i in range(n):
        s = (i+.5)*w.length/n
        if y(-39.5) < s < y(-2.5):
            continue
        if i%5 in (1,2) or i%11 == 6:
            paint = room_window(PANE,*w.pt(s,7.6))
            if m.detail or paint.kind != 66 or i%5 == 1:
                w.panel(s,6.9,2.2,2.3,paint,.08)
        if m.detail:
            w.panel(s-w.length/n/2,4.55,.16,6.45,"d5dade",.09)
            if i%6 == 3:
                w.panel(s,2.7,2.6,.9,"5d8a74",.06)


# ---------------------------------------------------------------- cargo masts

def gantry(m, along, base, inward, start, stop, portals):
    """Rusted burton frame above a pier edge. Lidar puts its chords 17.4 and 19.4 m
    up, and the taller hatch portals at 23.9 and 25.9 m."""
    def p(s, d, z):
        return (s,base+inward*d,z) if along == "x" else (base+inward*d,s,z)
    n = round((stop-start)/10.1)
    posts = [start+(stop-start)*i/n for i in range(n+1)]
    r, sides = (.2,4) if m.detail else (.3,3)
    low = start
    for a, b in portals+[(stop,stop)]:
        if a > low:
            for z in (17.4,19.4):
                m.beam(p(low,0,z),p(a,0,z),r*1.15,RUST,sides)
        if b > a:
            for z in (23.9,25.9):
                m.beam(p(a,0,z),p(b,0,z),r*1.15,RUST,sides)
            for s in (a,(a+b)/2,b):
                m.beam(p(s,0,ROOF),p(s,0,25.9),r*1.1,RUST,sides)
                m.beam(p(s,5.2,ROOF),p(s,0,21.5),r*.8,RUST,3)
        low = b
    tall = lambda s: any(a-.5 <= s <= b+.5 for a,b in portals)
    for s in posts:
        if not tall(s):
            m.beam(p(s,0,ROOF),p(s,0,19.4),r,RUST,3)
            m.beam(p(s,5,ROOF),p(s,0,17.4),r*.8,RUST,3)
    if m.detail:
        for a, b in zip(posts,posts[1:]):
            if tall(a) or tall(b):
                continue
            c = (a+b)/2
            m.beam(p(a,0,17.4),p(c,0,19.4),.1,RUST,3)
            m.beam(p(c,0,19.4),p(b,0,17.4),.1,RUST,3)


# ---------------------------------------------------------------- court

def court(m):
    z = .52                                 # clears the map's ground, which rises toward the street
    m.cap(rect(FX0-7.5,FY0-7.5,FX1+7.5,FY1+7.5),z,"8f8c86",(rect(FX0,FY0,FX1,FY1),))
    slab(m,FX0,FY0,FX1,FY1,z,GRASS)
    # Ballfield clay. Positions follow the 2024 layout by eye.
    for x, y, r in ((-37.5,65.5,4),(-37.5,48,2.2),(-20.5,65.5,2.2),(-20.5,48.5,2.2),(-29,57,2),
                    (85.5,65.5,4),(85.5,48.5,2.2),(68.5,65,2.2),(68.5,48.5,2.2),(77,57,2),
                    (-38,-36,3.2),(-37.5,-9.5,3.2),(-11.5,-9.5,3.2),(-11.5,-35.5,3.2),(-25,-22.5,2.8),
                    (86,-36,3),(86,-19,2.2),(69,-36,2.2),(69,-19,2.2),(77.5,-27.5,2.4)):
        x0, y0 = max(x-r,FX0+.4), max(y-r,FY0+.4)
        ring = [(min(max(a,FX0+.4),FX1-.4),min(max(b,FY0+.4),FY1-.4))
                for a,b in circle(x,y,r,10 if m.detail else 6)]
        m.cap(ring,z+.09,CLAY)
    if m.detail:
        l = z+.18
        outline(m,-31,-13,81,39,l)                      # football
        for x in (-21.5,71.5): stripe(m,x,-13,x,39,l)
        stripe(m,24.6,FY0+3,24.6,FY1-3,l,YELLOW)
        for x0, x1 in ((-38,22.5),(26.5,86.5)):         # two soccer pitches, north-south
            c = (x0+x1)/2
            stripe(m,x0,15,x1,15,l,YELLOW)
            arc(m,c,15,9,0,2*pi,l,YELLOW,18)
            for e, d in ((FY1-3.5,-1),(FY0+3.5,1)):
                for hw, dep in ((19,15),(9,5.4)):
                    stripe(m,c-hw,e,c-hw,e+d*dep,l,YELLOW)
                    stripe(m,c+hw,e,c+hw,e+d*dep,l,YELLOW)
                    stripe(m,c-hw,e+d*dep,c+hw,e+d*dep,l,YELLOW)
        arc(m,-38,-36,39,0,pi/2,l,LINE,14)
        for x, y in ((-7.5,67),(56.5,67),(-7.5,-36.8),(56.5,-36.8)): goal(m,x,y,z,3.6,0)
        for x, y in ((-39.6,18),(87.6,18)): goal(m,x,y,z,0,2.4)

    # Ground floor behind the columns, open to the field on all four sides.
    d = 7.5
    back = [(FX0-d,FY0-d),(FX1+d,FY0-d),(FX1+d,FY1+d),(FX0-d,FY1+d)]
    inner = rect(FX0,FY0,FX1,FY1)
    for (a,b),(c,e) in zip(zip(back,back[1:]+back[:1]),zip(inner,inner[1:]+inner[:1])):
        w = m.wall(b,a)
        m.quad((*b,0),(*a,0),(*a,5.1),(*b,5.1),SHADE)
        w.panel(w.length/2,.1,w.length-1,1.5,"34518a",.05)
        # Slab edge
        m.quad((*e,4.9),(*c,4.9),(*c,LOFT+.35),(*e,LOFT+.35),CONCRETE)
        edge = m.wall(e,c)
        n = round(edge.length/9.9)
        for i in range(n+1):
            s = min(max(i*edge.length/n,.5),edge.length-.5)
            m.box(*edge.xy(s,-.55),0,.8,.8,4.9,FRAME,edge.angle,top=False,bottom=False)
        if m.detail:
            m.quad((*c,4.9),(*e,4.9),(*b,4.9),(*a,4.9),"85857f")
            m.beam((*edge.xy(0,-.2),LOFT+1.35),(*edge.xy(edge.length,-.2),LOFT+1.35),.07,"3b3f42",3)
            for i in range(n*2+1):
                q = edge.xy(i*edge.length/(n*2),-.2)
                m.beam((*q,LOFT+.3),(*q,LOFT+1.35),.05,"3b3f42",3)

    # Upper roadway with its ballast strip and two ramp slots.
    g = [(FX1,-47),(FX1,FY0),(FX0,FY0),(FX0,FY1),(FX1,FY1),(FX1,71.3),(88,74.2),(84.5,76.6),(80,77.2),
         (-39.5,77.2),(-45,75.6),(-48.2,72),(-49.2,67),(-49.2,-47)]
    m.cap(g[::-1],LOFT,GRAVEL)
    hole = [(FX1,-47),(FX1,71.3),(88,74.2),(84.5,76.6),(80,77.2),(-39.5,77.2),(-45,75.6),(-48.2,72),
            (-49.2,67),(-49.2,-47)]
    dive = [(38,-56.6),(82,-56.6),(86.5,-54.5),(88.6,-50.5),(88.9,-47.6),(38,-47.6)]
    slot = rect(94.2,-43,98.6,-8)
    m.cap(rect(RX0-2.4,RY0-2.4,RX1+2.4,RY1+2.4),LOFT,ASPHALT,(hole,dive,slot))
    for ring, low in ((dive,lambda x,y:LOFT-(x-38)*.107),(slot,lambda x,y:LOFT+(y+8)*.103)):
        pts = [(x,y,max(low(x,y),.5)) for x,y in ring]
        for i in range(1,len(pts)-1):
            m.tri(pts[0],pts[i],pts[i+1],"8b8a88")
        for a, b in zip(pts,pts[1:]+pts[:1]):
            m.quad(b,a,(*a[:2],LOFT+.8),(*b[:2],LOFT+.8),CONCRETE)
            if m.detail:
                m.quad(a,b,(*b[:2],LOFT+.8),(*a[:2],LOFT+.8),CONCRETE)
    # Ramp from the roadway up to roof parking.
    x0, x1, x2, y0, y1 = RX0, -35.5, 25, -57, -47.2
    m.quad((x1,y0,ROOF),(x2,y0,LOFT+.04),(x2,y1,LOFT+.04),(x1,y1,ROOF),DECK)
    slab(m,x0,y0,x1,y1,ROOF,DECK)
    m.quad((x0,y0,LOFT),(x1,y0,LOFT),(x1,y0,ROOF),(x0,y0,ROOF),CONCRETE)
    m.tri((x1,y0,LOFT),(x2,y0,LOFT),(x1,y0,ROOF),CONCRETE)
    m.quad((x1,y1,LOFT),(x0,y1,LOFT),(x0,y1,ROOF),(x1,y1,ROOF),CONCRETE)
    m.tri((x2,y1,LOFT),(x1,y1,LOFT),(x1,y1,ROOF),CONCRETE)
    for y in (y0+.15,y1-.15):
        m.beam((x0,y,ROOF+.8),(x1,y,ROOF+.8),.1,"6e7071",3)
        m.beam((x1,y,ROOF+.8),(x2,y,LOFT+.85),.1,"6e7071",3)
    if m.detail:
        for a, b in zip(g[5:],g[6:]):
            stripe(m,*a,*b,LOFT+.12,YELLOW,.5)
        stripe(m,-53.5,-60,-53.5,76,LOFT+.1,YELLOW)
        stripe(m,-49,80.6,88,80.6,LOFT+.1,YELLOW)

    # Upper storey, set back beneath the roof eave.
    k = 2.4
    ring = rect(RX0-k,RY0-k,RX1+k,RY1+k)
    for a, b in zip(ring,ring[1:]+ring[:1]):
        w = m.wall(b,a)
        m.quad((*b,LOFT),(*a,LOFT),(*a,ROOF-.9),(*b,ROOF-.9),WHITE)
        n = round(w.length/9.9)
        for i in range(n):
            s = (i+.5)*w.length/n
            if i%5 == 3:
                w.panel(s,LOFT+.05,4.6,3.5,SHADE,.06)
                continue
            for j in (-1,1):
                paint = room_window(PANE,*w.pt(s+j*2,7.6))
                w.panel(s+j*2,LOFT+1.25,1.9,1.7,paint,.06)
    ring = rect(RX0,RY0,RX1,RY1)
    for a, b in zip(ring,ring[1:]+ring[:1]):
        spans = [(b,a)]
        if a[0] == b[0] == RX0:             # leave the ramp mouth open
            spans = [((RX0,RY0),(RX0,-57)),((RX0,-47.2),(RX0,RY1))]
        for p, q in spans:
            m.quad((*p,ROOF-1),(*q,ROOF-1),(*q,ROOF+.5),(*p,ROOF+.5),"dedcd2")

    # Floodlights on the ballast strip, at their lidar positions.
    for y, xs, face in ((72.8,(-36.9,-26.5,-12.6,1.5,14.5,27.9,40.6,53.5,67.7,77.9),-1),
                        (-42.4,(-39,-26.8,-11.6,-.8,11.5,25.4,38,50.6,63.2,78.2),1)):
        for i, x in enumerate(xs):
            floodlight(m,x,y,LOFT,22.6,face,i%3 == 1)


def floodlight(m, x, y, z, top, face, glow):
    m.beam((x,y,z),(x,y,top),.23 if m.detail else .28,"7f888c",4 if m.detail else 3)
    m.box(x,y+face*.25,top-.5,2.7,.35,.65,"d9dcda",bottom=False)
    m.quad(*[(x+s*1.25,y+face*.46,h) for s,h in ((face,top-.45),(-face,top-.45),(-face,top+.1),(face,top+.1))],
           lit("fff3d4"))
    if glow:
        m.light(x,y+face*9,z+.4,17,"dcecd0")


# ---------------------------------------------------------------- roof

BIG = rect(103.6,-107,144.6,-43.4)          # soccer field over the southeast corner
SMALL = rect(41,-105,84,-73.6)
BRICKS = rect(85.2,-105,102.4,-73.6)
GREEN = rect(117,-41.6,142,-6.5)
LOT = [(103.6,-41.6),(116.2,-41.6),(116.2,-5.7),(142.2,-5.7),(140.7,56),(103.6,56)]


def roof(m):
    band = rect(RX0-BAND,RY0-BAND,RX1+BAND,RY1+BAND)
    m.cap(OUTER,ROOF,DECK,(band,BIG,SMALL,BRICKS,GREEN,LOT))
    m.cap(BIG,ROOF,DARKGRASS)
    m.cap(SMALL,ROOF,ROOFGRASS)
    m.cap(BRICKS,ROOF,pavers("a5806f"))
    m.cap(GREEN,ROOF,"5cae88")
    m.cap(LOT,ROOF,PATCH)
    x0, y0, x1, y1 = RX0-BAND, RY0-BAND, RX1+BAND, RY1+BAND
    for r, t in (((x0,y0,x1,RY0),WHITE),((x0,RY1,x1,y1),WHITE),((RX1,RY0,x1,RY1),WHITE),
                 ((x0,RY0,RX0,-57),WHITE),((x0,-57,RX0,-47.2),DECK),((x0,-47.2,RX0,RY1),WHITE)):
        slab(m,*r,ROOF,t)
    for a, b in zip(OUTER,OUTER[1:]+OUTER[:1]):
        w = m.wall(a,b)
        w.box(w.length/2,ROOF,w.length,.35,.45,FRAME,-.2)

    # Field lines and fences
    if m.detail:
        outline(m,107,-103.5,141,-47,ROOF+.12,"cfe3e4")
        stripe(m,107,-75.2,141,-75.2,ROOF+.12,"cfe3e4")
        arc(m,124,-75.2,8,0,2*pi,ROOF+.12,"cfe3e4",14)
        outline(m,43.5,-102.5,67.5,-76,ROOF+.12)
        outline(m,70.5,-102.5,81.5,-76,ROOF+.12)
        for y in (-104.4,-46.2): goal(m,124,y,ROOF,3.2,0)
        for i in range(8):                              # tables on the green deck
            m.box(120.8 if i%2 else 137.5,-38+i*4.1,ROOF,1.5,2.6,.75,"8fc7e2",bottom=False)
        for y in (-80,-86,-101): m.box(97,y,ROOF,5.5,2.6,.8,metal("ccd0d0"),bottom=False)
        for ring, h in ((BIG,5.5),(SMALL,3.6)):
            for a, b in zip(ring,ring[1:]+ring[:1]):
                n = round(hypot(b[0]-a[0],b[1]-a[1])/8)
                for i in range(n):
                    q = tuple(p+(r-p)*i/n for p,r in zip(a,b))
                    m.beam((*q,ROOF),(*q,ROOF+h),.07,"33383b",3)
                for z in (h,h*.5): m.wire((*a,ROOF+z),(*b,ROOF+z),.04,"3f4548")
    for x, y in ((104,-42.6),(103.8,-66),(104,-84.7),(147,-46),(147.6,-66),(148,-85)):
        side = 1 if x < 120 else -1
        m.beam((x,y,ROOF),(x,y,20.2),.15,STEEL,3)
        m.box(x+side*.3,y,19.6,.4,2,.6,"d9dcda",bottom=False)
        m.quad(*[(x+side*.52,y+s,z) for s,z in ((side*.9,19.7),(side*-.9,19.7),(side*-.9,20.1),(side*.9,20.1))][::-1],
               lit("fff3d4"))
        if y == -66: m.light(x+side*12,y,ROOF+.4,19,"dcecd0")

    # Double-arm parking lamps from the survey.
    for x, y in ((-80,-90),(-40,-90),(1.5,-90),(.9,107),(42.4,107),(83,107),(123,106),(122.8,67.5)):
        if m.detail:
            m.beam((x,y,ROOF),(x,y,19.8),.12,RUST,3)
            for s in (-1,1):
                m.beam((x,y,19.6),(x,y+s*3.9,20.5),.08,RUST,3)
        m.light(x,y,ROOF+.5,11,"ffc488")

    # Stair and lift heads at the corners of the court.
    for x0, y0, x1, y1 in ((-64.9,80.6,-60.6,88.5),(-65.6,-46.9,-61.3,-39.2),
                           (99.5,82.8,103.7,90.5),(93.9,-47.5,102.8,-43.4)):
        block(m,x0,y0,x1,y1,ROOF-(1 if x0 == 93.9 else 0),14.6,"b8b5ac","8f918f")

    # Tan brick office penthouse. Every level comes from the survey.
    block(m,114.8,11,130,41,ROOF,16,BUFF,"b9b6ae")
    block(m,114.8,3,122.6,11,ROOF,16,BUFF,"b9b6ae")
    block(m,121.8,41,130.4,45.3,ROOF,16,BUFF,"b9b6ae")
    block(m,117.8,41,121.8,51.2,ROOF,15.2,BUFF,"b9b6ae")
    block(m,121.8,45.3,130.4,51.4,ROOF,19.6,BUFF,"c4c0b6")
    block(m,115.2,3.6,120,15,16,16.9,"a9aaa6")
    block(m,119.6,37,124.4,40.4,16,17.3,"96604c")
    m.beam((123.6,47.3,19.6),(123.6,47.3,23.3),.09,STEEL,3)
    for a, b, n in (((114.8,41),(114.8,3),9),((130,11),(130,41),7)):
        w = m.wall(a,b)
        for i in range(n):
            s = (i+.5)*w.length/n
            w.panel(s,ROOF+1.3,2.1,1.5,room_window(PANE,*w.pt(s,13)),.06)

    cars(m)


def cars(m):
    """A generic scatter of parked cars. Rows follow the marked bays by eye."""
    rows = []                               # fixed line, first, last, pitch, along x?
    for y, a, b in ((121.6,-78,136),(108.5,-14,120),(103.3,-14,120),(90.8,-24,94)): rows.append((y,a,b,True))
    for x, a, b in ((-93.5,-96,90),(-76,-94,38),(-70.8,-86,50),(-64.2,-34,74)): rows.append((x,a,b,False))
    for y, a, b in ((-74.8,-56,32),(-87,-52,22),(-92.2,-48,18),(-104,-62,34)): rows.append((y,a,b,True))
    for x, a, b in ((106.2,-36,76),(113.2,-39,-6),(139,2,98)): rows.append((x,a,b,False))
    seed = 40
    for line, a, b, across in rows:
        t = a
        while t < b:
            seed = (seed*1103515245+12345)&0x7fffffff
            r = seed>>8
            t += 2.75
            if r%100 < 27:
                t += 2.75*(r%3 == 0)
                continue
            tint = CARS[(r>>7)%len(CARS)]
            x, y = (t,line) if across else (line,t)
            w, d = (1.85,4.5) if across else (4.5,1.85)
            if m.detail:
                m.box(x,y,ROOF+.25,w,d,.65,tint,bottom=False)
                m.box(x,y,ROOF+.9,w*(.84 if across else .52),d*(.52 if across else .84),.55,
                      "35414b",top=tint,bottom=False)
            else:
                slab(m,x-w/2,y-d/2,x+w/2,y+d/2,ROOF+1.1,tint)


def build(m):
    south, east, north, west = m.walls(OUTER)
    for w in (south,north,west):
        m.quad(w.pt(0,-2),w.pt(w.length,-2),w.pt(w.length,ROOF),w.pt(0,ROOF),WHITE)
    freight(m,south,24,22,24)
    freight(m,north,24,0,2,NAVY)
    freight(m,west,23)
    street_front(m,east)
    roof(m)
    court(m)
    gantry(m,"x",126.1,-1,-84,106,[(-52,-34),(76,106)])
    gantry(m,"x",-109.6,1,-98,106,[(-56,-38),(76,106)])
    gantry(m,"y",-98.8,1,-58,95,[(-50,-36)])

    # One-storey shed on the finger pier.
    block(m,-141.6,-109,-98.6,-99.4,-2,6.1,WHITE,"a39f97")
    w = m.wall((-141.6,-109),(-98.6,-109))
    for i in range(6):
        w.panel((i+.5)*w.length/6,-1.2,5.4,4.7,"4f9a6c" if i < 2 else PALE,.06)
        if m.detail: w.panel((i+.5)*w.length/6,3.8,5.4,1.1,glass(PANE),.06)
    w.box(w.length/2,5.3,w.length,.3,.8,FRAME,.05)
    if m.detail:
        # White rail along the river aprons.
        path = [(142,130.2),(-102.8,130.2),(-104.4,-97.4),(-145.5,-97.4),(-147,-101),(-145.4,-113.9),(148,-113.9)]
        for a, b in zip(path,path[1:]):
            n = max(1,round(hypot(b[0]-a[0],b[1]-a[1])/6))
            pts = [tuple(p+(r-p)*i/n for p,r in zip(a,b)) for i in range(n+1)]
            with m.drape():
                for p, q in zip(pts,pts[1:]):
                    m.box(*p,0,.13,.13,1.15,"eef0ec",bottom=False)
                    m.beam((*p,1.1),(*q,1.1),.07,"eef0ec",3)
