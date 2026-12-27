"""Pier 25, Hudson River Park. A long activity pier in Tribeca.

Local x runs along the pier toward Manhattan and y toward Pier 26. From the
river end: timber sun deck, turf field, sand courts, miniature golf with the
zinc-roofed snack building, small swings and the playground at the root.
The deck is level and slopes down to meet the shore walk on two sides.
"""
from math import atan2, cos, hypot, pi, sin
from art import glass, lit, metal, pavers, standing_seam, water
from details import boulder, shrub

# The map's ground climbs about 1.6 m from the pier head to the shore walk, so a
# level deck has to clear its high end. Heights are above the ground at PLACE.
H = 1.55

PAVING = pavers("d6d0c4")
CURB = "c9c5bb"
FASCIA = "8b8780"
SHADOW = "5d5a56"
STEEL = metal("aab2b3")
POLE = metal("6f7d7c")
MESH = "b4bbb9"
WOOD = ("9a6f50", "8a6146")
RISER = "b57a4c"
SEAT = "a9744b"
BLUE = "8fb1ea"
GRASS = "a3a45c"
MULCH = "8f8259"
FIELD = "4fa553"
GREEN = "3fa65c"
SAND = "ecd3a0"
ROCK = "a77f62"
ZINC = standing_seam("7f8a90")
ZINC_WALL = metal("77807f")
TILE = "8fae3f"
FLOAT = "a7a49c"

WEST, EAST, SOUTH, NORTH = -133.4, 120.9, -19.1, 20.1
ROOT_S = -43.8          # south edge of the playground block
SHORE = [(167.15,ROOT_S),(168.15,-17.8),(168.4,0),(168.3,NORTH)]
MEET = (1.3,1.32,1.32,1.32)     # shore walk level at each of those points
TURN = (149.9,NORTH,1.11)       # river corner of the walk to Pier 26

# Outer lines of each activity area. All sit inside the paved deck.
DECK = (-126,-13.2,-107.5,13.2)
LAWN = (-106,-13.6,-30.6,13.6)
COURT = (-27.6,-12.6,23.6,12.6)
GOLF = [(27.6,-13),(47.6,-13),(47.6,-2),(74.6,-2),(80.4,-14),(90.6,-14),(90.6,12.6),(27.6,12.6)]
SWINGS = [(96,-7),(98.5,-12.4),(108,-12),(115,-14.8),(121.5,-12),(122.6,-4),(119,3),(117,8),
          (114.6,14.4),(108,13.4),(101,13.8),(97.5,5)]
PLAY = [(125.6,9),(129,14),(137,12.6),(145,13.6),(154,13.8),(160,10),(162.4,3),(161,-6),(163.2,-16),
        (163.4,-29),(161.6,-38.4),(152,-39.8),(142,-38.2),(132,-39.2),(126.4,-35.5),(125,-26),
        (127.6,-18),(122.9,-8.5),(124,0)]

PLACE = dict(name="Pier 25", at=[-74.0147872,40.7203623], angle=-8.7945, group="park",
             order=22, anchor=[18,0,8], view=[24,-6,1,17.35,57,28], detail=150,
             area=[(WEST,SOUTH),(EAST,SOUTH),(EAST,ROOT_S)]+SHORE+[(WEST,NORTH)],
             replace=[[(47.8,-14),(74.4,-14),(74.4,-2),(47.8,-2)]],
             clear=[[(WEST-1,-24),(EAST,-24),(EAST,-44.5),(166.9,-44.5),(167.9,NORTH+.4),(WEST-1,NORTH+.4)]],
             pierCut=[[(WEST-.8,SOUTH-.5),(EAST,SOUTH-.5),(EAST,NORTH+.02),(-46,NORTH+.6),(WEST-.8,NORTH+.5)],
                      [(EAST-.6,ROOT_S-.4),(167.15,ROOT_S-.4),(168.15,-17.8),(168.4,0),(168.3,NORTH),(EAST-.6,NORTH)],
                      [(-92,-24),(72,-24),(72,-18.5),(-92,-18.5)],
                      [(92,-43.3),(121,-43.3),(121,-33.3),(92,-33.3)]])


def rect(a, b, c, d):
    return [(a,b),(c,b),(c,d),(a,d)]


