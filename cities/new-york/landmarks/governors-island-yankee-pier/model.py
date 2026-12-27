"""Yankee Pier, Governors Island, as it stood before the 2026 reconstruction.

An elbow of concrete deck on piles, with timber fenders, pipe railings, a white
waiting tent and the canopied floating ferry landing inside the elbow. Heights
are above the river. The deck sits a little lower than its surveyed 1.93 m
because the map's shore is flatter than the real one.
"""
from math import atan2, cos, hypot, pi, sin
from art import lit, metal, pavers, pavement, water

G = 1.5          # fixed deck
FLOAT = .95      # landing barge deck
SKIRT = .62      # depth of the deck edge

DECK = pavement("cfccc2")
PATCH = "c3c0b6"
EDGE = "aeaba2"
UNDER = "77756f"
PILE = "6d675f"
TIMBER = "7c6a56"
WALE = "8c7962"
STEEL = metal("8b979b")
GALV = metal("b9c1c3")
HULL = "34424d"
FLOATDECK = "a9afb0"
FABRIC = "f3f4f1"
FOLD = "eaedeb"
LINING = "d5d9d8"
SHADE = water("2a7596")

# Survey outline of the fixed deck, counterclockwise, starting at the outer elbow.
RING = [(-19.7,-24.3), (-14.9,-21.9), (8.2,-19.5), (95,-10.8), (110.4,-9.1), (109.2,.9), (95,-.3),
        (60,-3.9), (18.4,-8.1), (-2,-10.2), (-16.6,-11.8), (-21.9,-9.2), (-30.2,5.1), (-49.5,37.4),
        (-51.2,40.3), (-56.8,36.9), (-47.2,19.8), (-27.8,-12.8), (-28,-18.1)]

PLACE = dict(name="Yankee Pier", at=[-74.01645,40.68652], angle=0, group="attraction", order=35,
             anchor=[-7,17,6], view=[27,6,2,18.0,56,-18], detail=70, area=RING,
             pierCut=[[(-28.6,-13), (-21.2,-8.6), (-50.2,40.9), (-57.4,36.7)],
                      [(-20,-25), (-14.3,-22.6), (-14.5,-10.8), (-21.2,-8.6), (-28.6,-12.5), (-29,-18.5)],
                      [(-16.7,-22.8), (111.2,-9.8), (110.2,1.6), (-16.7,-11.1)],
                      [(-3.5,-11.5), (1.5,-11.5), (6,-1.5), (3,28.5), (-11,28), (-8.5,0)]])

ARM = atan2(12.8,125.3)                      # bearing of the outer arm
LEG = atan2(-12.8-36.9,-27.8+56.8)           # bearing of the inner arm, walking out


def arm(t, s):
    """t metres along the outer arm from the elbow, s metres in from its channel edge."""
    return -14.9+t*cos(ARM)-s*sin(ARM), -21.9+t*sin(ARM)+s*cos(ARM)


def leg(t, s):
    """t metres out from the seawall, s metres in from the inner arm's west edge."""
    return -56.8+t*cos(LEG)-s*sin(LEG), 36.9+t*sin(LEG)+s*cos(LEG)


def berth(u, v):
    """Landing barge axes: u across toward the channel, v along toward the shore."""
    return -7+u*cos(ARM)-v*sin(ARM), 17+u*sin(ARM)+v*cos(ARM)


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def railing(m, path, z, step=2.4, tint=STEEL):
    """Posts, a pipe handrail and two lower rails."""
    for a,b in zip(path,path[1:]):
        length = hypot(b[0]-a[0],b[1]-a[1])
        m.beam((*a,z+1.08),(*b,z+1.08),.045 if m.detail else .08,tint,4 if m.detail else 3)
        if m.detail:
            for h in (.38,.73):
                m.wire((*a,z+h),(*b,z+h),.022,"8b979b")
        n = max(1,round(length/(step if m.detail else 9.6)))
        for i in range(n+1):
            m.beam((*mix(a,b,i/n),z),(*mix(a,b,i/n),z+1.08),.04 if m.detail else .07,tint,4 if m.detail else 3)


def lamp(m, x, y, turn, h=6.2, z=G):
    """Slim pole with one short arm. turn points the arm over the deck."""
    top = z+h
    m.column(x,y,z,.1,h,GALV,6 if m.detail else 4,.065)
    ex,ey = x+1.15*cos(turn),y+1.15*sin(turn)
    m.beam((x,y,top-.12),(ex,ey,top),.05,GALV,4 if m.detail else 3)
    m.box(ex,ey,top-.07,.72,.3,.13,GALV,turn)
    m.box(ex,ey,top-.1,.56,.22,.03,lit("ffe3b4"),turn)
    m.light(ex,ey,top-.18,11,"ffc987",True)


