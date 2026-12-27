"""Brooklyn Bridge Park, Pier 6. A planted pier with a loop of garden walks,
three sand courts and a low concession building, then the playgrounds ashore.

Local x runs from the river to Furman Street and y toward Pier 5. The deck
is level at its surveyed height. The map's ground climbs gently beneath it,
so an apron joins the two at the root and play areas ashore are draped.
"""
from math import atan2, cos, hypot, pi, sin
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union
from art import (circle, clear_glass, edges, glass, leaf, lit, metal, pavement, pavers,
                 rectangle, room_window, water)
from details import boulder

D = 1.79                # deck, 2.98 m above datum. Local ground is 1.19 m.
DECK = [(-104.9,-43.5),(98.5,-47.4),(98.5,-39),(97.5,-29),(97.4,-10),(96.1,14.8),(93.6,14.8),
        (94.4,49),(94.2,55.6),(-100.3,60.2),(-104.7,56.1),(-109.2,-38.6)]
ROOT = 92.4             # deck stops here and the apron begins
PIER = [(-104.9,-43.5),(ROOT,-47.2),(ROOT,55.65),(-100.3,60.2),(-104.7,56.1),(-109.2,-38.6)]
GARDEN = [(-97.5,-32.6),(88,-36.3),(88.6,-27),(91,45),(-94,49)]
HOUSE = (83.35,5.25,19,18)      # BIN 3397706
SANDBOX, SLIDES, SPLASH = (134,-17), (167.5,-18.5), (112,-8)
SWINGS = [(118.5,-50,4.6),(119,-66.2,4.8),(134.5,-65.3,5.4),(148.5,-51,5),(167,-61,5.4),(182,-59.5,5.2)]
SHORE = [(98.5,-76),(196,-71.5),(189.5,4.5),(145,2),(126,6),(103,14.5)]

PLACE = dict(name="Brooklyn Bridge Park Pier 6", at=[-74.0026,40.69318], angle=-23.2,
             group="park", order=22, anchor=[-8,6,5], view=[16,-4,2,17.62,55,14], detail=170,
             area=PIER[:1]+SHORE[:3]+[(145,2),(126,6),(103,14.5),(ROOT,55.65)]+PIER[3:],
             replace=[list(HOUSE)],
             pierCut=[[(-104.9,-43.5),(99.2,-47.5),(94.3,55.7),(-100.3,60.2),(-104.7,56.1),(-109.2,-38.6)]],
             outlineCut=[[(92.2,-47.4),(98.7,-47.4),(98.7,55.7),(92.2,55.7)]],
             clear=[DECK, circle(*SANDBOX,12.5,14), circle(*SLIDES,12.5,14), circle(*SPLASH,8.5,12)]
                   +[circle(x,y,r+1.2,10) for x,y,r in SWINGS])

CONCRETE = pavers("d8d0c0")
WALK = pavers("c9bba4")
EDGE = "e6e1d6"
SLAB = "b9b2a6"
SHADE = "4d5558"
PILE = "7d776d"
STEEL = metal("5c666a")
RAIL = metal("7c878a")
WOOD = "b98a5e"
SAND = "ecd9a8"
LAWN = "84b257"          # turf() is floodlit at night
BANK = "739f4b"
HEDGE = leaf("55803f")
MEADOW = "a9a854"
ZINC = metal("4c565b")
CLAY = "b9603f"
SOFT = "5d92b4"

