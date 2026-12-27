"""Hunters Point South Ferry Landing. A small steel barge held by six tall
black piles, with one aluminum truss gangway back to the Queens shore.

Local x runs along the gangway toward the park, y toward the esplanade to the
north. Heights are above the river. The map's shore is almost level with the
water, so the decks sit low and the concrete approach eases down to the walk.
"""
from math import atan2, cos, hypot, pi, sin, tau
from art import glass, lit, metal

# Barge and gangway from the city pier outline, squared up in the turned frame.
W, E, S, N = -8.42, -1.98, -4.67, 2.69
G0, G1, GY, HALF = -2.3, 12.35, 1.34, 1.22
DECK, HEAD = .95, .78          # barge deck and the shore end of the gangway
PILE_TOP = 5.5                 # stated cut-off height over mean high water
WALK = .2                      # park walk on the map
SHORE = [(12.3,-.12),(19.45,-.12),(18.15,2.8),(12.3,2.8)]
RAMP = -1                      # y of the boarding point on the river face

PILES = [(-7.85,N+.46),(-3.7,N+.46),(-7.95,S-.46),(-6.15,S-.46),(-4.1,S-.46),(-2.6,S-.46)]

BLACK = "34383b"
HULL = metal("565d60")
RUST = "8d6a4f"
PLATE = "9fa3a0"
TREAD = "b9a08c"
ALUM = metal("cdd3d3")
FLOOR = "a4abab"
GALV = metal("a5adaf")
YELLOW = "e6b54a"
RUBBER = "2b2f32"
CONCRETE = "cfc9bd"
CURB = "c3bdb1"
WHITE = "e9ecea"
BLUE = "2f8fc4"
ORANGE = "e4552f"

PLACE = dict(name="Hunters Point South Ferry Landing", at=[-73.96125,40.74183], angle=-16,
             group="attraction", order=20, anchor=[-5.2,-1,5.8], detail=70,
             view=[2.2,-.4,1.2,20.35,58,28],
             area=[(W-.3,S-.9),(E+.3,S-.9),(E+.3,-.2),(18.8,-.2),(17.8,2.9),(W-.3,N+.9)],
             # The flat survey deck and the path painted over it. Nothing else is cut.
             pierCut=[[-5.2,-1,7.4,8.4],[5.6,1.1,14.4,4]],
             roadCut=[[(-10.4,-.6),(19.55,-.6),(17.85,3.9),(-10.4,3.9)]])


def slope(x):
    return DECK+.05+(HEAD-DECK-.05)*(x-G0)/(G1-G0)


def rail(m, path, h=1.05, tint=GALV, top=None, step=1.6, bars=2):
    """Pipe rail along points that carry their own floor height."""
    for a,b in zip(path,path[1:]):
        length = hypot(b[0]-a[0],b[1]-a[1])
        m.beam((*a[:2],a[2]+h),(*b[:2],b[2]+h),.035 if m.detail else .05,top or tint,5 if m.detail else 3)
        n = max(1,round(length/(step if m.detail else 3.2)))
        for i in range(n+1):
            p = [u+(v-u)*i/n for u,v in zip(a,b)]
            m.box(*p,.06,.06,h,tint,atan2(b[1]-a[1],b[0]-a[0]),top=False,bottom=False)
        if m.detail:
            for j in range(bars):
                k = h*(j+1)/(bars+1)
                m.beam((*a[:2],a[2]+k),(*b[:2],b[2]+k),.02,tint,3)


def flood(m, x, y, turn, h=2.7):
    """Work light on a thin pole. It faces the deck."""
    m.column(x,y,DECK,.045,h,GALV,6 if m.detail else 3,cap=False)
    z = DECK+h
    dx,dy = cos(turn),sin(turn)
    m.box(x+.08*dx,y+.08*dy,z-.08,.24,.42,.28,BLACK,turn)
    c = [(x+.215*dx-s*dy,y+.215*dy+s*dx) for s in (-.17,.17)]
    m.quad((*c[0],z-.03),(*c[1],z-.03),(*c[1],z+.15),(*c[0],z+.15),lit("ffe6b8"))
    m.light(x+.9*dx,y+.9*dy,z-.1,5.5,"ffcf94",False)


