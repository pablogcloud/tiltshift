"""Pier 11 at Wall Street. A concrete ferry pier with its glass and steel
terminal, four floating landings, gangways and boarding ramps. No vessels.

Local x runs out along the pier into the East River, y toward the Brooklyn
Bridge. Survey elevations keep their spacing around the pier deck. The map's
shore is lower than the real one, so a gentle apron meets it.
"""
from math import atan2, cos, hypot, pi, sin, tau
from art import glass, lit, metal, window

G = 1.7                  # pier deck above the river
SHORE = .98              # where the apron meets the map's waterfront
P = 1.25                 # boarding platforms on the barges
HULL = .72               # barge decks


def Z(navd):
    """Survey elevation to model height. The surveyed deck lies at 2.15 m."""
    return navd-2.15+G


DECK = "a4aaae"
APRON = "a9aeb0"
TIP = "c6bdad"
SLAB = "8f8f8a"
TIMBER = "8b7a62"
WEATHERED = "746b59"
STEEL = metal("9ca7a8")
GALV = metal("b9c1c2")
DARK = metal("3d464c")
MONO = metal("39434a")
RUST = "94655a"
HULLSIDE = "6d4b43"
GRATE = "aeb4b4"
SAND = "cbb17e"
PANEL = "dde2d9"
ROOF = "bdb6a6"
SOFFIT = "7e898d"
SLATE = "59636b"
SLAT = "d58f4c"
CLAD = "d9bd97"
PINK = "c4606a"
BLUE = "2f66b1"
YELLOW = "dcb95c"
WOOD = "a28c72"

MAIN = [(-73.4,-8.6),(71,-8.6),(71,11.5),(-73.4,11.5)]
# Outer platform and the little bridge to it, from the city pier survey.
OUTER = [(73.9,-1.6),(79,-7.7),(93.3,-7.7),(93.4,10.8),(91.5,12.4),(73.9,12.1)]

PLACE = dict(name="Pier 11/Wall Street", at=[-74.00614075,40.70312701], angle=-49.6,
             group="attraction", view=[9,0,2,18.3,54,4], anchor=[-19,4,10], detail=62,
             area=[(-73.4,-9.8),(94,-9.8),(94,12.6),(-73.4,12.6)],
             replace=[[-33,5,84,17]],
             clear=[[10.5,0,167,27]],
             roadCut=[[(-73.2,-12),(-58,-12),(-58,11.02),(-73.2,11.02)],
                      [(-58,-27),(94,-27),(94,35),(-58,35)]],
             pierCut=[[(-73.4,-13),(94,-13),(94,11.02),(-73.4,11.02)],
                      [(-72.1,11),(94,11),(94,13.2),(-72.1,13.2)],
                      [(-63.5,13),(-58.5,13),(-58.5,19),(-63.5,19)],
                      [(-46,13),(-14,13),(-14,34),(-52,34),(-52,20)],
                      [(12,13),(44,13),(44,34),(5,34),(5,20)],
                      [(-41,-26),(-2,-26),(-2,-12.9),(-41,-12.9)],
                      [(8,-26),(46,-26),(46,-12.9),(8,-12.9)]])


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def ccw(ring):
    area = sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(ring,ring[1:]+ring[:1]))
    return ring if area>0 else ring[::-1]


def deck_z(x):
    return SHORE+(G-SHORE)*max(0,min(1,(x+73.4)/11.4))


def slab(m, ring, low, high, side, top):
    m.prism(ccw(ring),low,high,side,cap=top)


def plate(m, a, b, c, d, thick, top, side):
    """A sloping slab with corners in counterclockwise order."""
    low = [(*p[:2],p[2]-thick) for p in (a,b,c,d)]
    up = [a,b,c,d]
    m.quad(*up,top)
    m.quad(*low[::-1],side)
    for i in range(4):
        j = (i+1)%4
        m.quad(low[i],low[j],up[j],up[i],side)