# Garden walks, by width.
WALKS = [
    (4.4, [(-96,-36),(-90,-25),(-82,-19.5),(-73,-21.5),(-63,-29),(-54,-30.5),(-43,-25),(-35,-15),(-31.5,-9)]),
    (4.6, [(-31.5,-9),(-34,2),(-30.5,13),(-29,23),(-34.5,33),(-41,41),(-42,51)]),
    (3.4, [(-32.5,30),(-26,38),(-23,51)]),
    (3.4, [(-5,51),(-8.5,38),(-15.5,30),(-16,21.5),(-8.5,15.5),(4,18),(15,17.5),(22.5,11)]),
    (5, [(-31.5,-9),(-19,-7),(-11,-14),(-2,-18),(10,-15.5),(23,-8)]),
    (4, [(22.5,11),(25,2),(23,-8)]),
    (3.4, [(22.5,11),(19.5,27),(23,51)]),
    (6.4, [(23,-8),(42,-14.5),(62,-23),(80,-29),(96,-32)]),
    (3.4, [(22.5,11),(33,2),(47,-4),(62,-9)]),
    (3.4, [(20,-12),(17,-23),(24,-40)]),
    (4, [(59,-20),(58,-28),(63,-41)]),
    (2.6, [(-29,23),(-15.5,24)]),
]
PICNIC = [(-99,8),(-90,7.5),(-83,10),(-57,50),(-99,50)]
COURTS = [(49,18.2),(90.3,18.2),(90.6,41.6),(50,42.4)]
FORECOURT = [(57,-19),(60,-6),(68,14),(72,17.5),(95,17.5),(95,-20),(84,-19.5),(74,-17.5),(66,-18.5)]

# x, y, height, species. Placed by eye along the walks.
TREES = [
    (-85,-2,7.2,'pine'),(-73,2,7.6,'pine'),(-66,-9,7.4,'pine'),(-93,-9,5,'birch'),(-94,-18,4.8,'birch'),
    (-79,-29,5.6,'oak'),(-68,-31,5,'birch'),(-43,-31,7,'pine'),(-46,-18,6.2,'oak'),(-40,-8,6.6,'oak'),
    (-41,8,7.2,'pine'),(-39,17,6.4,'maple'),(-47,14,6,'birch'),(-41,24,6.2,'oak'),(-49,37,5.8,'birch'),
    (-33,43,6.2,'pine'),(-51,22,5.6,'birch'),(-26,-14,5.8,'maple'),(-24,-24,7.2,'pine'),(-6,-26,6.6,'oak'),
    (-14,-30,5.8,'birch'),(4,-24,7,'pine'),(8,-32,5.6,'birch'),(-37,-31,5.4,'maple'),
    (0,30,7,'oak'),(7,25,6.4,'maple'),(12,37,6.4,'birch'),(3,42,5.8,'oak'),(14,25,6.6,'pine'),(-3,24,5.8,'birch'),
    (27,39,7.2,'pine'),(28,30,7.6,'oak'),(33,43,6,'birch'),(29,20,6.8,'maple'),(35,27,6.4,'pine'),(42,37,5.8,'birch'),
    (34,8,6,'birch'),(44,11,7.6,'pine'),(50,4,7.4,'oak'),(56,12,6.4,'maple'),(42,1.5,5.8,'oak'),
    (30,-6,5.6,'maple'),(40,-9.5,5.8,'birch'),(50,-13,5.4,'maple'),
    (28,-17,6.6,'oak'),(30,-25,7,'maple'),(39,-20,6.2,'birch'),(49,-24,6.4,'oak'),(53,-31,6,'maple'),(36,-32,5.6,'birch'),
    (68,-31,6.4,'oak'),(75,-33,6.8,'maple'),(82,-33.5,6,'birch'),(79,-22.5,6,'maple'),(85.5,-24,5.8,'birch'),
    (48,43.9,5.2,'birch'),(60,43.9,5,'birch'),(74,43.5,5,'birch'),(86,43.1,5,'birch'),
]
LAMPS = [(-86,-33.7),(-48,-34.4),(-10,-35.1),(28,-35.8),(66,-36.5),
         (-84,49.6),(-48,48.9),(-12,48.2),(38,47.2),(82,46.4),(-98.4,-4),(-97,26)]


def ring(poly):
    """Counterclockwise corners without the repeated end."""
    pts = list(poly.exterior.coords)[:-1]
    return [(round(x,2),round(y,2)) for x,y in (pts if poly.exterior.is_ccw else pts[::-1])]