def smooth(ring, steps):
    """Rounded closed outline through the given points."""
    out = []
    n = len(ring)
    for i in range(n):
        p,q,r,s = (ring[(i+k)%n] for k in (-1,0,1,2))
        for j in range(steps):
            t = j/steps
            out.append(tuple(.5*(2*q[k]+(r[k]-p[k])*t+(2*p[k]-5*q[k]+4*r[k]-s[k])*t*t
                                 +(3*q[k]-p[k]-3*r[k]+s[k])*t**3) for k in (0,1)))
    return out


def ccw(ring):
    area = sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(ring,ring[1:]+ring[:1]))
    return ring if area > 0 else ring[::-1]


def round_(m, ring, steps=3):
    return ccw(smooth(ring,steps if m.detail else 1))


def pad(m, ring, top, tint, side=CURB):
    m.prism(ring,H-.05,top,side,cap=tint)


def bent(m, x, y, z, turn=0, w=2.2):
    """Backless bench on two legs."""
    if m.detail:
        for u in (-.36,.36):
            m.box(x+u*w*cos(turn),y+u*w*sin(turn),z,.12,.42,.4,POLE,turn,top=False,bottom=False)
        m.box(x,y,z+.4,w,.56,.12,SEAT,turn,bottom=False)


def lamp(m, x, y, turn=0):
    """Tall park lamp with two lanterns below a cross arm."""
    m.column(x,y,H,.13,7.1,POLE,6 if m.detail else 3,.07,cap=False)
    for s in (-1,1):
        u,v = x+s*.85*cos(turn), y+s*.85*sin(turn)
        if m.detail:
            m.column(u,v,H+6.2,.3,.22,lit("fff0cc"),6,.2,cap=False)
            m.column(u,v,H+6.42,.42,.24,POLE,6,.08)
    if m.detail:
        m.box(x,y,H+6.68,2,.1,.1,POLE,turn)
    else:
        m.box(x,y,H+6.2,2,.4,.4,lit("fbe6bd"),turn,bottom=False)
    m.light(x,y,H+6.2,13,"ffc987",True)


def railing(m, path, step=3.2):
    """Pale posts, a pipe handrail and taut lines between."""
    for a,b in zip(path,path[1:]):
        length = hypot(b[0]-a[0],b[1]-a[1])
        turn = atan2(b[1]-a[1],b[0]-a[0])
        m.beam((*a,H+1.12),(*b,H+1.12),.06 if m.detail else .09,STEEL,4 if m.detail else 3)
        if m.detail:
            for h in (.3,.58,.85):
                m.wire((*a,H+h),(*b,H+h),.018,MESH)
        n = max(1,round(length/(step if m.detail else 16)))
        for i in range(n+1):
            x,y = a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n
            m.box(x,y,H,.1,.2,1.12,STEEL,turn,top=False,bottom=False)


def fence(m, ring, z, h=1.15, step=3.5, loop=True):
    """Low mesh fence, close view only."""
    if not m.detail:
        return
    for a,b in zip(ring,ring[1:]+(ring[:1] if loop else [])):
        for t in (.08,.5,1):
            m.wire((*a,z+h*t),(*b,z+h*t),.025,MESH)
        n = max(1,round(hypot(b[0]-a[0],b[1]-a[1])/step))
        for i in range(n):
            m.box(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n,z,.09,.09,h,STEEL,top=False,bottom=False)