def rail(m, path, tint=STEEL, step=2.4, h=1.08, mesh=3):
    """Pipe rail on flat posts. Woven infill is a few taut lines."""
    for a,b in zip(path,path[1:]):
        length = hypot(b[0]-a[0],b[1]-a[1])
        turn = atan2(b[1]-a[1],b[0]-a[0])
        up = lambda p,k: (*p[:2],p[2]+k)
        m.beam(up(a,h),up(b,h),.05 if m.detail else .085,tint,4 if m.detail else 3)
        n = max(1,round(length/step))
        if m.detail:
            for i in range(mesh):
                m.wire(up(a,.2+.27*i),up(b,.2+.27*i),.014,"98a2a3")
        for i in range(0,n+1,1 if m.detail else 9):
            x,y,z = mix(a,b,i/n)
            m.box(x,y,z,.08,.12,h,tint,turn,top=False,bottom=False)


def truss(m, a, b, width, tint=GALV, floor=GRATE, thick=.18, h=1.15):
    """A gangway or boarding ramp between two centre points."""
    length = hypot(b[0]-a[0],b[1]-a[1])
    nx,ny = -(b[1]-a[1])/length*width/2,(b[0]-a[0])/length*width/2
    corner = lambda p,s: (p[0]+s*nx,p[1]+s*ny,p[2])
    plate(m,corner(a,-1),corner(b,-1),corner(b,1),corner(a,1),thick,floor,STEEL)
    for s in (-1,1):
        p,q = corner(a,s),corner(b,s)
        up = lambda r,k: (*r[:2],r[2]+k)
        m.beam(up(p,h),up(q,h),.07,tint,4 if m.detail else 3)
        n = max(2,round(length/1.7)) if m.detail else 1
        for i in range(n+1):
            c = mix(p,q,i/n)
            m.beam(c,up(c,h),.045,tint,3)
            if m.detail and i<n:
                e = mix(p,q,(i+1)/n)
                m.beam(up(c,0 if i%2 else h),up(e,h if i%2 else 0),.035,tint,3)
        if m.detail:
            m.wire(up(p,h*.5),up(q,h*.5),.02,"aab2b2")


def cobra(m, x, y):
    """Tall curved street lamp reaching from the south rail across the deck."""
    top = Z(10.35)
    path = [(x,y,G),(x,y+.35,G+4.6),(x,y+1.15,G+6.9),(x,y+2.5,top-.15),(x,y+4.7,top)]
    if not m.detail:
        path = [path[0],path[2],path[4]]
    for i,(a,b) in enumerate(zip(path,path[1:])):
        m.beam(a,b,.1 if i==0 else .075,GALV,5 if m.detail else 3)
    m.box(x,y+5,top-.12,.34,.95,.14,lit("ffe6b8"),top=GALV)
    m.light(x,y+5,top-.2,15,"ffcb8c",True)


def lantern(m, x, y, z=P, h=3.5):
    """Black harbor lantern with a small conical hat."""
    m.column(x,y,z,.075,h,DARK,5 if m.detail else 3,cap=False)
    m.column(x,y,z+h,.17,.34,lit("ffe2ae"),6 if m.detail else 4,.22,cap=False)
    m.column(x,y,z+h+.34,.46,.2,DARK,8 if m.detail else 4,0)
    m.light(x,y,z+h+.1,8,"ffc682",True)


def monopile(m, x, y, top, inward):
    """Steel guide pile with a cone cap, held by the barge's collar."""
    n = 12 if m.detail else 6
    m.column(x,y,-1,.58,top-.45+1,MONO,n,cap=False)
    m.column(x,y,top-.45,.62,.45,GALV,n,0)
    if m.detail:
        dx,dy = inward
        for s in (-1,1):
            ox,oy = -dy*s*.78,dx*s*.78
            m.beam((x-dx*.8+ox,y-dy*.8+oy,HULL+.12),(x+dx*1.6+ox,y+dy*1.6+oy,HULL+.12),.13,DARK,4)
        m.beam((x-dx*.8-dy*.78,y-dy*.8+dx*.78,HULL+.12),(x-dx*.8+dy*.78,y-dy*.8-dx*.78,HULL+.12),.13,DARK,4)


def dolphin(m, x, y, top, seed=0):
    """Three timber piles tied together."""
    if not m.detail:
        m.column(x,y,-.8,.45,top+.8,WEATHERED,3,.4)
        return
    for i in range(3):
        a = tau*i/3+seed
        m.column(x+.42*cos(a),y+.42*sin(a),-.8,.2,top+.8-.12*i,(WEATHERED,"7f745f","69624f")[i],6)
    m.column(x,y,top-.75,.64,.16,DARK,8,cap=False)