def pieces(shape, least=8):
    parts = getattr(shape,"geoms",[shape])
    return [p for p in parts if p.geom_type=="Polygon" and p.area>least]


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def mound(m, poly, rise, inset, bank, top, wall=EDGE):
    """Planted bed: low kerb, sloping bank and a level crown."""
    fine = .25 if m.detail else .9
    poly = poly.simplify(fine)
    lip = D+.32
    outer = ring(poly)
    m.prism(outer,D-.03,lip,wall,cap=False)
    crowns = pieces(poly.buffer(-inset,join_style=2).simplify(fine*2),12)
    if not crowns:
        m.cap(outer,lip,bank)
        return []
    import mapbox_earcut as earcut
    import numpy as np
    inner = [ring(c) for c in crowns]
    points = outer+[p for r in inner for p in r]
    ends = np.cumsum([len(outer)]+[len(r) for r in inner],dtype=np.uint32)
    at = [(*p,lip if i<len(outer) else D+rise) for i,p in enumerate(points)]
    for i,j,k in earcut.triangulate_float64(np.array(points,dtype=np.float64),ends).reshape(-1,3):
        m.tri(at[i],at[j],at[k],bank)
    for r in inner:
        m.cap(r,D+rise,top)
    return crowns


def railing(m, path, inset_posts=4.4):
    for a,b in zip(path,path[1:]):
        length = hypot(b[0]-a[0],b[1]-a[1])
        m.beam((*a,D+1.08),(*b,D+1.08),.05 if m.detail else .1,RAIL,4 if m.detail else 3)
        if m.detail:
            for h in (.35,.7):
                m.wire((*a,D+h),(*b,D+h),.016,RAIL)
            n = max(1,round(length/inset_posts))
            for i in range(n+1):
                m.box(*mix(a,b,i/n),D,.1,.1,1.08,STEEL,atan2(b[1]-a[1],b[0]-a[0]),top=False,bottom=False)


def bush(m, x, y, z, r, h, tint):
    n = 5
    m.column(x,y,z,r*.75,h*.5,tint,n,r,cap=False,phase=x)
    m.column(x,y,z+h*.5,r,h*.5,tint,n,0,phase=x)


def table(m, x, y, z, turn=0, tint=WOOD, w=2):
    def at(v):
        return x-v*sin(turn), y+v*cos(turn)
    if not m.detail:
        m.box(x,y,z+.42,w,1.5,.3,tint,turn,bottom=False)
        return
    m.box(x,y,z+.7,w,.8,.07,tint,turn)
    for v in (-.72,.72):
        m.box(*at(v),z+.42,w,.28,.06,tint,turn,bottom=False)
    m.box(x,y,z,w*.6,.12,.7,STEEL,turn,top=False,bottom=False)


def lamp(m, x, y, inward):
    """Tall timber mast with a pair of shielded floodlights."""
    m.column(x,y,D,.17,8.6,"8b6f55",6 if m.detail else 4,.12)
    m.box(x,y+inward*.55,D+8.15,.75,1.1,.2,STEEL,top=STEEL,bottom=False)
    m.quad((x-.32,y+inward*1.05,D+8.13),(x-.32,y+inward*.1,D+8.13),
           (x+.32,y+inward*.1,D+8.13),(x+.32,y+inward*1.05,D+8.13),lit("ffe3b0"))
    m.light(x,y+inward*.6,D+7.9,15,"ffc987",True)


