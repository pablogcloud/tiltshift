"""West Harlem Piers Park. A long fishing pier meets the shore at a slant, a
bent excursion pier stands south of it, and a narrow park ties them together.

Local axes are east and north, from a point in the water between the piers.
Deck heights below are above the river, using the city's surveyed elevations.
Shore features use (s, v): metres north along the bulkhead and metres inland.
"""
from math import atan2, cos, hypot, pi, sin
from art import leaf, lit, metal, pavers, water
from details import shrub

SEA = -1.21             # river datum below the map ground at the origin
DECK = 2.24 + SEA       # 7.36 and 7.21 ft in the pier survey
FLOAT = .95 + SEA

GRAY = pavers("aaa9a8")
PALE = pavers("d6d0c3")
TAN = pavers("d3b795")
GRAVEL = "c5c2b8"
STEP = "a3a09a"
FASCIA = "96938d"
UNDER = "77746f"
PILE = "6d675f"
STEEL = metal("a9b3b4")
POST = metal("8c9798")
MESH = "aab4b5"
DARK = metal("30383b")
SLAT = "80664f"
STONE = "bdb8ad"
RUST = "8d5337"
GRASS = "c0ad68"
HULL = "566066"
SHADE = water("2f7f9b")  # river under the decks, over the map's park polygon

# Surveyed deck outlines, counterclockwise.
FISHING = [(9.1,30.3),(13.6,24.5),(22,31.2),(119.8,108.5),(115.1,114.6)]
LINK = [(19,28.7),(44.2,-8.3),(47.1,-5.5),(22,31.2)]
HEAD = [(-74.1,-34.7),(-68.2,-42.2),(-40.7,-20.3),(-33.3,-14.9),(-29.6,-12),
        (-35.2,-5),(-38,-7),(-40.5,-7.9)]
WALK = [(-40.7,-20.3),(22.7,-56),(25.1,-52.3),(-27.4,-22.1),(-33.3,-14.9)]
LANDING = [(-71.9,17),(-71.5,15.3),(-45.3,-1.8),(-43.4,-.7),(-39.8,5.4),(-40.5,6.5),
           (-65.4,24),(-67.2,23.8)]


def shore(s, v=0):
    return .4+.555*s+.832*v, -52+.832*s-.555*v


PLACE = dict(name="West Harlem Piers Park", at=[-73.961624,40.81902], angle=0, group="park",
             order=60, anchor=[35,45,3], view=[20,18,1,17.75,55,52], detail=100,
             area=[(-76,-35),(-68,-44),(-41,-22),(-1,-44),shore(-52),shore(-52,8),shore(10,18),
                   shore(60,20),shore(150,24),shore(220,22),shore(245,14),shore(245),
                   (115,115),(8,30.5),(-39,7),(-65,25),(-73,17)],
             pierCut=[[(8.4,30.4),(13.5,23.7),(120.6,108.4),(115.2,115.4)],
                      [(18.4,28.4),(44.1,-9.1),(47.9,-5.4),(22.4,31.8)],
                      [(-75,-34.6),(-68.3,-43.1),(-28.8,-12),(-35.1,-4.2)],
                      [(-41.4,-20.4),(22.9,-56.9),(26,-52.1),(-26.9,-21.5)],
                      [(-41.4,-20.4),(-26.9,-22),(-26.9,-21.5),(-32.5,-14.4)],
                      [(-45.6,-1.6),(-39.4,-8),(-36.8,-6.3),(-42.6,.2)],
                      [(-72.8,17),(-72,14.9),(-45.3,-2.6),(-42.9,-1.2),(-39,5.5),(-40.2,7.3),
                       (-65.2,24.8),(-67.6,24.6)]])


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def pier(t, s=0):
    """Point on the fishing pier: t metres from its river end, s across from the northwest edge."""
    return 9.1+.7827*t+.6224*s, 30.3+.6224*t-.7827*s


def drop(t):
    """Level over deep water, then an easy slope down to the park."""
    if t <= 84:
        return DECK
    return DECK-.74*(t-84)/24 if t < 108 else DECK-.74+.16*(t-108)/27.4