def fender(m, a, b, step=2.9):
    """Timber wales with vertical fender piles outside a deck edge walked a to b."""
    length = hypot(b[0]-a[0],b[1]-a[1])
    turn = atan2(b[1]-a[1],b[0]-a[0])
    nx,ny = sin(turn),-cos(turn)             # outward for a counterclockwise edge
    x,y = mix(a,b,.5)
    m.box(x+nx*.2,y+ny*.2,G-.36,length,.34,.3,WALE,turn)
    n = max(1,round(length/(step if m.detail else step*4)))
    for i in range(n):
        x,y = mix(a,b,(i+.5)/n)
        m.column(x+nx*.55,y+ny*.55,-1.2,.17 if m.detail else .24,G+1.34,TIMBER,6 if m.detail else 4)


def deck(m):
    m.quad(*[(*p,.1) for p in (leg(1,-1),leg(59,-1),leg(56,8.2),leg(1,7.4))],SHADE)
    m.quad(*[(*p,.1) for p in (arm(-4,-1),arm(127,-1),arm(127,11),arm(-4,11))],SHADE)
    m.sides(RING,G-SKIRT,RING,G,EDGE)
    m.cap(RING,G,DECK)
    m.cap(RING[::-1],G-SKIRT,UNDER)
    # Pile bents carry both arms.
    n = 21 if m.detail else 9
    for i in range(n):
        for s in (1.1,5,8.9) if m.detail else (1.1,8.9):
            m.column(*arm(3+120*i/(n-1),s),-1.2,.27,G-SKIRT+1.25,PILE,7 if m.detail else 4,cap=False)
    n = 9 if m.detail else 4
    for i in range(n):
        for s in (1,5.4):
            m.column(*leg(5+48*i/(n-1),s),-1.2,.27,G-SKIRT+1.25,PILE,7 if m.detail else 4,cap=False)
    # Raised curb round the water's edge, open at the seawall and at the gangway.
    curb = [RING[i] for i in (15,16,17,18,0,1,2,3,4,5,6,7,8,9,10,11)]+[leg(33.3,6.45)]
    for run in (curb,[leg(29.3,6.5),RING[13],RING[14]]):
        for a,b in zip(run,run[1:]):
            length = hypot(b[0]-a[0],b[1]-a[1])
            turn = atan2(b[1]-a[1],b[0]-a[0])
            x,y = mix(a,b,.5)
            m.box(x-.17*sin(turn),y+.17*cos(turn),G,length,.3,.24,EDGE,turn,bottom=False)
    # Expansion joints and a few repaired patches.
    if m.detail:
        for t in range(12,126,12):
            m.box(*arm(t,5.05),G,.07,9.2,.012,"9d9a92",ARM,bottom=False)
        for t in range(9,54,9):
            m.box(*leg(t,3.25),G,.07,5.7,.012,"9d9a92",LEG,bottom=False)
        for t,s,w,d in ((22,2.9,3.4,.8),(61,6.2,1.3,1.1),(83,4.1,1.6,1.2),(104,6.6,2.2,.9)):
            m.box(*arm(t,s),G,w,d,.014,PATCH,ARM,bottom=False)
    # Ease the deck down onto the street at the seawall.
    a,b = leg(0,.1),leg(0,6.5)
    c,d = leg(-2.6,6.5),leg(-2.6,.1)
    m.quad((*a,G),(*b,G),(*c,.98),(*d,.98),DECK)
    m.quad((*a,G-SKIRT),(*a,G),(*d,.98),(*d,.5),EDGE)
    m.quad((*b,G),(*b,G-SKIRT),(*c,.5),(*c,.98),EDGE)


def edges(m):
    fender(m,leg(1.5,0),leg(56,0))
    fender(m,RING[0],RING[1])
    fender(m,arm(1,0),arm(125.5,0))
    fender(m,RING[4],RING[5])
    fender(m,arm(125,10.05),arm(4,10.05))
    fender(m,leg(51,6.75),leg(35,6.6))
    fender(m,leg(27.5,6.6),leg(3,6.6))
    # The channel side keeps a service strip outside the railing.
    railing(m,[leg(.6,.75),leg(56.3,.75),(-27.1,-17.6),(-19.5,-22.9),arm(1,1.75),arm(124.9,1.75),
               arm(124.9,9.45),arm(36.5,9.45)],G)
    railing(m,[arm(16.5,9.45),arm(-.6,9.35),(-22.5,-9.9),leg(33.6,6.1)],G)
    railing(m,[leg(29,6.1),leg(.6,6.05)],G)
    for t in (18,43,68,93):
        lamp(m,*arm(t,1.2),ARM+pi/2)
    lamp(m,*arm(121.5,8.7),ARM-pi/2,7.8)     # taller light at the outer end
    for t in (9,38):
        lamp(m,*leg(t,.45),LEG+pi/2)
    if m.detail:
        # Mooring bollards stand on the strip outside the railing.
        for t in range(8,124,14):
            x,y = arm(t,.9)
            m.column(x,y,G,.17,.42,"3d454a",8)
            m.column(x,y,G+.42,.26,.12,"3d454a",8)