def structure(m):
    # Concrete slab over a dark recess. Pile fronts stand along the water.
    m.prism(PIER,D-.75,D,SLAB,cap=False)
    inner = ring(Polygon(PIER).buffer(-.45,join_style=2))
    m.prism(inner,-2.6,D-.75,SHADE,cap=False)
    m.cap(PIER,D,CONCRETE,[GARDEN[::-1]])
    m.cap(GARDEN,D,WALK)
    for a,b in edges(PIER):
        length = hypot(b[0]-a[0],b[1]-a[1])
        if length<20 or a[0]==b[0]:
            continue
        turn = atan2(b[1]-a[1],b[0]-a[0])
        n = round(length/(6.1 if m.detail else 18.3))
        for i in range(n):
            x,y = mix(a,b,(i+.5)/n)
            x,y = x-.3*sin(turn),y+.3*cos(turn)
            m.box(x,y,-2.6,.62,.5,D+1.85,PILE,turn,top=False,bottom=False)
        # Pale timber stringpiece at the lip.
        p,q = mix(a,b,.004),mix(a,b,.996)
        m.beam((p[0]-.25*sin(turn),p[1]+.25*cos(turn),D+.12),(q[0]-.25*sin(turn),q[1]+.25*cos(turn),D+.12),.2,"a48d72",4)
    # The apron meets the slope of the waterfront path.
    levels = [(-47.2,1.5),(-38,1.64),(-20,1.86),(0,1.94),(20,1.64),(40,1.34),(55.65,1.08)]
    for (y,h),(v,k) in zip(levels,levels[1:]):
        m.quad((ROOT,y,D),(98.6,y,h),(98.6,v,k),(ROOT,v,D),pavement("b7b0a5"))
    m.quad((ROOT,-47.2,-1),(98.6,-47.2,-1),(98.6,-47.2,1.5),(ROOT,-47.2,D),SLAB)
    m.quad((98.6,55.65,-1),(ROOT,55.65,-1),(ROOT,55.65,D),(98.6,55.65,1.08),SLAB)
    railing(m,[(91.6,-45.3),(-103.9,-41.6),(-107.3,-37.8),(-103,55.3),(-99.6,58.3),(91.6,53.9)],6.5)


def garden(m):
    paths = unary_union([LineString(p).buffer(w/2,quad_segs=2,cap_style=2,join_style=1) for w,p in WALKS])
    open_ground = unary_union([paths]+[Polygon(p).buffer(0) for p in (PICNIC,COURTS,FORECOURT)])
    beds = pieces(Polygon(GARDEN).difference(open_ground).buffer(-.15,join_style=2),14)
    grass = []
    for bed in beds:
        c = bed.representative_point()
        west = bed.contains(Point(-64,6))
        meadow = bed.contains(Point(-2,0)) or bed.contains(Point(-20,34))
        narrow = bed.area<420
        if meadow:
            crowns = mound(m,bed,.62,2.2,"8ea04c",MEADOW)
            grass += crowns
        elif west:
            mound(m,bed,1.05,6,BANK,LAWN)
        elif narrow:
            mound(m,bed,.7,1.6,BANK,"6d9446")
        else:
            mound(m,bed,1.15,4.2,BANK,LAWN)
        # Shrubs gather along the walks, leaving the west lawn open.
        if not m.detail or meadow:
            continue
        line = bed.buffer(-1.25).exterior if bed.buffer(-1.25).geom_type=="Polygon" else None
        if line is None or line.is_empty:
            continue
        step = 4.2
        for i in range(int(line.length/step)):
            p = line.interpolate(i*step)
            if west and not (p.x>-52 or p.y<-14):
                continue
            if (i*7)%11<3:
                continue
            bush(m,round(p.x,1),round(p.y,1),D+.36,1.05+.15*(i%3),1.15+.25*(i*5%3),
                 leaf(("55803f","6c8f45","7f7f49")[i*3%7%3]))
    # Flower drifts are flat color at a distance and small tufts nearby.
    drift = [(-21,6,5,3.4,"c9ab52"),(-8,8,6,2.8,"b98a9e"),(5,9,6,3,"c9ab52"),(15,5,4,4.6,"a28db0"),
             (12,-6,5,3,"b98a9e"),(1,-3,5.4,3,"bd9552"),(-13,-2,5,2.4,"a28db0"),(0,-11,5,2.4,"c9ab52"),
             (-20,33,3.2,4,"c9ab52"),(-15,40,3.4,2.2,"b98a9e")]
    for i,(x,y,a,b,tint) in enumerate(drift):
        blob = Polygon([(x+a*cos(pi*j/5)*(1+.18*(j%3-1)),y+b*sin(pi*j/5)) for j in range(10)])
        for crown in grass:
            for p in pieces(blob.intersection(crown.buffer(-.4)),4):
                m.cap(ring(p),D+.72,tint)
                if m.detail:
                    x0,y0,x1,y1 = p.bounds
                    for j in range(int(p.area/6)):
                        u,v = x0+(x1-x0)*((j*.7549+.3)%1),y0+(y1-y0)*((j*.5698+.1)%1)
                        if p.contains(Point(u,v)):
                            m.column(round(u,1),round(v,1),D+.72,.34,.62,(tint,"8c9a48","e6d597")[j%3],3,0)
    # White curb walls mark the two long edges of the garden.
    for a,b in (((-97.5,-33),(57,-36.1)),((66,-36.3),(88,-36.7)),((-94,49.4),(-45,48.3)),((-20,47.75),(-8,47.5)),
                ((-3,47.4),(20,46.9)),((26,46.8),(91,45.4))):
        m.box(*mix(a,b,.5),D,hypot(b[0]-a[0],b[1]-a[1]),.42,.55,"f1eee6",atan2(b[1]-a[1],b[0]-a[0]),bottom=False)
    for x,y,h,kind in TREES:
        m.tree(x,y,D+.45,h,kind)
    for x,y in LAMPS:
        lamp(m,x,y,1 if y<0 else -1)
    # Picnic tables on the northwest plaza and benches facing the harbor.
    for i,(x,y) in enumerate(((-90,42),(-81,43),(-71,42),(-86,34),(-77,34.5),(-91,26),(-81,26),(-89,17.5),(-81,17),(-69,34))):
        table(m,x,y,D,(i*2%5)*.55,w=2.6)
    for i in range(5):
        m.box(-101.6+.25*i,-20+6*i,D+.42,.5,3,.1,WOOD,.05,bottom=m.detail)
        if m.detail:
            for v in (-1,1):
                m.box(-101.6+.25*i,-20+6*i+v,D,.4,.12,.42,STEEL,.05,top=False,bottom=False)