def railing(m, path, step=2.4):
    """Leaning flat posts, a wide handrail and mesh suggested by taut lines."""
    for a,b in zip(path,path[1:]):
        length = hypot(b[0]-a[0],b[1]-a[1])
        turn = atan2(b[1]-a[1],b[0]-a[0])
        m.beam((*a[:2],a[2]+1.12),(*b[:2],b[2]+1.12),.06 if m.detail else .09,STEEL,4 if m.detail else 3)
        n = max(1,round(length/step))
        if m.detail:
            for h in (.2,.42,.64,.86):
                m.wire((*a[:2],a[2]+h),(*b[:2],b[2]+h),.014,MESH)
        for i in range(0,n+1,1 if m.detail else 6):
            m.box(*mix(a,b,i/n),.08,.17,1.1,POST,turn,top=False,bottom=False)


def lamp(m, x, y, z, h=4.6):
    """Dark pole under a tiered, louvred hood."""
    m.column(x,y,z,.075,h-.5,DARK,6 if m.detail else 3,.055,cap=False)
    if m.detail:
        m.column(x,y,z,.17,.35,DARK,6,.1)
        m.column(x,y,z+h-.5,.17,.3,lit("ffe7bd"),7,cap=False)
        m.lathe(x,y,[(.2,z+h-.52),(.34,z+h-.42),(.17,z+h-.36)],DARK,8)
        m.lathe(x,y,[(.17,z+h-.22),(.55,z+h-.2),(.3,z+h-.02),(0,z+h+.06)],DARK,9)
    else:
        m.column(x,y,z+h-.5,.3,.3,lit("ffe7bd"),4,cap=DARK)
    m.light(x,y,z+h-.35,12,"ffc886",True)


def bench(m, x, y, z, turn=0, w=2.3):
    """Backless timber seat on steel legs."""
    if not m.detail:
        m.box(x,y,z+.36,w,.55,.1,SLAT,turn,bottom=False)
        return
    c,s = cos(turn),sin(turn)
    for u in (-.36,.36):
        m.box(x+u*w*c,y+u*w*s,z,.09,.46,.4,DARK,turn,top=False,bottom=False)
    for v in (-.2,0,.2):
        m.box(x-v*s,y+v*c,z+.4,w,.17,.07,SLAT,turn)


def bent(m, a, b, top, n=3):
    """Cap beam and round piles across the deck between a and b."""
    turn = atan2(b[1]-a[1],b[0]-a[0])
    x,y = mix(a,b,.5)
    m.box(x,y,top-.95,hypot(b[0]-a[0],b[1]-a[1])-.5,.75,.52,UNDER,turn,top=False)
    for i in range(n if m.detail else 2):
        x,y = mix(a,b,.13+.74*i/((n if m.detail else 2)-1))
        m.column(x,y,SEA-.7,.34,top-.9-SEA+.7,PILE,7 if m.detail else 4,cap=False)


def ramp(m, a, b, c, d, z0, z1, top, t=.45):
    """Sloping deck from edge a-d down to edge b-c."""
    m.quad((*a,z0),(*b,z1),(*c,z1),(*d,z0),top)
    m.quad((*d,z0-t),(*c,z1-t),(*b,z1-t),(*a,z0-t),UNDER)
    for p,q in ((a,b),(c,d)):
        zp,zq = (z0,z1) if p is a else (z1,z0)
        m.quad((*p,zp-t),(*q,zq-t),(*q,zq),(*p,zp),FASCIA)