def tent(m):
    """Long white shelter on the inner side of the outer arm."""
    t0,t1,s0,s1 = 17.5,35.5,4.9,9.3
    eave,ridge = G+2.55,G+3.55
    mid = (s0+s1)/2
    n = 6 if m.detail else 1
    def p(t, s, z): return (*arm(t,s),z)
    for i in range(n):
        a,b = t0+(t1-t0)*i/n,t0+(t1-t0)*(i+1)/n
        m.quad(p(a,s0,eave),p(b,s0,eave),p(b,mid,ridge),p(a,mid,ridge),FABRIC if i%2==0 else "eceeeb")
        m.quad(p(a,mid,ridge),p(b,mid,ridge),p(b,s1,eave),p(a,s1,eave),FABRIC if i%2==0 else "eceeeb")
    m.quad(p(t0,s1,eave-.02),p(t1,s1,eave-.02),p(t1,mid,ridge-.04),p(t0,mid,ridge-.04),LINING)
    m.quad(p(t0,mid,ridge-.04),p(t1,mid,ridge-.04),p(t1,s0,eave-.02),p(t0,s0,eave-.02),LINING)
    m.tri(p(t0,s1,eave),p(t0,s0,eave),p(t0,mid,ridge),FABRIC)
    m.tri(p(t1,s0,eave),p(t1,s1,eave),p(t1,mid,ridge),FABRIC)
    # Short valance below the eaves, then slim legs.
    for s in (s0,s1):
        m.box(*arm((t0+t1)/2,s),eave-.28,t1-t0,.05,.28,FABRIC,ARM)
        k = 6 if m.detail else 2
        for i in range(k+1):
            m.box(*arm(t0+.06+(t1-t0-.12)*i/k,s),G,.1,.1,eave-G-.1,GALV,ARM,bottom=False)
    for t in (22,31):
        m.light(*arm(t,mid),eave-.2,6,"ffdca6",m.detail)
    if m.detail:
        for t in (20,24,29,33):
            m.box(*arm(t,7.9),G+.4,2.4,.45,.08,"9b8465",ARM)
            for d in (-.9,.9):
                m.box(*arm(t+d,7.9),G,.09,.38,.4,STEEL,ARM,bottom=False)