def courts(m):
    m.prism(COURTS,D-.03,D+.16,WOOD,cap=SAND)
    for i in range(3):
        x,y = 56.6+13.6*i,30.2-.2*i
        for s in (-1,1):
            m.column(x+s*4.9,y,D+.16,.09,2.5,STEEL,5 if m.detail else 3)
        # Net tape, light mesh and boundary tapes.
        m.box(x,y,D+2.45,9.8,.06,.12,"f4f1e4")
        m.quad((x-4.9,y,D+1.55),(x+4.9,y,D+1.55),(x+4.9,y,D+2.45),(x-4.9,y,D+2.45),clear_glass("dfe5df"))
        m.quad((x+4.9,y-.03,D+1.55),(x-4.9,y-.03,D+1.55),(x-4.9,y-.03,D+2.45),(x+4.9,y-.03,D+2.45),clear_glass("dfe5df"))
        for u,v,w,d in ((0,-8,8.1,.14),(0,8,8.1,.14),(-4,0,.14,16),(4,0,.14,16)):
            z = D+.24
            m.quad(*[(*p,z) for p in rectangle(x+u,y+v,w,d)],SOFT)
    if m.detail:
        # Ball stops at each end stay slim and open.
        for a,b in ((COURTS[0],COURTS[3]),(COURTS[1],COURTS[2]),(COURTS[0],COURTS[1])):
            n = max(3,round(hypot(b[0]-a[0],b[1]-a[1])/6))
            for i in range(n+1):
                m.column(*mix(a,b,i/n),D,.05,3.3,STEEL,4,cap=False)
            for h in (1.1,2.2,3.3):
                m.wire((*a,D+h),(*b,D+h),.02,RAIL)


