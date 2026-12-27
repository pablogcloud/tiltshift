"""Pier A. An 1886 pier shed with a clock tower over the Hudson, joined to
a three-story shore house.

Local x runs along the pier toward the shore and y toward Wagner Park.
The survey ground climbs from the river to the plaza, so the deck is level
at DECK and meets the plaza at the shore end. Building heights count from BASE.
"""
from math import atan2, cos, hypot, pi, sin
from art import glass, lit, metal, rectangle, room_window, standing_seam, washed, window

DECK, BASE = 1.22, 1.30
HALF = 6.68                                  # half the surveyed width
WEST, SHED, JOIN, ANNEX, EAST = -49.44, -46.97, 22.47, 34.2, 49.44
EAVE, RIDGE, HIGH, PEAK = 7.75, 11.8, 12.75, 17.1
BAY = 3.62                                   # sixteen arches on each long side
TX, TY, TW = -45.03, -4.83, 4.0              # clock tower

IVORY, STONE, TRIM = "f0e7d2", "ddd2bc", "fbf5e6"
ROOF, COPPER = standing_seam("75695f"), standing_seam("7db39b")
SHAFT, LOUVER, SKYLIGHT = metal("80574a"), "51453f", glass("71868c")
CAP = metal("aab0ae")
PANE, DOOR, DARK = "4a6673", "8a8274", "3d4341"
BOARDS, EDGE, UNDER, PILE = "ad9d8a", "c9bda9", "675d53", "8b8069"
STEEL, BENCH = metal("4b5154"), "a5694b"

# Municipal pier outline, less the memorial dock that branches to the south.
OUTLINE = [(35.4,14.14),(-62.27,13.55),(-48.88,-18.45),(2.88,-18.13),(6.74,-19.32),
           (9.36,-13.22),(10.5,-10.8),(21,-10.5),(21,-7.4),(35.4,-7.4)]
WALK = [(6.74,-19.32),(23.84,-27.6),(26.9,-21.07),(9.36,-13.22)]
# Open water between the shed and the south promenade. Positions are estimates.
WELLS = [(-29.4,-23.6),(-19.4,-10),(-3,7.6)]
WELL = (-12.3,-7.35)

PLACE = dict(name="Pier A", at=[-74.0179127,40.7044013], angle=9.03, group="attraction",
             view=[-4,-2,7,18.7,49,36], detail=70, anchor=[TX,TY,BASE+22.7],
             replace=[[0,0,99.4,13.8]], clear=[[-18.1,16.1,3,3]],
             pierCut=[[(-62.9,13.9),(-49.1,-18.75),(2.88,-18.3),(35.6,-7),(35.6,14.5)],
                      [(2.88,-18.3),(6.74,-19.42),(9.46,-13.1)],
                      [(6.74,-19.42),(23.84,-27.8),(27.1,-21),(9.36,-13)],
                      [(20,-13),(35.6,-13),(35.6,-6.9),(20,-6.9)],
                      [(34,-7.4),(50.7,-7.4),(50.7,7.4),(34,7.4)]])


def side(m, a, b, north):
    """Long wall seen from outside, plus a map from local x to its length."""
    if north:
        return m.wall((b,HALF),(a,HALF)), lambda x: b-x
    return m.wall((a,-HALF),(b,-HALF)), lambda x: x-a


def opening(m, w, s, z, n, h, sash=.92, gap=.16, seed=None):
    """One room's group of sash windows inside a pale painted surround."""
    width = n*sash+(n-1)*gap
    paint = room_window(PANE,*w.pt(s,z))
    if not m.detail:
        w.panel(s,z,width,h,paint,.09)
        return
    w.panel(s,z-.14,width+.34,h+.34,TRIM,.05)
    for i in range(n):
        t = s-width/2+sash/2+i*(sash+gap)
        w.panel(t,z,sash,h,paint,.09)
        w.panel(t,z+h*.5,sash,.09,TRIM,.12)
    w.box(s,z-.24,width+.5,.3,.12,TRIM,.08)