def landing(m):
    """Floating barge under a pleated fabric roof, held by two tall piles."""
    W,L = 5.35,13.7
    hull = [berth(u,v) for u,v in ((-W,-L),(W,-L),(W,L),(-W,L))]
    m.prism(hull,-.6,FLOAT,HULL,FLOATDECK)
    for s in (-1,1):                          # rubbing strips
        m.box(*berth(s*(W+.1),0),FLOAT-.35,.2,2*L-.6,.22,"20272c",ARM)
    # Arched canopy, eight bays along the barge.
    cw,cl,eave,crown = 4.75,12.2,FLOAT+2.75,FLOAT+4.05
    bays,arc = 8,(8 if m.detail else 4)
    def roof(j, v, lift=0):
        k = pi*j/arc
        return (*berth(cw*cos(k),v),eave+(crown-eave+lift)*sin(k))
    cuts = []
    for i in range(bays):
        v = -cl+2*cl*i/bays
        cuts += [(v,0),(v+cl/bays,.17)] if m.detail else [(v,.08)] if i==0 else []
    cuts.append((cl,0 if m.detail else .08))
    for i,((v0,h0),(v1,h1)) in enumerate(zip(cuts,cuts[1:])):
        for j in range(arc):
            m.quad(roof(j,v0,h0),roof(j,v1,h1),roof(j+1,v1,h1),roof(j+1,v0,h0),
                   (FABRIC if i%2 else FOLD) if m.detail else FABRIC)
    for j in range(arc):                      # lining seen from the water
        a,b,c,d = (roof(j,-cl,-.12),roof(j,cl,-.12),roof(j+1,cl,-.12),roof(j+1,-cl,-.12))
        m.quad(d,c,b,a,LINING)
    k = 8 if m.detail else 3
    for s in (-1,1):
        m.box(*berth(s*cw,0),eave-.16,.14,2*cl,.18,GALV,ARM)
        for i in range(k+1):
            m.box(*berth(s*cw,-cl+.07+(2*cl-.14)*i/k),FLOAT,.13,.13,eave-FLOAT-.1,GALV,ARM,bottom=False)
    if m.detail:
        for i in range(bays+1):
            v = -cl+2*cl*i/bays
            m.beam((*berth(-cw,v),eave-.05),(*berth(cw,v),eave-.05),.045,GALV,4)
    for v in (-8,0,8):
        m.box(*berth(0,v),eave-.12,.25,1.5,.08,lit("ffe6bd"),ARM)
        m.light(*berth(0,v),eave-.2,8,"ffdca6",False)
    # Railings leave two boarding gates on the outer side and one at the gangway.
    e = W-.2
    railing(m,[berth(e,-L+.2),berth(e,-9.6)],FLOAT)
    railing(m,[berth(e,-6.9),berth(e,8.1)],FLOAT)
    railing(m,[berth(e,10.8),berth(e,L-.2),berth(-e,L-.2),berth(-e,1.9)],FLOAT)
    railing(m,[berth(-e,-1.5),berth(-e,-L+.2),berth(e,-L+.2)],FLOAT)
    for v in (-8.25,9.45):                    # boarding platforms and frames
        m.box(*berth(W+.55,v),FLOAT-.1,1.5,2.3,.34,GALV,ARM,top="d3d6d2")
        for s in (-1,1):
            m.box(*berth(W+.05,v+s*1.35),FLOAT,.18,.18,2.5,GALV,ARM,bottom=False)
        m.box(*berth(W+.05,v),FLOAT+2.5,.2,2.9,.2,GALV,ARM)
        if m.detail:
            for s in (-1,1):
                m.beam((*berth(W+.05,v+s*1.35),FLOAT+1.15),(*berth(W+1.25,v+s*1.35),FLOAT+.35),.045,GALV,4)
    if m.detail:
        for v in (-10.4,-4.6,3.8,6.6):
            m.box(*berth(-3.4,v),FLOAT+.4,.45,2.2,.08,"9b8465",ARM)
            for d in (-.8,.8):
                m.box(*berth(-3.4,v+d),FLOAT,.36,.09,.4,STEEL,ARM,bottom=False)
    # Steel mooring piles in their collars at the shore end.
    for u in (-3.6,2.6):
        x,y = berth(u,L+.75)
        m.column(x,y,-1.2,.42,6.3,"7b5b49",10 if m.detail else 5,cap="d6d8d5")
        m.box(x,y,FLOAT-.32,1.5,1.5,.24,HULL,ARM)


def gangway(m):
    """Truss ramp from the inner arm down to the barge."""
    a,b = leg(31.3,6.35),berth(-4.9,.2)
    turn = atan2(b[1]-a[1],b[0]-a[0])
    z0,z1 = G+.12,FLOAT+.14
    nx,ny = -sin(turn),cos(turn)
    def p(t, s, h=0):
        x,y = mix(a,b,t)
        return x+nx*s,y+ny*s,z0+(z1-z0)*t+h
    w = 1.2
    m.quad(p(0,-w),p(1,-w),p(1,w),p(0,w),"b7bcbb")
    m.quad(p(0,w,-.16),p(1,w,-.16),p(1,-w,-.16),p(0,-w,-.16),UNDER)
    n = 14 if m.detail else 5
    for s in (-w,w):
        side = (p(0,s,-.16),p(1,s,-.16),p(1,s),p(0,s))
        m.quad(*(side if s<0 else side[::-1]),GALV)
        m.beam(p(0,s,.03),p(1,s,.03),.075,GALV,4)
        m.beam(p(0,s,1.2),p(1,s,1.2),.075,GALV,4)
        for i in range(n+1):
            m.beam(p(i/n,s),p(i/n,s,1.2),.045,GALV,4 if m.detail else 3)
        for i in range(n):
            u,v = (0,1.2) if i%2 else (1.2,0)
            m.beam(p(i/n,s,u),p((i+1)/n,s,v),.04,GALV,4 if m.detail else 3)
    # Hinge plate over the curb.
    m.box(*leg(31.3,5.95),G,2.6,1.1,.13,GALV,LEG,bottom=False)


def build(m):
    deck(m)
    edges(m)
    tent(m)
    landing(m)
    gangway(m)