def concession(m):
    x,y,w,d = HOUSE
    top = D+3.58
    outline = rectangle(x,y,w,d)
    m.prism(outline,D-.03,top,ZINC,cap=False)
    m.cap(outline,top-.02,pavers("c6a27c"))
    for s in m.walls(outline):
        # Folding shop fronts between dark metal panels, beneath a plain band.
        n = 5
        for i in range(n):
            u = (i+.5)*s.length/n
            tint = room_window("536b76",*s.pt(u,D+.8)) if i in (1,2,3) else metal("626d71")
            s.panel(u,D+.3,s.length/n-.5,2.35,tint,.05)
            if m.detail and i in (1,2,3):
                for k in (-1,0,1):
                    s.box(u+k*.86,D+.3,.07,.08,2.35,STEEL,.07)
                s.box(u,D+2.72,s.length/n-.4,.9,.09,metal("8f9a9b"),.45)
        s.box(s.length/2,top-.45,s.length+.2,.2,.55,metal("38434a"),.02)
        # Roof guard is glass and slim posts.
        s.model.beam(s.pt(0,top+1.08,-.2),s.pt(s.length,top+1.08,-.2),.05 if m.detail else .09,RAIL,4 if m.detail else 3)
        if m.detail:
            for i in range(9):
                s.box(.2+(s.length-.4)*i/8,top+.05,.07,.07,1.05,STEEL,-.2)
    # Stair bulkhead, screened equipment and the long outside stair.
    m.box(x+6.8,y-4,top,3.4,7.4,2.35,metal("6f7a7d"),top="b9beb9",bottom=False)
    m.box(x+2.6,y-5.4,top,3.8,4.4,1.25,metal("8a9495"),top="d0d2cb",bottom=False)
    if m.detail:
        for i in range(10):
            m.box(x+5.03,y-7.2+.72*i,top+.1,.08,.12,2.1,WOOD,bottom=False)
        for i in range(2):
            m.column(x+1.8+1.6*i,y-5.4,top+1.25,.55,.18,STEEL,8)
    steps = 14 if m.detail else 5
    for i in range(steps):
        t = (i+1)/steps
        m.box(x+9-15*(i+.5)/steps,y+d/2+.95,D-.03,15/steps,1.7,3.55*t,ZINC,top="a7a69e",bottom=False)
    m.box(x-7.7,y+d/2+.95,top-.3,3.4,1.7,.28,ZINC,top="a7a69e")
    # Terracotta roof tables below plain umbrellas.
    for i,(u,v) in enumerate(((-7,6),(-3.2,6),(.6,6),(4.4,6),(-7,1.4),(-3.2,1.4),(.6,1.4),(-7,-3.2),(-3.2,-3.2),(-7,-7))):
        table(m,x+u,y+v,top,pi/2,CLAY)
        if i in (0,2,5,7):
            umbrella(m,x+u,y+v,top,("5b9cc0","d9e0da")[i%2])
    for i in range(3):
        for j in range(3):
            table(m,65.5+3.6*i+.9*j,-9.5-3*j-.6*i,D,-.35,CLAY,2.4)
    for u,v in ((-7,3.8),(0,3.8),(-5,-5)):
        m.light(x+u,y+v,top+2.2,6.5,"ffc987",True)
    m.light(x-11,y-5,D+3,10,"ffc987",True)


def umbrella(m, x, y, z, tint):
    m.column(x,y,z,.05,2.5,STEEL,4,cap=False)
    m.column(x,y,z+2.15,1.55,.6,tint,8 if m.detail else 6,0)
    m.column(x,y,z+2.12,0,.03,tint,8 if m.detail else 6,1.55,cap=False)


def swing(m, x, y, turn):
    def at(u,v,z):
        return x+u*cos(turn)-v*sin(turn),y+u*sin(turn)+v*cos(turn),z
    for u in (-2.8,2.8):
        for v in (-1.2,1.2):
            m.beam(at(u,v,.3),at(u,0,3.2),.1,WOOD,4)
    m.beam(at(-2.9,0,3.2),at(2.9,0,3.2),.1,STEEL,4)
    if m.detail:
        for u in (-1.5,0,1.5):
            for s in (-.24,.24):
                m.beam(at(u+s,0,3.2),at(u+s,.25,.95),.025,STEEL,3)
            m.box(*at(u,.25,.9),.62,.3,.07,"2f3a40",turn)