def platform(m):
    inner_e, inner_n = 164.6, 16.7
    areas = [rect(*DECK),rect(*LAWN),rect(*COURT),GOLF,round_(m,SWINGS),round_(m,PLAY)]
    top = [(WEST,SOUTH),(EAST,SOUTH),(EAST,ROOT_S),(inner_e,ROOT_S),(inner_e,inner_n),
           (149.9,inner_n),(145,NORTH),(WEST,NORTH)]
    m.cap(top,H,PAVING,holes=[r[::-1] for r in areas])
    # Slopes to the shore walk, on the Manhattan and Pier 26 sides.
    m.tri((149.9,inner_n,H),TURN,(145,NORTH,H),PAVING)
    m.quad((149.9,inner_n,H),(inner_e,inner_n,H),(*SHORE[3],MEET[3]),TURN,PAVING)
    line = [(inner_e,y) for y in (ROOT_S,-17.8,0,inner_n)]
    for i in range(3):
        m.quad((*line[i],H),(*SHORE[i],MEET[i]),(*SHORE[i+1],MEET[i+1]),(*line[i+1],H),PAVING)
    edge = [TURN,(145,NORTH,H),(WEST,NORTH,H),(WEST,SOUTH,H),(EAST,SOUTH,H),
            (EAST,ROOT_S,H),(inner_e,ROOT_S,H),(*SHORE[0],MEET[0])]
    for a,b in zip(edge,edge[1:]):
        m.quad((a[0],a[1],-.9),(b[0],b[1],-.9),b,a,FASCIA)
    if m.detail:
        # Shadowed bays between the pile caps.
        for a,b in (((WEST,SOUTH),(EAST,SOUTH)),((145,NORTH),(WEST,NORTH)),((WEST,NORTH),(WEST,SOUTH))):
            w = m.wall(a,b)
            w.row(max(2,round(w.length/6.4)),-.8,1.7,4.9,SHADOW,out=.06)
    railing(m,[(149.6,NORTH-.35),(WEST+.35,NORTH-.35),(WEST+.35,SOUTH+.35),(-77.2,SOUTH+.35)])
    railing(m,[(-75.2,SOUTH+.35),(60,SOUTH+.35)])
    railing(m,[(70.8,SOUTH+.35),(EAST+.35,SOUTH+.35),(EAST+.35,-37.4)])
    railing(m,[(EAST+.35,-40),(EAST+.35,ROOT_S+.35),(166.6,ROOT_S+.35)])
    for i in range(11):
        x = -122+24*i
        lamp(m,x,16.9,pi/2)
        lamp(m,x+7,-16,pi/2)
    for x,y in ((124.4,-41.6),(144,-41.8),(163.9,-41.4),(164,-9)):
        lamp(m,x,y)
    for i in range(20):
        x = -116+12*i+(1.5 if i%2 else 0)
        bent(m,x,15.4,H)
        if not 44 < x < 82:
            bent(m,x,-15.1,H)


def floats(m):
    """Boat landings recorded with the pier. Moored vessels are left out."""
    def slab(a,b,c,d,z,t=.5,tint=FLOAT):
        m.prism(rect(a,b,c,d),z-t,z,FASCIA,cap=tint)
    def gangway(a,b,y0,y1,za,zb):
        m.quad((a,y0,za),(b,y0,zb),(b,y1,zb),(a,y1,za),STEEL)
        for y in (y0,y1):
            m.beam((a,y,za+.95),(b,y,zb+.95),.06,STEEL,4 if m.detail else 3)
            if m.detail:
                m.quad(*[(x,y,z) for x,z in ((a,za-.2),(b,zb-.2),(b,zb),(a,za))],STEEL)
                for i in range(7):
                    t = i/6
                    x,z = a+(b-a)*t, za+(zb-za)*t
                    m.beam((x,y,z),(x,y,z+.95),.035,STEEL,3)
    slab(-91.4,-23.4,-89.8,SOUTH,H)
    slab(-77,-23,-75.5,SOUTH,H)
    gangway(-75.5,-63.5,-22.2,-20.8,H,.35)
    slab(-63.5,-23.1,-44.6,-20.2,.35)
    slab(59.9,-22.3,71.1,SOUTH,H)
    gangway(48,59.9,-22.3,-20.8,.4,H)
    slab(29.5,-23.4,48,-20,.4)
    slab(92.7,-42.7,102.2,-33.9,.62,.9,"bdbab2")
    gangway(102.2,EAST,-39.8,-37.7,.62,H)
    for x,y in ((94,-43.1),(100.8,-43.1),(94,-33.5),(100.8,-33.5)):
        m.column(x,y,-.8,.34,5.4,"5f5c58",8 if m.detail else 4,cap="e3e1da")


def chaise(m, x, y, turn):
    line = [(-1,.32),(-.45,.55),(.1,.3),(.5,.42),(1,1.02)] if m.detail else [(-1,.35),(.4,.35),(1,1)]
    def at(u,v,z):
        return x+u*cos(turn)-v*sin(turn), y+u*sin(turn)+v*cos(turn), z
    base = H+.55
    for (a,h),(b,k) in zip(line,line[1:]):
        m.quad(at(a,-.36,base+h),at(b,-.36,base+k),at(b,.36,base+k),at(a,.36,base+h),BLUE)
        for s in (-1,1):
            p = [at(a,.36*s,base+h-.14),at(b,.36*s,base+k-.14),at(b,.36*s,base+k),at(a,.36*s,base+h)]
            m.quad(*(p if s<0 else p[::-1]),BLUE)