def fishing(m):
    width = 7.6
    west = [(9.1,30.3),(13.6,24.5)]
    m.quad((*west[0],DECK-.5),(*west[1],DECK-.5),(*west[1],DECK),(*west[0],DECK),FASCIA)
    stops = [(0,(9.1,30.3),(13.6,24.5)),(84,pier(84),pier(84,width)),
             (108,pier(108),pier(108,width)),(135.4,(115.1,114.6),(119.8,108.5))]
    for (p,a,d),(q,b,c) in zip(stops,stops[1:]):
        ramp(m,d,c,b,a,drop(p),drop(q),GRAY,.5)
    # Pale edge courses run the length of the deck.
    for (p,a,d),(q,b,c) in zip(stops,stops[1:]):
        for e,f,g,h in ((a,b,mix(b,c,.055),mix(a,d,.055)),(mix(a,d,.945),mix(b,c,.945),c,d)):
            zp,zq = drop(p)+.025,drop(q)+.025
            m.quad((*h,zp),(*g,zq),(*f,zq),(*e,zp),"cbc8c0")
    # The chevron drain marks where the pier leaves the shore.
    for a,b in (((101.5,7.2),(112,3.8)),((112,3.8),(112.8,.5))):
        p,q = pier(*a),pier(*b)
        dx,dy = q[0]-p[0],q[1]-p[1]
        k = .22/hypot(dx,dy)
        z,w = drop(a[0])+.045,drop(b[0])+.045
        m.quad((p[0]+dy*k,p[1]-dx*k,z),(q[0]+dy*k,q[1]-dx*k,w),
               (q[0]-dy*k,q[1]+dx*k,w),(p[0]-dy*k,p[1]+dx*k,z),"6c706f")
    for i in range(17 if m.detail else 9):
        t = 3+(6.1 if m.detail else 12.2)*i
        bent(m,pier(t),pier(t,width),drop(t))
    def rail(t, s):
        return (*pier(t,s),drop(t))
    railing(m,[rail(12.5,7.2),rail(.3,7.2),rail(.3,.2),rail(84,.2),rail(108,.2),rail(124,.2)])
    railing(m,[rail(17.4,7.4),rail(84,7.4),rail(101,7.4)])
    turn = atan2(.6224,.7827)
    for i in range(9):
        t = 5+13.6*i
        lamp(m,*pier(t,.75),drop(t))
        if i < 8:
            for k in (4.4,8.6):
                bench(m,*pier(t+k,1.05),drop(t+k),turn)
    for i in range(4):
        for k in (0,3.4):
            t = 24+21*i+k
            bench(m,*pier(t,6.4),drop(t),turn)
    # Concrete link that closes the triangle of water.
    a,b,c,d = LINK
    e,f = (36.8,2.6),(39.1,6.1)
    ramp(m,a,e,f,d,DECK-.01,1.72+SEA,PALE)
    ramp(m,e,b,c,f,1.72+SEA,1.84+SEA,PALE)
    for t in (.12,.38,.64,.88) if m.detail else (.2,.75):
        bent(m,mix(a,e,t),mix(d,f,t),DECK+(1.72-2.24)*t,2)
    for p,q in ((a,e),(d,f)):
        o = mix(a,d,.06 if p is a else .94)
        r = mix(e,f,.06 if p is a else .94)
        railing(m,[(*o,DECK),(*r,1.72+SEA)])


def excursion(m):
    m.prism(HEAD,DECK-.5,DECK,FASCIA,GRAY,bottom=True)
    a,b,c,d,e = WALK
    # Flared landing, then a straight run back to the bulkhead.
    f = (-32.5,-24.9)
    flare = [a,f,d,e]
    m.sides(flare,DECK-.5,flare,DECK-.01,FASCIA)
    m.cap(flare,DECK-.01,PALE)
    m.cap(flare[::-1],DECK-.5,UNDER)
    p,q = (4.6,-45.6),(7.1,-41.9)
    ramp(m,f,p,q,d,DECK-.01,1.56+SEA,PALE)
    ramp(m,p,b,c,q,1.56+SEA,1.86+SEA,PALE)
    along = atan2(21.9,27.5)
    for i in range(6 if m.detail else 3):
        x,y = mix((-70,-37.4),(-34.4,-9.6),i/(5 if m.detail else 2))
        ux,uy = sin(along),-cos(along)
        bent(m,(x-ux*4.3,y-uy*4.3),(x+ux*4.3,y+uy*4.3),DECK)
    for t in (.03,.25,.48,.71,.92) if m.detail else (.1,.5,.9):
        bent(m,mix(f,p,t),mix(d,q,t),DECK+(1.56-2.24)*t,2)
    def z(k):
        return DECK+(1.56-2.24)*k
    railing(m,[(-40.9,-20.1,DECK),(-68.1,-41.8,DECK),(-73.7,-34.7,DECK),(-40.6,-8.3,DECK)])
    railing(m,[(-37.7,-7.2,DECK),(-35.2,-5.4,DECK),(-30.1,-12,DECK),(-33.1,-14.6,DECK),(-27.4,-22.3,DECK),
               (6.9,-42.1,1.56+SEA)])
    # The south side carries a deeper truss guard.
    u,v = (-40.6,-20.1),(4.7,-45.4)
    g = 1.45
    n = 18 if m.detail else 6
    start = 8.7/52
    def edge(k, h):
        return (*mix(u,v,k),DECK-.02+(1.56-2.24)*max(0,(k-start)/(1-start))+h)
    for h in (.12,g):
        for k,l in ((0,start),(start,1)):
            m.beam(edge(k,h),edge(l,h),.09,STEEL,4 if m.detail else 3)
    for i in range(n):
        m.beam(edge(i/n,.12),edge(i/n,g),.055,STEEL,4 if m.detail else 3)
        m.beam(edge((i+i%2)/n,.12),edge((i+1-i%2)/n,g),.045,STEEL,3)
    m.beam(edge(1,0),edge(1,g),.09,STEEL,4)
    for t in (.06,.3,.54,.78,.97):
        x,y = mix((-73.2,-35.2),(-37.5,-7.6),t)
        lamp(m,x+.4,y-.5,DECK)
    for t in (.2,.62):
        x,y = mix(d,q,t)
        lamp(m,x-.35,y-.6,z(t))
    for x,y in ((-66,-37.2),(-63.4,-35.1),(-55.5,-28.9),(-52.9,-26.8)):
        bench(m,x,y,DECK,along)
    for x,y in ((-35.2,-8),(-33,-10.8)):
        bench(m,x,y,DECK,along+pi/2)
    landing(m)