def barge(m):
    ring = [(W,S),(E,S),(E,N),(W,N)]
    m.prism(ring,-.6,DECK,HULL,PLATE)
    # Six guide piles in steel collars on the two long sides.
    for x,y in PILES:
        out = 1 if y>0 else -1
        m.column(x,y,-1.4,.22,PILE_TOP+1.4,BLACK,12 if m.detail else 7,cap="555b5e",phase=.2)
        if m.detail:
            for s in (-1,1):
                m.box(x+s*.36,y,DECK-.3,.12,.92,.2,HULL)
            m.box(x,y+out*.38,DECK-.3,.84,.12,.2,HULL)
            for s in (-1,1):
                m.beam((x+s*.36,y+out*.2,DECK-.3),(x+s*.36,y-out*.44,DECK-.85),.045,HULL,4)
        else:
            m.box(x,y,DECK-.3,.84,.92,.2,HULL)
    # Boarding point: pale plate between two racks of black fenders.
    m.box(W-.08,RAMP,.12,.16,2.3,DECK-.02,"8b9291",bottom=False)
    for s in (-1,1):
        y = RAMP+s*1.8
        m.box(W-.06,y,.1,.14,1.3,1.62,HULL)
        for i in (-1,0,1):
            m.column(W-.32,y+i*.42,.08,.185,1.72,RUBBER,9 if m.detail else 5,cap="454b4e")
    top = DECK+.3
    a,b,c,d = (W,RAMP-1.05),(W+1.7,RAMP-1.05),(W+1.7,RAMP+1.05),(W,RAMP+1.05)
    m.quad((*a,top),(*b,DECK+.02),(*c,DECK+.02),(*d,top),TREAD)
    m.tri((*a,DECK),(*b,DECK),(*a,top),HULL)
    m.tri((*c,DECK),(*d,DECK),(*d,top),HULL)
    # Painted route from the gangway across to the ramp.
    k = DECK+.018
    m.quad((W+1.7,RAMP-1.05,k),(E-1,.12,k),(E-1,2.56,k),(W+1.7,RAMP+1.05,k),TREAD)
    m.quad((E-1,.12,k),(E-.42,.12,k),(E-.42,2.56,k),(E-1,2.56,k),YELLOW)
    if m.detail:
        for i in range(4):
            t0,t1 = (.12+i*.44)/1.7,(.32+i*.44)/1.7
            z0,z1 = (top+(DECK+.02-top)*t+.014 for t in (t0,t1))
            m.quad((W+1.7*t0,RAMP-.95,z0),(W+1.7*t1,RAMP-.95,z1),(W+1.7*t1,RAMP+.95,z1),(W+1.7*t0,RAMP+.95,z0),YELLOW)
    south = [(E-.35,.02,DECK),(W+1.7,RAMP-1.12,DECK),(W+.15,RAMP-1.12,top)]
    north = [(E-.35,2.6,DECK),(E-1.3,2.6,DECK),(W+1.7,RAMP+1.12,DECK),(W+.15,RAMP+1.12,top)]
    for path in (south,north):
        rail(m,path,1.05,GALV,YELLOW)
    rail(m,[(E-.12,-.15,DECK),(E-.12,S+.12,DECK),(W+.2,S+.12,DECK),(W+.2,RAMP-2.5,DECK)])
    rail(m,[(E-1.35,N-.1,DECK),(W+.9,N-.1,DECK)])
    for s in (-1,1):
        m.column(W+.5,RAMP+s*1.3,DECK,.075,1.65,"26365c",7 if m.detail else 4)
    # Cabinet, mast with a pale equipment box, basket and life ring.
    m.box(E-.75,-2.2,DECK,.7,1.25,1.1,WHITE,bottom=False)
    m.column(E-.6,-3.35,DECK,.055,3.1,WHITE,6 if m.detail else 3,cap=False)
    m.box(E-.6,-3.35,DECK+2.45,.32,.42,.62,WHITE)
    if m.detail:
        m.dome(E-.85,-3.35,DECK+2.3,.12,.12,glass("39474e"),8,2)
        m.column(W+1.9,1.75,DECK,.2,.8,"9aa09f",9,.27,"4d5355")
        m.box(-4.3,-3.9,DECK,1.2,.5,.42,"70777a",bottom=False)
    n = 12 if m.detail else 6
    x,z = W+2.5,DECK+.68
    ring = [(x+.32*cos(tau*i/n),RAMP-1.2-.12,z+.32*sin(tau*i/n)) for i in range(n)]
    m.rail(ring,.07,ORANGE,5 if m.detail else 3,True)
    # Light whip with an orange wind streamer.
    m.beam((W+2.6,S+.2,DECK),(W+2.6,S+.2,DECK+3.2),.022,WHITE,3)
    f = [(W+2.6,S+.2,DECK+3.15),(W+2.6,S+.2,DECK+2.93),(W+1.75,S+.38,DECK+2.9),(W+1.75,S+.38,DECK+3.02)]
    m.quad(*f,ORANGE)
    m.quad(*f[::-1],ORANGE)
    for x,y,t in ((W+.3,N-.3,-.75),(E-.35,N-.25,-2.4),(W+.35,S+.35,.8),(E-.35,S+.35,2.3)):
        flood(m,x,y,t)
    if m.detail:
        # Rust streaks and the hinge chain plates on the long faces.
        for x,w in ((-2.25,.36),(-3.15,.2),(-5.9,.16),(-7.2,.22)):
            m.quad((x+w/2,N+.012,.05),(x-w/2,N+.012,.05),(x-w/2,N+.012,.62),(x+w/2,N+.012,.62),RUST)
        for x in (-7.3,-4.9,-3.3):
            m.quad((x-.1,S-.012,.05),(x+.1,S-.012,.05),(x+.1,S-.012,.6),(x-.1,S-.012,.6),RUST)