def sun_deck(m):
    a,b,c,d = DECK
    m.prism(rect(*DECK),H-.05,H+.25,RISER,cap=WOOD[1])
    x0,y0,x1,y1 = a+1.6,b+1.6,c-1.2,d-1.6
    m.sides(rect(x0,y0,x1,y1),H+.25,rect(x0,y0,x1,y1),H+.55,RISER)
    n = 16 if m.detail else 1
    for i in range(n):
        p,q = (x0+(x1-x0)*t/n for t in (i,i+1))
        m.quad((p,y0,H+.55),(q,y0,H+.55),(q,y1,H+.55),(p,y1,H+.55),WOOD[i%2])
    for y in (-8.6,-6.8,-5,3.4,5.2,7):
        chaise(m,-121.6,y,0)
    for x in (-117,-112.4):
        for y in (-7.6,-.2,7.4):
            m.tree(x,y,H+.55,6.4,"honeylocust")


def field(m):
    a,b,c,d = LAWN
    # Cross walk behind the sun deck, then planted banks with three openings.
    m.prism(rect(*LAWN),H-.05,H+.12,CURB,cap="cfc8ba")
    m.prism(rect(a+4.6,-9.6,c-3.8,9.6),H+.08,H+.24,CURB,cap=FIELD)
    lines = ((-101.4,-79.6),(-77.6,-57.4),(-55.4,-34.6))
    for i,(p,q) in enumerate(lines):
        for s in (-1,1):
            y0,y1 = sorted((s*10.4,s*13.2))
            m.prism(rect(p,y0,q,y1),H+.07,H+.62,CURB,cap=GRASS if s>0 else MULCH)
            if m.detail:
                # Timber seat wall along the turf.
                m.box((p+q)/2,s*10.15,H+.24,q-p,.46,.4,SEAT,bottom=False)
                for j in range(9):
                    shrub(m,p+1.2+(q-p-2.4)*j/8,s*(11.7+.5*(-1)**j),H+.6,.72+.12*(j%3),
                          ("9caa58","b7a964","7f9f55")[(i+j)%3],5)
    for x in (-97,-90,-82,-73,-66,-52,-43):
        m.tree(x,-11.8,H+.6,6.2+.7*(int(-x)%3),"honeylocust")
    for x in (-98,-86,-70,-61,-47,-38):
        m.tree(x,14.7,H,5.6+.6*(int(-x)%3),"oak")
    m.prism(rect(-105.4,2.4,-102.4,12.8),H+.07,H+.6,CURB,cap=GRASS)
    m.prism(rect(-105.4,-12.8,-102.4,-2.4),H+.07,H+.6,CURB,cap=MULCH)
    m.prism(rect(-33.4,-13,-31.2,13),H+.07,H+.6,CURB,cap=GRASS)


def courts(m):
    a,b,c,d = COURT
    m.prism(rect(*COURT),H-.05,H+.32,CURB,cap=SAND)
    z = H+.32
    for i in range(3):
        x = -18.4+16.4*i
        for s in (-1,1):
            m.column(x,s*4.9,z,.17,2.45,"a8323c",6 if m.detail else 3)
        if m.detail:
            for h in (1.5,2.4):
                m.beam((x,-4.8,z+h),(x,4.8,z+h),.05,"f3eee0",4)
            for h in (1.72,1.95,2.18):
                m.wire((x,-4.8,z+h),(x,4.8,z+h),.02,"5b5f60")
            for u,v in ((-6.6,-4.2),(-6.6,4.2)):
                m.wire((x+u,v,z+.03),(x-u,v,z+.03),.04,"3f62b0")
            for u in (-6.6,6.6):
                m.wire((x+u,-4.2,z+.03),(x+u,4.2,z+.03),.04,"3f62b0")
    # Tall ball netting toward the south promenade, with court floodlights.
    n = 8 if m.detail else 4
    for s in (-1,1):
        for i in range(n+1):
            m.column(a+.5+(c-a-1)*i/n,s*12.2,z,.09,5.6 if s<0 else 3,STEEL,4 if m.detail else 3,cap=False)
        top = 5.6 if s<0 else 3
        m.beam((a+.5,s*12.2,z+top),(c-.5,s*12.2,z+top),.05,STEEL,3)
        if m.detail:
            for k in range(1,6):
                m.wire((a+.5,s*12.2,z+top*k/6),(c-.5,s*12.2,z+top*k/6),.016,MESH)
    for x in (-18,-2,14):
        m.beam((x,-12.2,z+5.6),(x,-10.7,z+6),.08,POLE,4 if m.detail else 3)
        m.box(x,-10.5,z+5.85,.8,.5,.16,POLE)
        m.box(x,-10.5,z+5.8,.66,.38,.05,lit("fff4d8"),top=False)
        m.light(x,-10,z+5.7,12,"ffe3b0")
    # Blue lounge seats face the sand from both ends.
    for x,s in ((a+1.3,1),(c-1.3,-1)):
        if m.detail:
            for j in range(9):
                y = -8+2*j
                m.box(x,y,z,1.5,1.2,.34,BLUE,bottom=False)
                m.box(x-s*.62,y,z+.34,.26,1.2,.5,BLUE,bottom=False)
        else:
            m.box(x,0,z,1.5,17,.5,BLUE,bottom=False)