def landing(m):
    """Plain float and hinged gangway, without the workboat seen in 2024."""
    m.prism(LANDING,SEA-.5,FLOAT,HULL,"a5a49e")
    a,b,c,d = (-40.3,-8),(-38.2,-7),(-43.3,-.8),(-45.1,-1.9)
    end = FLOAT+.15
    m.quad((*a,DECK),(*b,DECK),(*c,end),(*d,end),"8f9594")
    m.quad((*d,end-.12),(*c,end-.12),(*b,DECK-.12),(*a,DECK-.12),UNDER)
    for p,q in ((a,d),(b,c)):
        for h in (0,1.1):
            m.beam((*p,DECK+h),(*q,end+h),.07,STEEL,4)
        for i in range(6 if m.detail else 0):
            t,w = i/6,(i+1)/6
            lo,hi = ((*mix(p,q,k),DECK+(end-DECK)*k) for k in (t,w))
            m.beam((*lo[:2],lo[2]+1.1*(i%2)),(*hi[:2],hi[2]+1.1*(1-i%2)),.045,STEEL,3)
    railing(m,[(-46,-1,FLOAT),(-71.2,15.5,FLOAT)])
    for x,y in ((-66.7,24.7),(-39.2,7.4),(-72.8,16.2),(-34,7),(-31,0),(-28,12),(6,29),(0,24)):
        m.column(x,y,SEA-.7,.42,3.7,PILE,8 if m.detail else 5,cap="4f4b46")


def strip(m, a, b, v0, v1, z, tint):
    m.quad((*shore(a,v0),z),(*shore(a,v1),z),(*shore(b,v1),z),(*shore(b,v0),z),tint)


def ground(m, ring, z, tint):
    m.cap([shore(*p) for p in ring],z,tint)


# Tan promenade, by eye from the overhead photo: s, inland centre, half width.
PATH = [(13,13.2,1.7),(40,16,2.1),(70,17.2,2.2),(108,15.8,2.3),(150,7.6,2.3),(170,4.5,2.2),(199,13.2,2.2),(222,17.3,2)]