def band(m, w, z, h, out=.24, tint=TRIM):
    w.box(w.length/2,z,w.length+out*1.2,out*2,h,tint)


def fan_door(m, w, s, z, width, h, occupied=False):
    """French doors below a fanlight. The pier is vacant, so few are lit."""
    n = 8 if m.detail else 4
    if m.detail:
        w.arch(s,z,width+.4,h+.2,TRIM,.05,n)
    w.arch(s,z,width,h,window(PANE) if occupied else glass(PANE),.09,n)
    if m.detail:
        spring = z+h-width/2
        w.panel(s,spring-.12,width,.2,TRIM,.13)
        for i in (-1,0,1):
            w.panel(s+i*width*.25,z,.12,spring-z-.1,TRIM,.13)
        for a in (.27,.5,.73):
            p, q = [w.pt(s+r*cos(pi*a),spring+.08+r*sin(pi*a),.13) for r in (.1,width*.46)]
            m.wire(p,q,.035,TRIM)


def railing(m, path, step=2.4):
    for a, b in zip(path,path[1:]):
        m.beam((*a[:2],a[2]+1.08),(*b[:2],b[2]+1.08),.05 if m.detail else .08,STEEL,4 if m.detail else 3)
        if not m.detail:
            continue
        n = max(1,round(hypot(b[0]-a[0],b[1]-a[1])/step))
        turn = atan2(b[1]-a[1],b[0]-a[0])
        for h in (.2,.5,.8):
            m.wire((*a[:2],a[2]+h),(*b[:2],b[2]+h),.018,STEEL)
        for i in range(n):
            x, y, z = (p+(q-p)*(i+.5)/n for p,q in zip(a,b))
            m.box(x,y,z,.07,.1,1.06,STEEL,turn,bottom=False)


def deck(m):
    holes = [rectangle((a+b)/2,(WELL[0]+WELL[1])/2,b-a,WELL[1]-WELL[0]) for a,b in WELLS]
    ring = OUTLINE[::-1]
    ring = OUTLINE if sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(OUTLINE,OUTLINE[1:]+OUTLINE[:1]))>0 else ring
    m.cap(ring,DECK,BOARDS,[h[::-1] for h in holes])
    for path in [ring]+[h[::-1] for h in holes]:
        m.sides(path,DECK-.5,path,DECK,EDGE)
        m.sides(path,-1.8,path,DECK-.5,UNDER)
    # The survey plaza is lower on this side. Two short ramps run down to it.
    def ramp(path, tops):
        top = [(*p,z) for p,z in zip(path,tops)]
        m.quad(*top,BOARDS)
        for (p,a),(q,b) in zip(zip(path,tops),list(zip(path,tops))[1:]+[(path[0],tops[0])]):
            m.quad((*p,-1.8),(*q,-1.8),(*q,b),(*p,a),EDGE)
    ramp([(21,-10.5),(35.4,-10.2),(35.4,-7.4),(21,-7.4)],[DECK,.80,.80,DECK])
    ramp(WALK,[DECK,.46,.54,DECK])

    d = DECK
    railing(m,[(33.5,13.93,d),(-61.9,13.33,d),(-48.7,-18.2,d),(2.7,-17.9,d)])
    railing(m,[(6.9,-19.15,d),(23.7,-27.3,.47)])
    railing(m,[(26.6,-21.2,.54),(9.6,-13.1,d),(10.65,-10.65,d),(21,-10.3,d),(35.2,-10,.8)])
    for a,b in WELLS:
        y, v = WELL
        railing(m,[(a-.15,v,d),(a-.15,y-.15,d),(b+.15,y-.15,d),(b+.15,v,d)])
    # Timber fenders stand just outside the deck.
    for a,b,n in [((32,14.4),(-61.6,13.84),27),((-62.4,13),(-49.3,-18.3),11),((-47.6,-18.74),(1.6,-18.44),15)]:
        for i in range(0,n+1,1 if m.detail else 2):
            t = i/n
            x, y = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
            tall = 1.5+.35*(i%3==0)
            m.column(x,y,-1.8,.2 if m.detail else .26,DECK+tall+1.8,PILE,6 if m.detail else 4)
    if m.detail:
        for x,y in [(-55,8),(-54.2,4),(-52.6,0),(-51.4,-4.2),(-45,-10.2),(-41,-10.2),(-37,-10.2),(-33,-10.2),
                    (-45,-14.2),(-39,-14.2)]:
            for v,w,h in [(0,.75,.74),(-.72,.28,.44),(.72,.28,.44)]:
                m.box(x,y+v,d+h-.07,2.1,w,.07,BENCH)
            m.box(x,y,d,.12,1.5,.42,DARK,bottom=False)
            m.box(x,y,d+.4,.12,.4,.27,DARK,bottom=False)