def playgrounds(m):
    """Four play areas inside the surveyed loops on shore."""
    n = 20 if m.detail else 10
    def pad(x,y,rx,ry,tint,turn=0,z=.36):
        pts = [(x+rx*cos(a)*cos(turn)-ry*sin(a)*sin(turn),y+rx*cos(a)*sin(turn)+ry*sin(a)*cos(turn))
               for a in (2*pi*i/n for i in range(n))]
        m.prism(pts,.05,z,EDGE,cap=tint)
    with m.drape():
        # Sand village: plain timber playhouses set in one broad pit.
        x,y = SANDBOX
        pad(x,y,10.5,8.6,SAND)
        for u,v,a in ((-5,3,.3),(0,5,-.2),(5,2,.7),(-3,-4,1.1)):
            m.box(x+u,y+v,.36,2,1.7,1.5,WOOD,a,top=False,bottom=False)
            c,s = cos(a),sin(a)
            def at(p,q,z):
                return x+u+p*c-q*s,y+v+p*s+q*c,z
            for k in (-1,1):
                face = (at(-1.2,k*1.05,1.75),at(1.2,k*1.05,1.75),at(1.2,0,2.75),at(-1.2,0,2.75))
                m.quad(*(face if k<0 else face[::-1]),CLAY)
                end = (at(k*1,-.85,1.86),at(k*1,.85,1.86),at(k*1,0,2.66))
                m.tri(*(end if k>0 else end[::-1]),WOOD)
                if m.detail:
                    m.quad(*[(face:=at(p,-.88,z)) for p,z in ((-.35,.4),(.35,.4),(.35,1.5),(-.35,1.5))],"4e4338")
        # Slide mound with two long steel chutes.
        x,y = SLIDES
        pad(x,y,11,10,SAND)
        pad(x-6.6,y-3.4,3.2,4.2,SOFT,.3,.46)
        m.column(x,y+1,.36,6.6,2.6,BANK,12 if m.detail else 8,2.6,cap=LAWN)
        for a in (-2.2,-.75):
            c,s = cos(a),sin(a)
            p,q = (x+2.2*c,y+1+2.2*s,3.1),(x+8.8*c,y+1+8.8*s,.62)
            for k in (-.55,.55):
                m.beam((p[0]-k*s,p[1]+k*c,p[2]+.2),(q[0]-k*s,q[1]+k*c,q[2]+.2),.09,metal("cfd6d6"),4)
            m.quad((p[0]+.5*s,p[1]-.5*c,p[2]+.05),(q[0]+.5*s,q[1]-.5*c,q[2]+.05),
                   (q[0]-.5*s,q[1]+.5*c,q[2]+.05),(p[0]-.5*s,p[1]+.5*c,p[2]+.05),metal("b7c4c8"))
        for i in range(4):
            a = 1+pi/2*i
            m.beam((x+1.7*cos(a),y+1+1.7*sin(a),2.9),(x+1.7*cos(a),y+1+1.7*sin(a),5),.09,WOOD,4)
        m.column(x,y+1,4.95,2.3,1,CLAY,4,0,phase=.22)
        m.column(x,y+1,4.9,0,.05,CLAY,4,2.3,cap=False,phase=.22)
        # Water play: stones, shallow blue ground and small jets.
        x,y = SPLASH
        pad(x,y,7.2,6.2,SOFT)
        pad(x+.5,y-.6,3.6,2.8,water("7fbccd"),.4,.44)
        for i,(u,v,r) in enumerate(((-4.5,2.6,1.3),(-2.6,4.1,1),(3.9,3,1.2),(5,-1.5,1),(-4.8,-2.4,1.1),(0,-4.7,.9))):
            if m.detail or i<4:
                boulder(m,x+u,y+v,.3,r,r*.8,r*.9,i,"938d84","aaa49a")
        # Soft blue rounds with swings between the southern paths.
        for i,(x,y,r) in enumerate(SWINGS):
            pad(x,y,r,r*.86,SOFT,i)
            swing(m,x,y,.5*i-.6)
        for x,y in ((123,-31),(150,-39.5),(178,-40.6),(127,-53.5),(160,-65),(106,-60)):
            m.column(x,y,.2,.09,4.4,STEEL,5 if m.detail else 3,cap=False)
            m.column(x,y,4.55,.34,.2,lit("ffe3b0"),6 if m.detail else 4,cap=STEEL)
            m.light(x,y,4.5,11,"ffc987",True)


def build(m):
    structure(m)
    garden(m)
    courts(m)
    concession(m)
    playgrounds(m)