def gangway(m):
    """Half-through truss: low chords, handrail chord, nine bays of diagonals."""
    lo,hi = GY-HALF,GY+HALF
    a,b = slope(G0),slope(G1)
    t = .07
    m.quad((G0,lo,a),(G1,lo,b),(G1,hi,b),(G0,hi,a),FLOOR)
    m.quad((G0,hi,a-t),(G1,hi,b-t),(G1,lo,b-t),(G0,lo,a-t),"7b8284")
    if m.detail:
        for x in (G0+.02,G1-.62):
            m.quad((x,lo+.1,slope(x)+.014),(x+.6,lo+.1,slope(x+.6)+.014),
                   (x+.6,hi-.1,slope(x+.6)+.014),(x,hi-.1,slope(x)+.014),YELLOW)
        for i in range(1,24):
            x = G0+(G1-G0)*i/24
            m.wire((x,lo+.08,slope(x)+.02),(x,hi-.08,slope(x)+.02),.014,"8a9193")
    bays, high = 9, 1.12
    step = (G1-G0)/bays
    for y in (lo,hi):
        p,q = G0,G1
        m.quad((p,y-.05,a-.17),(q,y-.05,b-.17),(q,y-.05,b+.05),(p,y-.05,a+.05),ALUM)
        m.quad((q,y+.05,b-.17),(p,y+.05,a-.17),(p,y+.05,a+.05),(q,y+.05,b+.05),ALUM)
        m.quad((p,y-.05,a+.05),(q,y-.05,b+.05),(q,y+.05,b+.05),(p,y+.05,a+.05),ALUM)
        m.quad((p,y+.05,a-.17),(q,y+.05,b-.17),(q,y-.05,b-.17),(p,y-.05,a-.17),ALUM)
        # The top chord turns down at both ends.
        top = [(G0,y,a),(G0+.04,y,a+high-.22),(G0+.26,y,slope(G0+.26)+high),
               (G1-.26,y,slope(G1-.26)+high),(G1-.04,y,b+high-.22),(G1,y,b)]
        m.rail(top,.055,ALUM,6 if m.detail else 4)
        for i in range(1,bays):
            x = G0+step*i
            m.beam((x,y,slope(x)),(x,y,slope(x)+high),.04,ALUM,4 if m.detail else 3)
        for i in range(bays):
            p,q = G0+step*i,G0+step*(i+1)
            if i>=bays/2:
                p,q = q,p
            m.beam((p,y,slope(p)+.05),(q,y,slope(q)+high-.05),.035,ALUM,4 if m.detail else 3)
        if m.detail:
            side = .06 if y==lo else -.06
            for i in range(1,66):
                x = G0+(G1-G0)*i/66
                m.wire((x,y+side,slope(x)+.06),(x,y+side,slope(x)+high-.12),.011,"bcc3c4")
            m.beam((G0+.2,y+side,a+.88),(G1-.2,y+side,b+.88),.022,ALUM,4)