def park(m):
    """Low paving and beds follow the map's own lawn and city trees."""
    with m.drape():
        for a,b in ((-50,7.4),(12.6,64.8),(70.2,163)):
            strip(m,a,b,.05,.55,.3,"cfc9bc")
            m.quad((*shore(a,.55),.02),(*shore(b,.55),.02),(*shore(b,.55),.3),(*shore(a,.55),.3),"b9b3a7")
            m.quad((*shore(b,.05),-.6),(*shore(a,.05),-.6),(*shore(a,.05),.3),(*shore(b,.05),.3),FASCIA)
            # Paving runs on beneath the approach walks, without the raised coping.
            strip(m,a if a<0 else a-2.6,b if b>160 else b+2.6,.55,3.5,.09,PALE)
            n = round((b-a)/2.4)
            if m.detail:
                for i in range(1,n,2):
                    s = a+(b-a)*i/n
                    strip(m,s,s+.16,.6,3.1,.115,"b8b1a3")
            k = max(1,round((b-a)/9))
            for i in range(k):
                s,t = a+(b-a)*i/k,a+(b-a)*(i+1)/k
                for h in (1.35,.75) if m.detail else (1.35,):
                    m.beam((*shore(s,.3),h),(*shore(t,.3),h),.055 if h>1 else .03,STEEL,3)
                for j in range(3 if m.detail else 1):
                    m.box(*shore(s+(t-s)*j/3,.3),.3,.08,.16,1.05,POST,.983,top=False,bottom=False)
        for (s,v,w),(t,u,x) in zip(PATH,PATH[1:]):
            ground(m,[(s,v-w),(s,v+w),(t,u+x),(t,u-x)][::-1],.1,TAN)
        # A short tan court ties the water's edge to the promenade.
        ground(m,[(96,3.5),(96,14.4),(103,14.2),(102,3.5)][::-1],.095,TAN)
        # Two long steps lift the gravel grove above the promenade.
        line = [(112,17.4),(150,10.1),(170,7),(197,15.7)]
        for i,h in enumerate((.26,.42)):
            for (s,v),(t,u) in zip(line,line[1:]):
                p,q,r,o = (shore(s,v+.7*i),shore(t,u+.7*i),shore(t,u+.7*i+.75),shore(s,v+.7*i+.75))
                m.quad((*q,.02),(*p,.02),(*p,h),(*q,h),"8f8c86")
                m.quad((*p,h),(*o,h),(*r,h),(*q,h),STEP)
        back = [(116,21.5),(150,21.5),(172,21.5),(193,21.2)]
        for (s,v),(t,u),(a,b),(c,d) in zip(line,line[1:],back,back[1:]):
            m.quad((*shore(s,v+1.4),.42),(*shore(a,b),.07),(*shore(c,d),.07),(*shore(t,u+1.4),.42),GRAVEL)
        for ring in (((120,10.3),(148,4.7),(149,5.1),(122,12)),((36,11),(52,11.6),(50,13.3),(38,12.8)),
                     ((204,.8),(241,1.6),(241,3.2),(204,2.4))):
            pts = [shore(*p) for p in ring]
            if m.detail:
                pts = pts[::-1]
                for p,q in zip(pts,pts[1:]+pts[:1]):
                    m.quad((*p,.02),(*q,.02),(*q,.45),(*p,.45),RUST)
                m.cap(pts,.45,"9b9152")
                for i in range(24):
                    t = (i+.5)/24
                    x,y = mix(mix(pts[3],pts[2],t),mix(pts[0],pts[1],t),.5)
                    shrub(m,x,y,.35,.5+.09*(i%3),leaf((GRASS,"a9a35a","cbb878")[i%3]),7)
            else:
                m.cap(pts[::-1],.7,GRASS)
        # Long stone seats scattered over the lawns.
        for s,v,a in ((-30,8,.9),(-14,6,1),(18,8.5,1.2),(27,9.5,.8),(46,8,1),(58,7,1.4),(76,7.5,.7),
                      (84,11,1.1),(90,6.4,1),(110,7,.5),(118,6.2,1.1),(212,9,1.1),(232,7,.9),(133,15.5,.8),(178,15,1.2)):
            m.box(*shore(s,v),.05,3,.62,.45,STONE,a,bottom=False)
        for s,v in ((-40,4.3),(-20,4.3),(2,5),(17,10.6),(33,13),(50,13.9),(68,14.4),(86,14.4),(106,12.8),
                    (125,10.2),(141,12.2),(158,8.9),(183,12.4),(205,11.4),(220,8.5),(236,8)):
            lamp(m,*shore(s,v),.05)


def river(m):
    with m.drape():
        for ring in ([(8.5,30.4),(13.5,23.8),(22,30.5),(93.5,87.2),(112,112.8)],
                     [(18.5,28.3),(36.4,2),(39.5,6.7),(22.4,31.7)],
                     [(-74.8,-34.6),(-68.3,-42.9),(-40.7,-20.9),(-32.9,-15.3),(-28.9,-12),(-35.1,-4.2),(-40.6,-7.3)],
                     [(-40.7,-20.9),(4.2,-46.2),(7.5,-41.3),(-27.4,-21.6),(-32.9,-15.3)],
                     [(-45.8,-1.7),(-40.5,-8),(-37.4,-6.4),(-42.6,.1)]):
            m.cap(ring,.07,SHADE)


def build(m):
    river(m)
    fishing(m)
    excursion(m)
    park(m)