def shed(m):
    b = BASE
    m.prism(rectangle((WEST+JOIN)/2,0,JOIN-WEST,2*HALF),-1,b+4.4,STONE,False)
    m.prism(rectangle((SHED+JOIN)/2,0,JOIN-SHED,2*HALF),b+4.4,b+EAVE,IVORY,False)
    m.quad(*[(x,y,b+4.7) for x,y in [(WEST-.2,-HALF-.2),(SHED,-HALF-.2),(SHED,HALF+.2),(WEST-.2,HALF+.2)]],"b8aea0")
    # Main roof, hipped toward the river.
    y, tip, x0 = HALF+.35, -40.3, SHED-.35
    lo, hi = b+EAVE, b+RIDGE
    m.quad((x0,-y,lo),(JOIN,-y,lo),(JOIN,0,hi),(tip,0,hi),ROOF)
    m.quad((JOIN,y,lo),(x0,y,lo),(tip,0,hi),(JOIN,0,hi),ROOF)
    m.tri((x0,y,lo),(x0,-y,lo),(tip,0,hi),ROOF)
    m.beam((tip,0,hi-.1),(tip,0,hi+1.1),.09,COPPER,4,.03)
    slope = (hi-lo)/y

    for north in (False,True):
        sign = 1 if north else -1
        w, at = side(m,SHED,JOIN,north)
        low, near = side(m,WEST,JOIN,north)
        band(m,low,b+4.35,.5)
        band(m,w,b+EAVE-.32,.32,.36)
        for k in range(16):
            x = JOIN-BAY*(k+.5)
            fan_door(m,w,at(x),b+.1,2.72,3.85,k in ((6,) if north else (3,11)))
            if k in (7,8):
                continue
            if k in (1,5,10,14):
                oriel(m,x,sign)
            else:
                opening(m,w,at(x),b+5.1,2,2.15)
        # Shallow two-bay pavilion at the center of each side.
        x = JOIN-8*BAY
        p = rectangle(x,sign*(HALF+.2),2*BAY-.2,.7)
        m.prism(p,b+4.4,b+8.05,IVORY,ROOF,bottom=True)
        f = m.wall((x+3.5,HALF+.55),(x-3.5,HALF+.55)) if north else m.wall((x-3.5,-HALF-.55),(x+3.5,-HALF-.55))
        band(m,f,b+7.8,.3,.16)
        m.tri(f.pt(0,b+8.1),f.pt(7,b+8.1),f.pt(3.5,b+8.75),TRIM)
        for i in (0,1):
            a, c = (f.pt(0,b+8.1),f.pt(3.5,b+8.75)) if i==0 else (f.pt(3.5,b+8.75),f.pt(7,b+8.1))
            back = [(q[0],sign*(HALF-.9),q[2]) for q in (a,c)]
            m.quad(a,c,back[1],back[0],ROOF)
        for i in range(3 if north else 4):
            n = 3 if north else 4
            opening(m,f,7*(i+.5)/n,b+5.1,2 if north else 1,2.2,.8 if north else .95)

        # River end: tall sashes, a triple window and a cross gable.
        for x in ([-48.2,-44.8,-42,-38.6] if north else [-48.2,-42.6,-39.6,-36.9]):
            opening(m,low,near(x),b+.85,1,2.7,.96)
        if north:
            low.panel(near(-36.6),b,1.25,2.9,TRIM,.05)
            low.panel(near(-36.6),b,.95,2.6,glass(PANE),.09)
        x = -38.5
        opening(m,w,at(x),b+5.1,3,2.15,.86)
        for u in ((-42.4,-45.1) if north else (-41.9,)):
            opening(m,w,at(u),b+5.1,2 if u!=-41.9 else 1,2.15,.8)
        gable(m,(x,sign*(y+.05)),(0,-sign),2.95,lo,2.25,slope)

    # Balcony, small west gable and the upper terrace door.
    gable(m,(x0-.05,3.7),(1,0),2.6,lo,2,slope*y/(tip-x0))
    west = m.wall((SHED,HALF),(SHED,-HALF))
    for v,n in ((4.6,1),(2.2,1),(-.6,1)):
        opening(m,west,HALF-v,b+(4.75 if v==2.2 else 5.2),n,2.45 if v==2.2 else 2,1.05)
    front = m.wall((WEST,HALF),(WEST,-HALF))
    band(m,front,b+4.35,.5)
    fan_door(m,front,HALF,b+.1,3.2,3.75)
    for s in (2.35,2*HALF-2.35):
        opening(m,front,s,b+.85,1,2.7,1.05)
    if m.detail:
        for i in range(15):
            front.arch(.55+i*(2*HALF-1.1)/14,b+3.86,.5,.44,UNDER,.06,4)
        for s in (HALF-2.3,HALF+2.3):
            front.box(s,b+2.45,.2,.24,.4,lit("ffce8d"),.15)
    railing(m,[(SHED,HALF,b+4.8),(WEST,HALF,b+4.8),(WEST,-HALF,b+4.8),(SHED-.1,-HALF,b+4.8)],1.9)
    for v in (-HALF+.15,HALF-.15):
        m.beam((WEST+.15,v,b+4.7),(WEST+.15,v,b+9.2),.055,TRIM,4,.03)

    # Four ventilators, a square cupola, metal shafts and one chimney.
    for x in (13.4,2.6,-15.5,-30):
        m.box(x,.15,b+10.4,2.9,2.9,2.1,SHAFT,bottom=False)
        base = rectangle(x,.15,3.2,3.2)
        m.prism(base,b+12.5,b+13.2,SKYLIGHT,CAP,roof=rectangle(x,.15,1.5,1.5))
        if m.detail:
            m.box(x,.15,b+12.42,3.2,3.2,.1,CAP)
            m.box(x,.15,b+13.2,1.7,1.7,.16,CAP)
            for w in m.walls(rectangle(x,.15,2.9,2.9)):
                for i in range(3):
                    w.panel(.55+i*.9,b+11.45,.74,.8,LOUVER)
    x = JOIN-8*BAY
    m.box(x,0,b+10.4,2.7,2.7,2.2,IVORY,top=False,bottom=False)
    m.prism(rectangle(x,0,3.2,3.2),b+12.6,b+14,ROOF,False,roof=rectangle(x,0,.05,.05))
    for w in m.walls(rectangle(x,0,2.7,2.7)):
        w.panel(1.35,b+11.8,2.1,.6,glass(PANE),.05)
    for u,v,top in ((-12.4,3.7,11.9),(-6.2,3.9,11.8),(8.4,3.7,11.7),(-41,-3,12.9)):
        m.box(u,v,b+8.2,1.5,1.5,top-8.2,SHAFT,bottom=False)
        if m.detail:
            m.box(u,v,b+top,1.75,1.75,.14,ROOF)