def approach(m):
    # Concrete slab from the hinge down to the park walk.
    low = -.6
    top = [(x,y,HEAD if x<13 else WALK) for x,y in SHORE]
    m.quad(*top,CONCRETE)
    for i in range(4):
        p,q = top[i],top[(i+1)%4]
        m.quad((*p[:2],low),(*q[:2],low),q,p,CURB)
    def z(x,y):
        end = 19.45-.445*(y+.12)
        return HEAD+(WALK-HEAD)*(x-12.3)/(end-12.3)
    # Side curbs, one painted yellow as on site.
    for y,tint in ((.02,CURB),(2.66,YELLOW)):
        p,q = 12.75,17.7
        m.quad((p,y-.12,z(p,y)-.05),(q,y-.12,z(q,y)-.05),(q,y-.12,z(q,y)+.13),(p,y-.12,z(p,y)+.13),tint)
        m.quad((q,y+.12,z(q,y)-.05),(p,y+.12,z(p,y)-.05),(p,y+.12,z(p,y)+.13),(q,y+.12,z(q,y)+.13),tint)
        m.quad((p,y-.12,z(p,y)+.13),(q,y-.12,z(q,y)+.13),(q,y+.12,z(q,y)+.13),(p,y+.12,z(p,y)+.13),tint)
        for s,x in ((-1,p),(1,q)):
            c = ((x,y+s*-.12,z(x,y)-.05),(x,y+s*.12,z(x,y)-.05),(x,y+s*.12,z(x,y)+.13),(x,y-s*.12,z(x,y)+.13))
            m.quad(*c,tint)
        # Tall mesh fence by the gate and a tubular handrail beside it.
        path = [(13,y,z(13,y)+.1),(17.6,y,z(17.6,y)+.1)]
        rail(m,path,1.15,GALV,step=1.15,bars=1)
        if m.detail:
            for i in range(1,24):
                x = 13+4.6*i/24
                m.wire((x,y,z(x,y)+.13),(x,y,z(x,y)+1.2),.009,"9ea6a8")
            for h in (.3,.75,.95):
                m.wire((13,y,z(13,y)+h),(17.6,y,z(17.6,y)+h),.009,"9ea6a8")
    # Pair of chain-link gates, standing open against the fences.
    for y,s in ((.12,1),(2.56,-1)):
        x0,x1,h = 12.9,14.05,1.75
        base = z(12.9,y)+.12
        m.column(x0,y,z(x0,y)-.05,.05,h+.28,GALV,6 if m.detail else 4)
        y1 = y+s*.12
        frame = [(x0,y,base),(x1,y1,base),(x1,y1,base+h-.1),(x0,y,base+h-.1)]
        m.rail(frame,.028,GALV,4 if m.detail else 3,True)
        if m.detail:
            for i in range(1,8):
                t = i/8
                for t0,t1 in ((t,0),(1,t)):
                    # Two families of slanted wires give the diamond mesh.
                    p = (x0+(x1-x0)*t0,y+(y1-y)*t0,base+(h-.1)*(0 if t1==0 else t))
                    q = (x0+(x1-x0)*t1,y+(y1-y)*t1,base+(h-.1)*(t if t1==0 else 1))
                    m.wire(p,q,.007,"a9b0b1")
                    m.wire((x0+x1-p[0],y+y1-p[1],p[2]),(x0+x1-q[0],y+y1-q[1],q[2]),.007,"a9b0b1")
    # Blank banner on its pole, twin floodlights and a blank route panel.
    x,y = 15.9,2.95
    m.column(x,y,-.1,.06,4.7,GALV,8 if m.detail else 4)
    m.box(x,y+.42,2.75,.05,.66,1.7,WHITE)
    x,y = 17.1,-.32
    m.column(x,y,-.1,.05,3.5,GALV,6 if m.detail else 4)
    for s in (-1,1):
        m.box(x+s*.24,y,3.2,.34,.2,.36,BLACK)
        m.quad((x+s*.24-.13,y+.105,3.25),(x+s*.24-.13,y+.105,3.5),(x+s*.24+.13,y+.105,3.5),(x+s*.24+.13,y+.105,3.25),lit("ffe6b8"))
    m.light(x,y+1.4,3.1,6.5,"ffcf94",False)
    m.box(17.9,-.32,-.1,.7,.1,2.1,BLUE)
    m.box(17.9,-.32,2,.7,.12,.12,GALV)


def build(m):
    barge(m)
    gangway(m)
    approach(m)