def barge(m, origin, axis, side, ramps, piles, lamps):
    """Floating landing. s runs along the hull, t away from the pier."""
    L,W = 32.9,10.45
    ux,uy = axis
    tx,ty = -uy*side,ux*side
    at = lambda s,t: (origin[0]+ux*s+tx*t,origin[1]+uy*s+ty*t)
    box = lambda s0,s1,t0,t1: [at(s0,t0),at(s1,t0),at(s1,t1),at(s0,t1)]
    r = .5
    hull = [at(r,0),at(L-r,0),at(L,r),at(L,W-r),at(L-r,W),at(r,W),at(0,W-r),at(0,r)]
    slab(m,hull,-.6,HULL,HULLSIDE,RUST)
    slab(m,box(5.6,27.2,.9,8.6),HULL-.02,P,DARK,GRATE)
    # Worn walking route between the gangway and both boarding ramps.
    z = P+.03
    for ring in (box(ramps[0]-.8,ramps[0]+.8,2.2,4.6),box(ramps[1]-.8,ramps[1]+.8,2.2,4.6),
                 box(ramps[0]+.8,ramps[1]-.8,2.2,3.8)):
        m.cap(ccw(ring),z,SAND)
    for s in ramps:
        a,b = at(s,4.6),at(s,W+.7)
        truss(m,(*a,P+.06),(*b,P+1.25),1.7,floor=SAND)
        for q in (-.7,.7):
            c = at(s+q,W-.45)
            m.box(*c,HULL,.2,.2,P+1.05-HULL,DARK,top=False,bottom=False)
    e = lambda s,t: (*at(s,t),P)
    gate = (12.4,17.4) if side>0 else (16.8,20.2)
    rail(m,[e(5.7,8.5),e(5.7,1),e(gate[0],1)],GALV,2,mesh=2)
    rail(m,[e(gate[1],1),e(27.1,1),e(27.1,8.5)],GALV,2,mesh=2)
    rail(m,[e(ramps[0]+1.1,8.5),e(ramps[1]-1.1,8.5)],GALV,2,mesh=2)
    for x,y,top in piles:
        # Point the collar at the nearest part of the hull.
        cx,cy = at(L/2,W/2)
        s,t = (x-cx)*ux+(y-cy)*uy,(x-cx)*tx+(y-cy)*ty
        inward = (-ux if s>0 else ux,-uy if s>0 else uy) if abs(s)>L/2-.2 else (-tx if t>0 else tx,-ty if t>0 else ty)
        monopile(m,x,y,Z(top),inward)
    for x,y in lamps:
        lantern(m,x,y)
    # Fender piles along the berthing side.
    for s in (4,13,20,29.5):
        for q in ((-.45,0,.45) if m.detail else (0,)):
            m.box(*at(s+q,W+.18),-.6,.36,.36,HULL+1.35,DARK,atan2(uy,ux),bottom=False)
    if m.detail:
        for s in (1.6,3.2,29.4,31):
            for t in (1.4,W-1.4):
                m.column(*at(s,t),HULL,.16,.42,DARK,6)