def oriel(m, x, sign):
    """Three-sided projecting window over a tapered foot."""
    b = BASE
    pts = [(x-1.45,HALF-.05),(x+1.45,HALF-.05),(x+.95,HALF+.68),(x-.95,HALF+.68)]
    ring = pts if sign>0 else [(p,-q) for p,q in pts[::-1]]
    foot = [(x+(p-x)*.45,sign*(HALF-.05)+(q-sign*(HALF-.05))*.25) for p,q in ring]
    m.prism(foot,b+4.35,b+4.98,TRIM,False,roof=ring)
    m.prism(ring,b+4.98,b+EAVE-.02,IVORY,ROOF)
    paint = room_window(PANE,x,sign*HALF,b+5.1)
    for w in m.walls(ring):
        if w.length>2.5:
            continue
        broad = w.length>1.5
        for s in ((.5,1.4) if broad and m.detail else (w.length/2,)):
            w.panel(s,b+5.2,(.78 if m.detail else 1.6) if broad else .55,2.1,paint,.05)


def gable(m, at, back, half, z, rise, slope):
    """Pedimented wall gable whose roof dies into the slope behind it."""
    x, y = at
    u, v = back
    run = rise/slope
    a, c = (x+v*half,y-u*half,z), (x-v*half,y+u*half,z)
    top = (x,y,z+rise)
    end = (x+u*run,y+v*run,z+rise)
    m.tri(c,a,top,IVORY)
    m.tri(a,end,top,ROOF)
    m.tri(c,top,end,ROOF)
    if m.detail:
        n = (-u*.06,-v*.06)
        for p in (a,c):
            m.beam((p[0]+n[0],p[1]+n[1],p[2]),(top[0]+n[0],top[1]+n[1],top[2]),.12,TRIM,4)
        ring = [(x+n[0]+v*.42*cos(pi*i/4),y+n[1]-u*.42*cos(pi*i/4),z+rise*.42+.42*sin(pi*i/4)) for i in range(8)]
        for i in range(1,7):
            m.tri(ring[0],ring[i+1],ring[i],LOUVER)