def golf(m):
    z = H+.35
    pad(m,GOLF,z,MULCH)
    fence(m,GOLF,z)
    greens = [[(30,7),(34,10.6),(40,9.4),(39,6.6),(34,6)],
              [(42,8),(46,11),(53,10),(52,7),(47,6.6)],
              [(55.5,9),(60,11),(66,8.6),(63,6),(57,6)],
              [(68,9.4),(74,10.6),(78,8),(75,5.6),(70,6)],
              [(30,-1),(33,3),(38,2.6),(37,-1),(33,-4)],
              [(30,-9),(35,-7),(43,-8.6),(42,-11),(33,-11.4)],
              [(40.6,-1),(44,3.4),(50,3.6),(49,.6),(44,-4.6)],
              [(61.6,1),(66,4),(73,3.2),(71,.2),(65,-.8)],
              [(84,-11.6),(82.4,-7),(85,-3),(88.4,-5),(88,-11)],
              [(85.4,1),(84.4,6),(86.4,10.6),(89,8),(88.6,1)]]
    for i,g in enumerate(greens):
        m.prism(round_(m,g,3),z-.03,z+.14,"d7cdb5",cap=GREEN if i%3 else "4db46a")
        if m.detail:
            x,y = (sum(p[k] for p in g)/len(g) for k in (0,1))
            m.beam((x,y,z+.14),(x,y,z+1.5),.03,"f4f1e6",3)
            m.tri((x,y,z+1.5),(x+.6,y,z+1.3),(x,y,z+1.1),"e4573d")
            m.tri((x,y,z+1.1),(x+.6,y,z+1.3),(x,y,z+1.5),"e4573d")
    # Little stream and pool beside the rock cave.
    m.prism(round_(m,[(53.4,1),(56,4.4),(60,4),(60,.6),(56.6,-.8)],3),z-.03,z+.1,ROCK,cap=water("58b6cf"))
    for i,(x,y,rx,ry,h) in enumerate(((53.6,4.6,1.6,1,1),(60.8,3.2,1.2,1.5,1.3),(41,5,1.5,1,.9),(31.4,-5.6,1.4,1,.8),
                                     (76.4,1.4,1.5,1.2,1.1),(83.4,8.8,1,1.2,.8))):
        if m.detail or i<2:
            boulder(m,x,y,z,rx,ry,h,i,ROCK,"c39a78")
    # The course's stone cave: two piers and a heavy capstone, open between.
    for x,y,rx,ry,h,k in ((77.8,-3.4,1.5,2.4,2.5,8),(82,-1.6,1.5,2.2,2.6,9)):
        boulder(m,x,y,z,rx,ry,h,k,ROCK,"c39a78")
    boulder(m,79.9,-2.5,z+2.2,3.5,2.5,1.05,11,"b48b6b","c9a27f")
    if m.detail:
        for i,(x,y) in enumerate(((29,11.6),(40.6,11.6),(54,11.8),(67.4,11.6),(80.4,11.4),(29,3.8),(39.4,-3.6),(46.4,-10),
                                  (28.8,-6.4),(80,3.4),(81.4,-12.6),(77,4.2),(51.4,5.4),(89.6,-1),(37.6,-5.4),(68,-.9))):
            shrub(m,x,y,z,.8+.12*(i%3),("7fa04f","b3a45b","5f9150")[i%3],5)
    for x,y,t in ((33.6,-5.2,6.6),(40.4,2.6,7),(47.4,5.2,6.2),(53,-.6,6.4),(66.6,5.4,6.6),(79.4,9.4,7),(82,-8.8,6),(37,11.6,6)):
        m.tree(x,y,z,t,"honeylocust")