def canopy(m, x0, x1, side, bays):
    """Pale translucent panels on leaning steel frames beside the water."""
    y = lambda v: v if side>0 else 3.0-v    # same section, mirrored to the south
    inner,outer = 6.95,12.4
    hi,lo = Z(5.42),Z(4.97)
    slope = lambda v: hi+(lo-hi)*(v-inner)/(outer-inner)
    corners = [(x0,inner),(x1,inner),(x1,outer),(x0,outer)]
    order = corners if side>0 else corners[::-1]
    plate(m,*[(x,y(v),slope(v)) for x,v in order],.09,PANEL,"cfd4ca")
    for v in (inner,outer):
        m.beam((x0,y(v),slope(v)-.1),(x1,y(v),slope(v)-.1),.1,STEEL,4 if m.detail else 3)
    n = bays if m.detail else max(2,bays//3)
    for i in range(n+1):
        x = x0+.25+(x1-x0-.5)*i/n
        base = deck_z(x)
        # The column leans back over the rail under a tapered roof arm.
        m.beam((x,y(10.7),base),(x,y(10.2),slope(10.2)-.3),.15 if m.detail else .17,STEEL,4)
        if m.detail:
            m.beam((x,y(11.9),slope(11.9)-.2),(x,y(10.2),slope(10.2)-.3),.1,STEEL,4)
            m.beam((x,y(10.2),slope(10.2)-.3),(x,y(inner),slope(inner)-.16),.14,STEEL,4,.08)
    if m.detail:
        for v in (8.3,9.4,11.3):
            m.beam((x0,y(v),slope(v)-.16),(x1,y(v),slope(v)-.16),.055,STEEL,3)
        # Raised seams at the panel joints.
        for i in range(1,bays):
            x = x0+(x1-x0)*i/bays
            m.beam((x,y(inner),slope(inner)+.01),(x,y(outer),slope(outer)+.01),.045,"b9c0b8",3)
    for i in range(1,bays,3):
        x = x0+(x1-x0)*(i+.5)/bays
        m.box(x,y(9.9),slope(9.9)-.38,1.5,.16,.1,lit("fff0cc"))
        m.light(x,y(9.6),slope(9.6)-.5,7,"ffe0ae",False)


def terminal(m):
    x0,x1,y0,y1 = -30.4,-8.2,1.1,10.5
    rx0,rx1,ry0,ry1 = -33.4,-5,-2.1,11
    roof = lambda y: Z(8.15)+(Z(7.0)-Z(8.15))*(y-ry0)/(ry1-ry0)
    # One tilted roof plane, highest over the open southwest front.
    plate(m,(rx0,ry0,roof(ry0)),(rx1,ry0,roof(ry0)),(rx1,ry1,roof(ry1)),(rx0,ry1,roof(ry1)),.3,ROOF,SOFFIT)
    under = lambda y: roof(y)-.3
    top = lambda x,y: under(y)
    ring = [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    # Dark glass volume. The solid end bays and frames stand just outside it.
    for a,b in zip(ring,ring[1:]+ring[:1]):
        m.quad((*a,G),(*b,G),(*b,top(*b)),(*a,top(*a)),glass("5f7f88"))
    # Slate end bay on the city side and the service bay by the water.
    def bay(a0,a1,b0,b1,height=None):
        r = [(a0,b0),(a1,b0),(a1,b1),(a0,b1)]
        for p,q in zip(r,r[1:]+r[:1]):
            m.quad((*p,G),(*q,G),(*q,height or top(*q)),(*p,height or top(*p)),SLATE)
        if height:
            m.cap(r,height,GALV)
    bay(x0-.1,x0+3.4,6.9,y1+.06)
    bay(x0-.15,x0+3.2,y0-1,y0+1.3,G+3.55)
    bay(x1-3,x1+.12,7.2,y1+.06,G+3.5)
    w = m.wall((x0-.15,y0-1),(x0+3.2,y0-1))
    w.panel(1.68,G+1.05,2.9,1.45,glass("8db0b3"),.04)
    w = m.wall((x0-.15,y0+1.3),(x0-.15,y0-1))
    w.panel(1.15,G+1.05,1.9,1.45,window("a8c4bd"),.04)
    w = m.wall((x1+.12,7.2),(x1+.12,y1+.06))
    w.panel(1.7,G+1.05,2.8,1.9,glass("8db0b3"),.04)
    w = m.wall((x0-.1,y1+.06),(x0-.1,6.9))
    w.panel(2.4,G+1.05,1.9,1.3,window("9fc0b4"),.04)
    # Slatted timber screen above pale cladding on the northeast side.
    w = m.wall((x1-3,y1),(x0+3.4,y1))
    split = G+2.05
    high = under(y1)-.05
    w.panel(w.length/2,G+.1,w.length-.1,split-G-.1,CLAD,.06)
    w.panel(w.length/2,split,w.length-.1,high-split,"b9b6a8",.06)
    count = 9 if m.detail else 4
    for i in range(count):
        z = split+(high-split)*(i+.25)/count
        if m.detail:
            w.box(w.length/2,z,w.length-.1,.1,(high-split)/count*.55,SLAT,.12)
        else:
            w.panel(w.length/2,z,w.length-.1,(high-split)/count*.55,SLAT,.12)
    if m.detail:
        for i in range(1,6):
            w.panel(w.length*i/6,G+.1,.07,split-G-.1,"b59a78",.09)
    # Glazing: lit panels are single bays, not a continuous strip.
    front = m.wall((x0+3.2,y0),(x1,y0))
    rows,cols = 4,9
    band = G+3.75
    lights = {(1,2),(2,2),(1,5),(2,7),(3,7),(0,4)}
    for c,r in ((c,r) for c in range(cols) for r in range(rows)):
        if (r,c) in lights:
            cw = (front.length-.5)/cols
            front.panel(.25+cw*(c+.5),G+.12+(band-G-.12)*r/rows,cw,(band-G-.12)/rows,window("bcd3c8"),.03)
    for i in range(cols+1 if m.detail else 0):
        front.box(.25+(front.length-.5)*i/cols,G+.05,.09,.12,band-G,GALV,.05)
    for r in range(rows if m.detail else 0):
        front.box(front.length/2,G+.08+(band-G-.12)*r/rows,front.length-.4,.1,.08,GALV,.05)
    # Long riveted girder over the hangar door, running past both ends.
    zg = G+3.8
    m.box((x0+x1)/2,y0-.18,zg,x1-x0+4.1,.3,.95,GALV)
    for z in (zg,zg+.87):
        m.box((x0+x1)/2,y0-.18,z,x1-x0+4.12,.62,.09,GALV)
    if m.detail:
        for i in range(17):
            m.box(x0-1.8+(x1-x0+3.6)*i/16,y0-.4,zg+.08,.06,.16,.8,STEEL,bottom=False)
    for x in (x0+3.35,x1-.1):
        m.box(x,y0-.15,G,.34,.34,3.8,GALV,top=False,bottom=False)
    # Roof beams reach through to the deep eaves.
    n = 9 if m.detail else 5
    for i in range(n):
        x = rx0+1.2+(rx1-rx0-2.4)*i/(n-1)
        plate(m,(x-.09,ry0+.45,under(ry0+.45)-.02),(x+.09,ry0+.45,under(ry0+.45)-.02),
              (x+.09,y0+.1,under(y0)-.02),(x-.09,y0+.1,under(y0)-.02),.34,GALV,GALV)
    for y in ((1.6,4.8,8) if m.detail else ()):
        for a,b in ((rx0+.35,x0),(x1,rx1-.35)):
            m.box((a+b)/2,y,under(y)-.34,b-a,.18,.3,GALV)
    if m.detail:
        for x in (x0,x1):
            # Entry doors and mullions at both ends.
            out = -1 if x==x0 else 1
            wall = m.wall((x,6.9),(x,y0+1.3)) if out<0 else m.wall((x,y0),(x,7.2))
            for i in range(6):
                s = .2+(wall.length-.4)*i/5
                p = wall.xy(s)
                wall.box(s,G,.08,.12,under(p[1])-G,GALV,.05)
            for z in (G+2.35,G+3.7):
                wall.box(wall.length/2,z,wall.length,.12,.09,GALV,.05)
            wall.panel(wall.length*.3,G+.1,.95,2.15,window("c4d6c8"),.04)
        for i in range(5):
            x = -29+4.6*i
            m.column(x,-.5,under(-.5)-.62,.1,.5,DARK,6,cap=False)
    for x in (-32,-19,-7):
        m.light(x,-.7,under(-.7)-.7,7,"ffe1b0",False)
    # Radio whip and camera mast at the city end, small mast at the river end.
    m.column(-32.4,9.6,G+5,.045,5.2,GALV,4,.02)
    m.column(-31.4,10.2,roof(10.2)-.05,.05,1.9,GALV,4)
    m.column(-5.6,10.1,roof(10.1)-.05,.05,1.9,GALV,4)
    if m.detail:
        m.ellipsoid(-31.4,10.2,roof(10.2)+1.75,.18,.18,.18,GALV,6,4)
        m.box(-31.4,10.2,roof(10.2)+1.2,.9,.07,.07,GALV)


def flags(m):
    x,y = 51.3,5.9
    top = Z(14.6)
    n = 8 if m.detail else 4
    m.box(x,y,G,1.1,1.1,.12,SLAB,bottom=False)
    m.column(x,y,G,.13,top-G-.2,"f0f0ea",n,.07)
    m.ellipsoid(x,y,top-.1,.1,.1,.1,GALV,6,4)
    arm = G+8.1
    m.beam((x,y-2.3,arm),(x,y+2.3,arm),.05,"f0f0ea",4)
    if m.detail:
        for s in (-1,1):
            m.wire((x,y+2.2*s,arm),(x,y+.15*s,G+1),.012,"c9cdca")
    def cloth(y0,z,w,h,colors,vertical):
        """A softly folded flag in plain colour bands, visible from both sides."""
        steps = len(colors) if vertical else (4 if m.detail else 1)
        pts = [(x+.1+w*i/steps,y0+.16*sin(i*2.1),-.1*i) for i in range(steps+1)]
        for i,(a,b) in enumerate(zip(pts,pts[1:])):
            bands = [colors[i]] if vertical else colors
            k = h/len(bands)
            for j,c in enumerate(bands):
                q = [(a[0],a[1],z+a[2]+k*j),(b[0],b[1],z+b[2]+k*j),
                     (b[0],b[1],z+b[2]+k*(j+1)),(a[0],a[1],z+a[2]+k*(j+1))]
                m.quad(*q,c)
                m.quad(*q[::-1],c)
    cloth(y,top-2,2.3,1.5,("c24a50","f1eee6","c24a50","f1eee6","c24a50") if m.detail else ("d58c8a",),False)
    cloth(y-2.2,arm-1.35,1.8,1.15,("3a5da8","f1eee6","e58a3c"),True)
    cloth(y+2.2,arm-1.35,1.8,1.15,("3a4048",),False)


def bench(m, x, y, back=False, w=2.9):
    if not m.detail:
        m.box(x,y,G,w,1,.45,WOOD,bottom=False)
        return
    for s in (-.36,.36):
        m.box(x+s*w,y,G,.38,.85,.32,WEATHERED,top=False,bottom=False)
    m.box(x,y,G+.32,w,1.05,.12,WOOD)
    if back:
        a,b = (x-w*.36,y,G+.44),(x+w*.36,y,G+.44)
        for s in (-1,1):
            q = [(a[0],y+.3*s,G+.44),(b[0],y+.3*s,G+.44),(b[0],y,G+1.08),(a[0],y,G+1.08)]
            m.quad(*(q if s<0 else q[::-1]),SLATE)


def slip_sign(m, x, y, turn=0):
    """Blank blue panel on its red steel post."""
    top = Z(6.25)
    m.box(x,y,G,.2,.2,top-G-.8,PINK,turn,bottom=False)
    m.box(x,y,top-.9,1.9,.18,.12,PINK,turn)
    m.box(x,y,top-.78,2.1,.13,.78,BLUE,turn)


def pier(m):
    # Deck, with a sloping apron at the waterfront.
    x = -62
    slab(m,[(x,-8.6),(71,-8.6),(71,11.5),(x,11.5)],G-.75,G,SLAB,DECK)
    plate(m,(-73.4,-8.6,SHORE),(x,-8.6,G),(x,11.5,G),(-73.4,11.5,SHORE),.75,APRON,SLAB)
    # Timber wales just below the deck, broken by nothing but the water gates.
    for y in (-9.2,12):
        plate(m,(-73.3 if y<0 else -72,y-.6,SHORE-.12),(x,y-.6,G-.15),(x,y+.6,G-.15),(-73.3 if y<0 else -72,y+.6,SHORE-.12),.4,TIMBER,WEATHERED)
        m.box((x+71)/2,y,G-.55,71-x,1.2,.4,WEATHERED,top=TIMBER)
    m.box(72.4,5.5,G-.4,3.2,3,.4,SLAB,top=DECK)
    slab(m,OUTER,G-.75,G,SLAB,TIP)
    # Pile bents and edge piles stand in the river.
    for i in range(23 if m.detail else 8):
        q = -61+(6 if m.detail else 18.8)*i
        for y in (-7.4,10.4):
            m.column(q,y,-1.1,.34,G+.4,"77756e",6 if m.detail else 4,cap=False)
        if m.detail:
            for y in (-9.95,12.75):
                if any(a<q+2.4<b for a,b in (((-37.5,-28),(10.5,20.5)) if y<0 else ((-43.5,-38),(14.5,19)))):
                    continue
                m.column(q+2.4,y,-1,.17,G+1.32,WEATHERED,6)
    for q in ((76,-3),(80,-6.6),(92.2,-6.6),(92.2,9.6),(86,-6.6),(86,11),(75,11)):
        m.column(*q,-1.1,.36,G+.4,"77756e",6 if m.detail else 4,cap=False)
    for i,(a,b,t) in enumerate(((-55,19,3.95),(-55.3,27.2,3.95),(-56.9,-26.5,4.05),(-14.1,15.5,4),(-7,15.5,4),(2.4,15.5,3.9),
                    (10.3,15.6,4.1),(53.3,14.1,4.25),(74.1,13.4,4.3),(16.5,-11.9,3.9),(52.3,-11.8,4),
                    (60.8,-11.4,3.9),(70.6,-11.3,4.1))):
        dolphin(m,a,b,Z(t),i*.7)
    # The short walk to the esplanade eases down to the map's level.
    plate(m,(-61.6,12.5,G-.02),(-59.8,12.5,G-.02),(-60.05,19.1,.82),(-62,19.1,.82),.3,DECK,SLAB)
    g = lambda q,y: (q,y,deck_z(q))
    rail(m,[g(-73.2,-8.45),g(-62,-8.45),g(-37.2,-8.45)])
    rail(m,[g(-33.6,-8.45),g(10.9,-8.45)])
    rail(m,[g(14.5,-8.45),g(70.8,-8.45),g(70.8,3.9)])
    rail(m,[g(70.8,7.1),g(70.8,11.3),g(62.3,11.3)])
    rail(m,[g(59.9,11.3),g(17.5,11.3)])
    rail(m,[g(14.5,11.3),g(-40.5,11.3)])
    rail(m,[g(-43.5,11.3),g(-59.6,11.3)])
    rail(m,[g(-61.8,11.3),g(-72,11.3)])
    for s,dx in ((-61.5,-.45),(-59.9,-.2)):
        rail(m,[(s,12.4,G-.02),(s+dx,19,.84)])
    end = [(73.9,3.9),(74.05,-1.6),(79.1,-7.5),(93.1,-7.5),(93.2,10.7),(91.4,12.2),(74.05,11.9),(74.05,7.1)]
    rail(m,[(*q,G) for q in end],"8f8a80")
    for y in (3.95,7.05):
        rail(m,[(70.9,y,G),(74,y,G)])
    # Gate at the empty fifth slip. Its barge is absent in current evidence.
    for q in (60,62.2):
        m.box(q,11.3,G,.14,.14,2.2,STEEL)
    m.box(61.1,11.3,G+2.1,2.3,.12,.1,STEEL)


def fittings(m):
    for q in (-33.2,34.2,70.3):
        cobra(m,q,-7.9)
    for q,y in ((-45,10.9),(-39.3,-8.1),(6.2,-8.1),(13.4,10.9),(58.6,10.9)):
        slip_sign(m,q,y,.35 if y>0 else -.35)
    for i in range(6):
        for y in (.75,1.95):
            bench(m,20.5+3.7*i,y,True,2.6)
    for q in (18,21.5,26,35.5,47,50.5,59,65):
        bench(m,q,-6.7,q<55)
    for q in (22,27,32,37,42,47,52):
        bench(m,q,8.9)
    for q in (-67,-56,-51,-36.5):
        if q>-62:
            bench(m,q,8.9)
    # Service cabin and its screened yard on the south side near the shore.
    m.box(-47.4,-6.2,G,6,3.9,3.15,"dfe0da",bottom=False,top="f0f0ea")
    m.box(-47.4,-6.2,G+3.15,6.3,4.2,.12,GALV)
    w = m.wall((-44.4,-8.15),(-44.4,-4.25))
    w.panel(1.9,G,1,2.1,"8c9699",.03)
    m.box(-54.6,-6.6,G,7.8,2.9,2.3,DARK,top="6d7678",bottom=False)
    # Information pylon beside the main queue.
    m.box(14,1.9,G,1.15,1.15,2.9,DARK,bottom=False)
    m.quad((14.6,1.4,G+1.3),(14.6,2.4,G+1.3),(14.6,2.4,G+2.4),(14.6,1.4,G+2.4),window("a9c6d6"))
    if m.detail:
        # Bicycle hoops by the entrance.
        for i in range(12):
            q = -70.6+.95*i
            z = deck_z(q)
            for y in (-6.9,-4.6):
                m.beam((q,y,z),(q,y,z+.8),.04,GALV,3)
                m.beam((q,y,z+.8),(q,y+1,z+.8),.04,GALV,3)
                m.beam((q,y+1,z+.8),(q,y+1,z),.04,GALV,3)
        # Painted keep-clear hatching at the five gates.
        for q,y,s in ((-42,9.6,1),(16,9.6,1),(61.1,9.6,1),(-35.5,-6.4,-1),(12.6,-6.4,-1)):
            for i in range(6):
                yy = y-s*(.1+.42*i)
                m.quad(*[(a,b,G+.03) for a,b in ((q-1.7,yy),(q+1.7,yy),(q+1.7,yy+.13),(q-1.7,yy+.13))],YELLOW)
        # Gate frames and litter baskets.
        for q,y in ((-42,11.3),(16,11.3),(-35.4,-8.45),(12.7,-8.45)):
            for s in (-1.4,1.4):
                m.box(q+s,y,G,.12,.12,2.1,STEEL)
            m.box(q,y,G+2.05,2.9,.1,.1,STEEL)
        for q,y in ((-6.6,.6),(15.6,-7.5),(40,-7.5),(57.5,10.4),(-35.6,.4)):
            m.column(q,y,G,.3,.85,DARK,8)


def build(m):
    pier(m)
    terminal(m)
    canopy(m,-73,-34,1,12)
    canopy(m,-4.6,8,1,4)
    canopy(m,18.5,57.5,1,12)
    # Ten of the surveyed 3.25 m canopy bays, starting at the terminal's city wall.
    canopy(m,-30.4,2.1,-1,10)
    k = hypot(32.5,5.1)
    axis = (32.5/k,-5.1/k)
    barge(m,(-50.65,22.15),axis,1,(7.4,25.2),
          ((-48.5,20,6.4),(-51.3,28.4,5.75),(-20.7,15.95,6.6),(-15.6,24.4,6.1)),
          ((-44.3,22.5),(-32.1,20.5),(-24.6,20.2),(-33,26.4)))
    barge(m,(7.4,21.95),axis,1,(7.4,25.2),
          ((9.1,19.7,6),(6.5,30,6.2),(37.3,16.3,6.2),(42.4,24.6,6)),
          ((14.3,22.5),(25.7,20.6),(33.4,20),(24.6,26.4)))
    barge(m,(-38,-13.45),(1,-.004),-1,(7.4,25.2),
          ((-39.7,-16.1,6.1),(-39,-21.8,6.1),(-7.5,-12.4,6.2),(-4,-21.6,6)),
          ((-30.1,-18.9),(-25.4,-14.7),(-17.2,-14.7),(-12.6,-19.2)))
    barge(m,(10.75,-13.35),(1,-.004),-1,(7.4,25.2),
          ((9.4,-16.3,6),(9.4,-22.3,6.1),(35,-12.3,6.3),(41.3,-12.3,6.3)),
          ((18.6,-19.2),(25.6,-14.5),(35.4,-15),(28.1,-21.4)))
    truss(m,(-42,11.8,G+.02),(-35,21.1,P+.1),1.7,floor="cfc7b6")
    truss(m,(16.1,11.8,G+.02),(23.1,20.9,P+.1),1.7,floor="cfc7b6")
    for q in (-35.6,12.5):
        # South gangways run beside the pier to a landing at the barge edge.
        truss(m,(q,-8.2,G+.02),(q+16.1,-12.8,P+.05),1.9,floor="cfc7b6")
        m.box(q+16.9,-13.2,P-.25,2.8,2.7,.29,STEEL,top=GRATE)
    flags(m)
    fittings(m)