def shore(m):
    b = BASE
    cx, w = (JOIN+EAST)/2, EAST-JOIN
    m.prism(rectangle(cx,0,w,2*HALF),-1,b+4.4,STONE,False)
    m.prism(rectangle(cx,0,w,2*HALF),b+4.4,b+HIGH-.4,IVORY,False)
    y = HALF+.4
    m.prism(rectangle(cx,0,w+.8,2*y),b+HIGH-.4,b+HIGH,TRIM,ROOF,bottom=True)
    lo, hi = b+HIGH, b+PEAK
    def hip(x0, x1, r0, r1):
        m.quad((x0,-y,lo),(x1,-y,lo),(r1,0,hi),(r0,0,hi),ROOF)
        m.quad((x1,y,lo),(x0,y,lo),(r0,0,hi),(r1,0,hi),ROOF)
        m.tri((x0,y,lo),(x0,-y,lo),(r0,0,hi),ROOF)
        m.tri((x1,-y,lo),(x1,y,lo),(r1,0,hi),ROOF)
    hip(JOIN-.4,ANNEX,28.3,28.35)
    hip(ANNEX,EAST+.4,39.8,43.9)
    slope = (hi-lo)/y
    mid = b+15.7
    drop = (mid-lo)/slope
    m.quad((28.3,-drop,lo),(39.8,-drop,lo),(39.8,0,mid),(28.3,0,mid),ROOF)
    m.quad((39.8,drop,lo),(28.3,drop,lo),(28.3,0,mid),(39.8,0,mid),ROOF)

    bays = (36.95,41.82,46.69)
    for north in (False,True):
        sign = 1 if north else -1
        w, at = side(m,JOIN,EAST,north)
        band(m,w,b+4.35,.45)
        band(m,w,b+8.35,.28,.16)
        for x in bays:
            for z,h in ((1.05,2.35),(5.25,2.25),(9.2,2)):
                opening(m,w,at(x),b+z,2,h,.98)
        # The lower wing keeps a row of small third-floor sashes.
        for i in range(8):
            opening(m,w,at(23.4+i*1.42),b+9.75,1,1.6,.96)
        opening(m,w,at(25.4),b+5.1,3,2.25,.86)
        opening(m,w,at(30.9),b+5.1,2,2.25)
        opening(m,w,at(31),b+1,2,2.65,.96)
        if north:
            w.panel(at(25),b,2.1,3.35,TRIM,.05)
            w.panel(at(25),b,1.7,3.05,glass(PANE),.09)
        else:
            opening(m,w,at(25.6),b+1,2,2.65,.96)
        for x in (34.6,39.45,44.2,49.0):
            for z,h in ((4.8,3.55),(8.63,3.7)):
                if m.detail:
                    w.box(at(x),b+z,.5,.3,h,TRIM,.05)
        if m.detail:
            w.box(at(41.82),b+4.8,2.6,.8,.12,TRIM,.3)
            w.box(at(41.82),b+4.9,2.5,.08,.5,DOOR,.66)
        # Round-headed dormer, with its barrel cut by the hip.
        n = 8 if m.detail else 5
        arc = [(41.82+2.35*cos(pi*i/n),lo+1.6*sin(pi*i/n)) for i in range(n+1)]
        for (a,p),(c,q) in zip(arc,arc[1:]):
            f = [(a,sign*y,p),(c,sign*y,q)]
            r = [(c,sign*(y-(q-lo)/slope),q),(a,sign*(y-(p-lo)/slope),p)]
            face = [f[0],f[1],r[0],r[1]]
            m.quad(*(face if sign>0 else face[::-1]),ROOF)
            k = .82
            inner = [(41.82+(u-41.82)*k,sign*(y+.03),lo+(z-lo)*k) for u,z in ((a,p),(c,q))]
            hub, near = (41.82,sign*y,lo), (41.82,sign*(y+.03),lo)
            pair = (f[0],f[1]) if sign<0 else (f[1],f[0])
            m.tri(hub,*pair,TRIM)
            m.tri(near,*(inner if sign<0 else inner[::-1]),LOUVER)

    # Plaza front: three bays, a wide carriage arch and a plain pediment.
    w = m.wall((EAST,-HALF),(EAST,HALF))
    band(m,w,b+4.35,.45)
    band(m,w,b+8.35,.28,.16)
    for z,h in ((5.25,2.25),(9.2,2)):
        opening(m,w,1.9,b+z,1,h,1.1)
        opening(m,w,2*HALF-1.9,b+z,1,h,1.1)
        opening(m,w,HALF,b+z,3,h,1.02)
    w.arch(HALF,b,3.6,4.1,TRIM,.06,8 if m.detail else 5)
    w.arch(HALF,b,3,3.75,DOOR,.1,8 if m.detail else 5)
    for s in (1.9,2*HALF-1.9):
        w.panel(s,b,1.75,3.1,TRIM,.06)
        w.panel(s,b+.1,1.2,2.7,glass(PANE),.1)
        if m.detail:
            w.box(s,b+3.05,2.2,.7,.14,TRIM,.2)
            m.tri(w.pt(s-1.1,b+3.19,.5),w.pt(s+1.1,b+3.19,.5),w.pt(s,b+3.72,.5),TRIM)
            m.quad(w.pt(s-1.1,b+3.19,.5),w.pt(s,b+3.72,.5),w.pt(s,b+3.72),w.pt(s-1.1,b+3.19),ROOF)
            m.quad(w.pt(s,b+3.72,.5),w.pt(s+1.1,b+3.19,.5),w.pt(s+1.1,b+3.19),w.pt(s,b+3.72),ROOF)
        w.box(s,-.5,2.3,1.5,b+.45,STONE,.6)
    if m.detail:
        w.panel(HALF,b+.05,.08,3.6,UNDER,.13)
        for s in (.3,4.2,2*HALF-4.2,2*HALF-.3):
            for z,h in ((4.8,3.55),(8.63,3.7)):
                w.box(s,b+z,.5,.3,h,TRIM,.05)
    for s in (HALF-2.35,HALF+2.35):
        w.box(s,b+2.5,.3,.34,.62,lit("ffce8d"),.2)
    # Blank name panel below the pediment.
    x = EAST+.42
    m.box(x-.9,0,lo-.02,1.8,5.6,.8,IVORY)
    gable(m,(x+.02,0),(-1,0),3,lo+.78,1.5,.75)
    if m.detail:
        m.box(x,0,lo+.12,.1,4.6,.5,TRIM)
    m.column(EAST-.9,0,lo,.1,b+22.5-lo,TRIM,6 if m.detail else 4,.06)
    m.column(EAST-.9,0,b+22.45,.17,.2,TRIM,6 if m.detail else 4)