def sloped(m, ring, height, thick, tint, under):
    """Roof slab whose top follows height(x, y)."""
    top = [(x,y,height(x,y)) for x,y in ring]
    low = [(x,y,h-thick) for x,y,h in top]
    for i in range(1,len(ring)-1):
        m.tri(top[0],top[i],top[i+1],tint)
        m.tri(low[0],low[i+1],low[i],under)
    for i in range(len(ring)):
        j = (i+1)%len(ring)
        m.quad(low[i],low[j],top[j],top[i],ZINC_WALL)


def snack_building(m):
    """Golf counter and snack bar: two zinc rooms, a covered passage, tilted roofs."""
    roof_w = [(48.5,-10.45),(64.9,-13.3),(66.2,-9.6),(66.2,-2.9),(52.6,-2.8),(48.5,-5)]
    def rise(x,y):
        return H+7.16-(x-48.5)*.165       # surveyed high point at the river end
    sloped(m,roof_w,rise,.32,ZINC,"d9d6c8")
    roof_e = [(65.6,-9.6),(73.7,-9.6),(73.75,-3.1),(65.6,-3)]
    sloped(m,roof_e,lambda x,y: H+3.55+(x-65.6)*.075,.28,ZINC,"d9d6c8")
    rooms = [([(50.6,-9.2),(57.4,-10.3),(57.4,-4.2),(50.6,-4.8)],0),
             ([(60.6,-10.9),(64.6,-11.6),(65.4,-9),(65.4,-4),(60.6,-4)],1),
             ([(65.4,-9),(72.8,-9),(72.8,-3.7),(65.4,-3.7)],2)]
    for ring,k in rooms:
        def top(x,y):
            return H+3.2 if k==2 else rise(x,y)-.31
        m.prism(ring,H,H+1.05,TILE,cap=False)
        for i,(a,b) in enumerate(zip(ring,ring[1:]+ring[:1])):
            m.quad((*a,H+1.05),(*b,H+1.05),(*b,top(*b)),(*a,top(*a)),ZINC_WALL)
            w = m.wall(a,b)
            n = max(1,round(w.length/2.3))
            if k==2 and i==3:
                continue
            for j in range(n):
                s = w.length*(j+.5)/n
                pane = glass("5d7f8d")
                if (i,j,k) in ((0,1,0),(3,0,0),(0,0,1),(0,1,2),(2,0,2)):
                    pane = lit("ffdca0")
                w.panel(s,H+1.2,w.length/n-.35,1.7,pane,.05)
    if m.detail:
        # Square skylights over the passage and rooms, and a thin radio mast.
        for i,(x,y) in enumerate(((52,-8),(55,-6.2),(56.8,-9.3),(58.6,-7),(59.4,-10),(61.4,-5.2),(62.2,-8.4),(64.2,-6.8))):
            q = [(x-.45,y-.45),(x+.45,y-.45),(x+.45,y+.45),(x-.45,y+.45)]
            m.quad(*[(u,v,rise(u,v)+.09) for u,v in q],glass("3f5b6b"))
        m.box(69.4,-6.4,H+3.7,1.7,1.2,.8,STEEL,bottom=False)
    m.beam((66.7,-5,H+3.4),(66.7,-5,H+7.1),.05 if m.detail else .08,STEEL,4 if m.detail else 3)
    m.light(59,-7.5,H+3.4,8,"ffcf90")


def small_swings(m):
    ring = round_(m,SWINGS)
    pad(m,ring,H+.38,GRASS)
    z = H+.5
    tones = ("d98b4f","7db7dc","5f8f7d","e6b877","c9724a","9fc9e4")
    for a,b,c,d in ((100,-8.6,111.6,11.4),(114.2,-10.4,120.2,2)):
        m.sides(rect(a,b,c,d),H+.33,rect(a,b,c,d),z,CURB)
        nx = round((c-a)/2.9) if m.detail else 2
        ny = round((d-b)/(1.7 if m.detail else 5))
        for i in range(nx):
            for j in range(ny):
                p,q = a+(c-a)*i/nx, a+(c-a)*(i+1)/nx
                r,s = b+(d-b)*j/ny, b+(d-b)*(j+1)/ny
                m.quad((p,r,z),(q,r,z),(q,s,z),(p,s,z),tones[(i*5+j*j+3*j*i)%6])
        fence(m,rect(a,b,c,d),z,1.05)
    # Timber-post bucket swings.
    for x in (105.8,):
        for y0,y1 in ((-6.6,0),(2.6,9.2)):
            for y in (y0,y1):
                m.column(x,y,z,.14,2.9,"8a5638",5 if m.detail else 3)
            m.beam((x,y0,z+2.7),(x,y1,z+2.7),.1,"8a5638",4 if m.detail else 3)
            if m.detail:
                for y in (y0+1.7,y1-1.7):
                    for s in (-.22,.22):
                        m.wire((x,y+s,z+2.7),(x,y+s,z+.75),.02,"55585a")
                    m.box(x,y,z+.55,.42,.5,.3,"2f3a42")
    for x,y in ((97.6,-4),(98.4,8.6),(112.8,-6),(112.9,3.4),(121,-1),(118,-12.6)):
        m.tree(x,y,H+.38,6.2,"honeylocust")


def playground(m):
    pad(m,round_(m,PLAY),H+.38,GRASS)
    z = H+.5
    def ground(points, top, tint, steps=3):
        m.prism(round_(m,points,steps),H+.33,top,CURB,cap=tint)
    # Dark safety tiles under the big swings, a sand crescent, water court and blue play floor.
    ground([(133,10.8),(142,11.2),(152,8),(158.6,1),(159.4,-7),(152.6,-11.6),(149.4,-4),(143.4,2.4),(135.6,5.4)],z,"66727f")
    ground([(125.8,6.6),(131.6,7),(133.6,2),(129.6,-5),(127.2,-9),(124.8,-4)],z,"8f959b")
    ground([(134,3.4),(141.6,.6),(147.4,-5.6),(149.2,-12),(143.6,-19.4),(135.4,-19.8),(130.8,-13),(131.6,-4)],z,"e2cda2")
    ground([(127.8,-24),(130.4,-20.8),(137,-23.2),(144.6,-22),(151,-15.6),(158,-13.4),(161.4,-19),(161.2,-30),(157.6,-36.4),
            (147,-36.4),(137,-35.8),(129,-34.4)],z,"5f8fc6")
    ground([(131,-27.4),(137,-26),(145,-25.6),(152,-21),(157.6,-19.6),(158,-23.4),(151.6,-26.4),(145.6,-31),(136,-31.6)],z+.11,"6b63b4")
    ground([(139.6,-28),(145,-28.6),(150.6,-24.6),(153.6,-26),(149,-31.6),(141.6,-33)],z+.22,"e7a24c")
    # Curved concrete climbing wall, highest in the middle, dotted with holds.
    n = 12 if m.detail else 6
    def arc(t, r):
        a = -2.02+1.72*t
        return 139.4+r*cos(a), -7+r*sin(a)
    def crest(t):
        return z+.7+2.2*sin(pi*(.12+.76*t))
    for i in range(n):
        t,u = i/n,(i+1)/n
        a,b,c,d = arc(t,14.9),arc(u,14.9),arc(u,14.1),arc(t,14.1)
        m.quad((*a,z),(*b,z),(*b,crest(u)),(*a,crest(t)),"c4c2bb")
        m.quad((*c,z),(*d,z),(*d,crest(t)),(*c,crest(u)),"cfcdc5")
        m.quad((*a,crest(t)),(*b,crest(u)),(*c,crest(u)),(*d,crest(t)),"dedbd2")
        if m.detail and 0 < i < n-1:
            w = m.wall(a,b)
            for k in range(4):
                w.box(w.length*(.15+.23*k),z+.6+.42*((i*3+k*2)%4),.17,.12,.17,("d3503c","e3b03e","3d8f6a","3f6fb5")[(i+k)%4])
    for t in (0,1):
        a,b = arc(t,14.1),arc(t,14.9)
        if t: a,b = b,a
        m.quad((*a,z),(*b,z),(*b,crest(t)),(*a,crest(t)),"c4c2bb")
    # Steel arch swings.
    frames = ((139.6,8),(145.4,6.2),(150.4,2.4),(154.2,-2.8))
    for i,(x,y) in enumerate(frames):
        turn = (-.3,-.45,-.78,-1.05)[i]
        u,v = -sin(turn),cos(turn)
        k = 5 if m.detail else 3
        path = [(x+1.2*cos(pi*j/k)*u,y+1.2*cos(pi*j/k)*v,z+1.9+1.1*sin(pi*j/k)) for j in range(k+1)]
        path = [(*path[0][:2],z)]+path+[(*path[-1][:2],z)]
        m.rail(path,.08,STEEL,4 if m.detail else 3)
        if i:
            p,q = frames[i-1],(x,y)
            m.beam((*p,z+3),(*q,z+3),.08,STEEL,4 if m.detail else 3)
            if m.detail:
                for t in (.3,.7):
                    sx,sy = p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t
                    for e in (-.05,.05):
                        m.wire((sx+(q[0]-p[0])*e,sy+(q[1]-p[1])*e,z+3),(sx+(q[0]-p[0])*e,sy+(q[1]-p[1])*e,z+.6),.02,"55585a")
                    m.box(sx,sy,z+.52,.6,.28,.08,"2f3a42",atan2(q[1]-p[1],q[0]-p[0]))
    # Climbing tower with a canopy and two slides.
    x,y,top = 146.4,-28.4,z+.22
    for u in (-1.2,1.2):
        for v in (-1.2,1.2):
            m.beam((x+u,y+v,top),(x+u,y+v,top+3.1),.09,"2e4687",4 if m.detail else 3)
    m.box(x,y,top+1.35,2.5,2.5,.16,"e08d33")
    m.dome(x,y,top+3.05,1.85,.75,"2f8f83",8 if m.detail else 4,2 if m.detail else 1)
    for s in (-1,1):
        m.quad(*[(x+s*(1.2+p),y+q,top+h) for p,q,h in ((0,-.45*s,1.5),(3.1,-.45*s,.2),(3.1,.45*s,.2),(0,.45*s,1.5))],"f0a23a")
        if m.detail:
            for q in (-.45,.45):
                m.beam((x+s*1.2,y+q,top+1.68),(x+s*4.3,y+q,top+.36),.08,"f0a23a",4)
            m.box(x,y+s*1.2,top+1.5,2.4,.1,.8,"3657a6")
    # Rope net pyramid and a spinning disc.
    a,b = 134.4,-29.6
    m.beam((a,b,z),(a,b,z+3.6),.08,STEEL,4 if m.detail else 3)
    if m.detail:
        feet = [(a+2.4*cos(pi*i/3),b+2.4*sin(pi*i/3)) for i in range(6)]
        for i,p in enumerate(feet):
            m.wire((*p,z+.15),(a,b,z+3.55),.035,"c4413a")
            for t in (.25,.5,.75):
                q = feet[(i+1)%6]
                m.wire(*[(e[0]+(a-e[0])*t,e[1]+(b-e[1])*t,z+.15+3.4*t) for e in (p,q)],.028,"c4413a")
        m.column(156.6,-32.6,z,1.25,.22,"e3b23c",10)
        # Water play: arches, posts and boulders by the sand.
        for x,y,tint in ((154.4,-16.6,"57a9e0"),(158,-24.6,"f0b43c"),(131.2,-24.2,"57a9e0")):
            path = [(x-1+cos(pi*j/5),y,z+1.7+.8*sin(pi*(1-j/5))) for j in range(5,-1,-1)]
            m.rail([(x-2,y,z)]+path+[(x,y,z)],.07,tint,4)
        m.column(127.8,2,z,.16,1.4,"3f8fd0",6)
        m.column(129.2,-1.6,z,.16,1.1,"f0b43c",6)
    for i,(x,y,r) in enumerate(((133.4,-1.6,1.1),(134.8,-15.6,1.3),(145.4,-9.6,1.2))):
        boulder(m,x,y,z,r,r*.8,.8,20+i,"a59a88","bdb29d")
    if m.detail:
        for i,(x,y) in enumerate(((125.8,-31),(127,-36),(134,-37.8),(141.6,-37.4),(151,-38.4),(160,-37.4),(162.4,-24),(162.2,-14),
                                  (161,3),(157.6,9.6),(149,12.2),(140,12.6),(131,12),(124.6,3.6))):
            shrub(m,x,y,H+.36,.8+.1*(i%3),("9caa58","6f9b52","b7a964")[i%3],5)
    for i,(x,y) in enumerate(((126.6,-33.6),(133.6,-38),(145,-37.8),(155.6,-38.4),(162.3,-31),(162,-19),(160.6,6.4),
                              (153.6,12),(144.6,12.6),(134,12.6),(124.7,-7.4),(128.6,-12.4))):
        m.tree(x,y,H+.38,5.8+.7*(i%3),("honeylocust","oak")[i%4==2])


def build(m):
    platform(m)
    floats(m)
    sun_deck(m)
    field(m)
    courts(m)
    golf(m)
    snack_building(m)
    small_swings(m)
    playground(m)