def tower(m):
    b = BASE
    t = rectangle(TX,TY,TW,TW)
    m.prism(t,b+4.75,b+16.5,IVORY,False)
    m.box(TX,TY,b+13.15,TW+.36,TW+.36,.8,TRIM)      # deliberately blank
    m.box(TX,TY,b+16.45,TW+.75,TW+.75,.32,TRIM)
    m.prism(rectangle(TX,TY,TW+.7,TW+.7),b+16.77,b+21.4,COPPER,False,roof=rectangle(TX,TY,.08,.08))
    m.beam((TX,TY,b+21.2),(TX,TY,b+22.6),.07,COPPER,4,.02)
    if m.detail:
        m.ellipsoid(TX,TY,b+21.65,.17,.17,.2,COPPER,6,4)
    for w in m.walls(t):
        c = TW/2
        if m.detail:
            w.arch(c,b+9.75,1.3,2.75,TRIM,.05,6)
            w.panel(c,b+9.0,2.9,.16,TRIM,.06)
        w.arch(c,b+9.9,.84,2.4,glass(PANE),.09,6 if m.detail else 4)
        for s in (.36,TW-.36):
            w.panel(s,b+14.15,.42,2.1,LOUVER,.05)
        z, n = b+15.2, 20 if m.detail else 10
        def disc(r, tint, out):
            ring = [w.pt(c+r*cos(2*pi*i/n),z+r*sin(2*pi*i/n),out) for i in range(n)]
            for i in range(1,n-1):
                m.tri(ring[0],ring[i],ring[i+1],tint)
        disc(1.14,TRIM,.06)
        disc(1.03,DARK,.09)
        disc(.58,washed("ece3c9"),.12)
        def hand(a, r0, r1, wide, tint, out):
            p, q = [(c+r*sin(a),z+r*cos(a)) for r in (r0,r1)]
            u, v = wide*cos(a), -wide*sin(a)
            m.quad(w.pt(p[0]-u,p[1]-v,out),w.pt(q[0]-u,q[1]-v,out),
                   w.pt(q[0]+u,q[1]+v,out),w.pt(p[0]+u,p[1]+v,out),tint)
        if m.detail:
            for i in range(12):
                hand(pi*i/6,.68,.95,.04,"e8dcb9",.12)
        hand(2*pi*(10+1/6)/12,-.1,.55,.06,"d8b768",.15)
        hand(2*pi/6,-.12,.88,.045,"d8b768",.17)
        if m.detail:
            # Small louvered vent halfway up each copper slope.
            r = w.length/2+.1
            p = [w.pt(c+u,b+h,out) for u,h,out in ((-.26,18.5,-.45),(.26,18.5,-.45),(.26,19.2,-.45),(-.26,19.2,-.45))]
            m.quad(*p,LOUVER)
            q = [w.pt(c+u,b+19.2,-1.05) for u in (.26,-.26)]
            m.quad(p[3],p[2],*q,COPPER)


def build(m):
    deck(m)
    shed(m)
    shore(m)
    tower(m)
    for x in (-32,-12,8):
        m.light(x,-9,BASE+2.4,6,"ffc78a")
    m.light(EAST+2,0,BASE+2.4,6,"ffc78a")
