"""Gansevoort Peninsula in Hudson River Park, on the former Pier 52 site.

Local axes follow the bulkhead. +X runs toward West Street, +Y upriver.
The shoreline, park edge and canopy outline come from NYC planimetrics. The
interior is an original simplified layout. The fire station on Pier 53, the
steel artwork in the river, boats, vehicles and all lettering are left out.
"""
from math import sin, cos, pi, tau
from random import Random
from art import (metal, leaf, pavers, setts, lit, warm, scale, edges,
                 convex_parts)

SITE = [(48.3,-88.9),(52,-78),(56,-65.3),(56.6,-61.3),(60.5,-60.8),(62.3,-52.9),
        (65.4,-41.3),(69,-29.8),(73.3,-18.5),(75.7,-9.6),(76.9,-.4),(78.4,7.9),
        (82.5,16.3),(88.7,28.9),(95.8,40.9),(101.6,49.6),(104.6,57.1),(100,68),
        (96,77.7),(92.4,80.5),(-12.3,80.2),(-25.4,77.4),(-35.3,77.4),(-43.8,78.4),
        (-49.7,75.7),(-52.3,73.8),(-52.2,26.6),(-52.4,-11.2),(-52.8,-44.1),
        (-54.4,-61.3),(-53.7,-85.7),(-51.8,-88.5),(-47.3,-91.1),(-43.4,-92.2),
        (-6.1,-91),(17.7,-91.9),(32.3,-91.2)]
CANOPY = [(55.1,48.6),(54.1,33.3),(53.9,6.3),(57.4,5.3),(60.9,4.1),(66.4,2),
          (61.8,.4),(58.6,-1.4),(56.1,-3.8),(56.3,-7.6),(55.9,-16.8),(60.2,-16.9),
          (65.2,-15.7),(66.3,-15.3),(70.7,.6),(73.4,28.2),(66.3,31.3),(60.3,33),
          (64.8,35.1),(68.3,37.4),(69.4,38.9),(69.7,52.2),(65.3,52.7),(60.6,51.7)]

PLACE = dict(name="Gansevoort Peninsula", group="park", at=[-74.0109,40.7400],
             angle=-3.5, anchor=[6,-6,8], area=SITE, detail=96,
             view=[14,-6,2,17.45,54,38], replace=[CANOPY], clear=[SITE],
             roadCut=convex_parts(SITE))

GRANITE = "aaa69c"
PAVING = pavers("d3cec3")
PATH = pavers("dccaa8")
WALK = setts("83868a")
TIMBER = "c6a77b"
CONCRETE = "b3b6b5"
STEEL = metal("7f898d")
DARK = metal("4a5256")
PLANTS = leaf("7f9b55")
RUSSET = leaf("a69a5c")
# Plain greens stay dark at night. turf() is a floodlit stadium material.
FIELD = "4c8f53"
LAWN = leaf("8cba5c")
WHITE = "f3f4ee"
ORANGE = "e87c35"
BLUE = "4aa9d8"


def slab(m, x0, y0, x1, y1, z, paint, side=None):
    m.box((x0+x1)/2,(y0+y1)/2,.12,x1-x0,y1-y0,z-.12,side or paint,top=paint,bottom=False)


def line(m, a, b, z=.45, w=.2, paint=WHITE):
    dx,dy = b[0]-a[0],b[1]-a[1]
    n = (dx*dx+dy*dy)**.5
    x,y = -dy/n*w/2,dx/n*w/2
    m.quad((a[0]-x,a[1]-y,z),(b[0]-x,b[1]-y,z),(b[0]+x,b[1]+y,z),(a[0]+x,a[1]+y,z),paint)


def arc(m, x, y, r, a, b, n, z=.45, w=.2):
    p = [(x+r*cos(a+(b-a)*i/n),y+r*sin(a+(b-a)*i/n)) for i in range(n+1)]
    for u,v in zip(p,p[1:]):
        line(m,u,v,z,w)


def bed(m, x0, y0, x1, y1, paint=PLANTS, z=.5):
    slab(m,x0,y0,x1,y1,z,paint,"8b7a62")


def ground(m):
    m.prism(SITE,-1,.22,GRANITE,PAVING)
    slab(m,-52,-50,-45.6,49,.32,WALK)                 # old 13th Avenue line
    bed(m,-45.4,-25.5,-42.8,41)
    slab(m,-45.4,-33,56,-26.4,.32,PATH)
    slab(m,-42.6,41.4,53,46,.32,PATH)
    slab(m,-49.8,50,-21,73.6,.32,pavers("dedad0"))
    # Timber boardwalk, south landing and the picnic terrace beside the lawn.
    slab(m,-53,-62.8,38,-58.4,.44,TIMBER)
    slab(m,-53,-58.4,-9,-52.6,.44,TIMBER)
    slab(m,-53,-86,-46,-62.8,.44,TIMBER)
    slab(m,-45.4,-50.8,-37.8,-33.6,.34,WALK)
    if m.detail:
        for i in range(30):
            x = -51+3*i
            line(m,(x,-62.7),(x,-58.5 if x>-9 else -52.7),.48,.08,"9d8259")
        for i in range(9):
            line(m,(-52.9,-84.5+2.5*i),(-46.1,-84.5+2.5*i),.48,.08,"9d8259")
        for i in range(8):
            line(m,(-49,52+2.8*i),(-22,52+2.8*i),.36,.16,"aaa9a4")
    # Gentle lawn knoll with a flatter crown.
    lawn = [(-36,-51.8),(-8,-51.8),(-8,-57.6),(21,-57.6),(21,-34),(-36,-34)]
    m.prism(lawn,.2,1.55,LAWN,roof=scale(lawn,.62,-5,-42))


def field(m):
    slab(m,-42.4,-26,53,41,.39,FIELD)
    # Youth football pitch.
    x0,x1,y0,y1 = -39,49,-19,34
    c = (y0+y1)/2
    for a,b in edges([(x0,y0),(x1,y0),(x1,y1),(x0,y1)]):
        line(m,a,b)
    line(m,((x0+x1)/2,y0),((x0+x1)/2,y1))
    arc(m,(x0+x1)/2,c,8,0,tau,24 if m.detail else 10)
    for x,s in ((x0,1),(x1,-1)):
        for d,h in ((14.5,17),(5,8)) if m.detail else ((14.5,17),):
            line(m,(x,c-h),(x+s*d,c-h)); line(m,(x+s*d,c-h),(x+s*d,c+h)); line(m,(x+s*d,c+h),(x,c+h))
    # The diamond shares the southeast corner.
    hx,hy = 48,-21.5
    line(m,(hx,hy),(hx-59,hy)); line(m,(hx,hy),(hx,hy+59))
    arc(m,hx,hy,59,pi/2,pi,22 if m.detail else 10)
    if m.detail:
        line(m,(hx-18.3,hy),(hx-18.3,hy+18.3)); line(m,(hx-18.3,hy+18.3),(hx,hy+18.3))
        arc(m,hx-9.2,hy+9.2,2.4,0,tau,12)
        for x,s in ((x0,-1),(x1,1)):
            for y in (c-2.7,c+2.7):
                m.beam((x,y,.4),(x,y,2.6),.09,WHITE,4)
                m.beam((x,y,2.6),(x+s*1.6,y,.4),.06,WHITE,3)
            m.beam((x,c-2.7,2.6),(x,c+2.7,2.6),.09,WHITE,4)
    # Boundary netting, light enough to keep the turf visible.
    ring = [(-42.5,-26.2),(53.2,-26.2),(53.2,41.2),(-42.5,41.2)]
    for (ax,ay),(bx,by) in edges(ring):
        n = 10 if ay==by else 7
        for i in range(n):
            if m.detail or i%3==0:
                m.beam((ax+(bx-ax)*i/n,ay+(by-ay)*i/n,.3),
                       (ax+(bx-ax)*i/n,ay+(by-ay)*i/n,4.6),.09,DARK,4)
        for z in (4.5,1.4) if m.detail else (4.5,):
            m.beam((ax,ay,z),(bx,by,z),.05,STEEL,3)
    # Angled backstop frame.
    for i in range(5):
        x,y = 43+2.4*i,-25.6+2.6*i
        m.beam((x,y,.3),(x,y,6.2),.15,STEEL,4)
        m.beam((x,y,6.2),(x-3,y+2.8,7.2),.12,STEEL,4)
    m.beam((43,-25.6,6.2),(52.6,-15.2,6.2),.12,STEEL,4)
    m.beam((40,-22.8,7.2),(49.6,-12.4,7.2),.1,STEEL,4)
    # Blue team shelters.
    for x,y,s in ((-17,-27.4,-1),(22,-27.4,-1),(-11,42.4,1),(28,42.4,1)):
        m.box(x,y+s*.5,.3,5.6,.12,2.1,BLUE)
        m.box(x,y,2.4,5.8,1.5,.14,BLUE)
    # Four sports light masts are the tallest elements at both scales.
    for x,y,s in ((-24,-28.6,1),(34,-28.6,1),(-24,43.8,-1),(36,43.8,-1)):
        m.column(x,y,.3,.24,20.2,STEEL,6,.14)
        for z in (19,20.3):
            m.box(x,y+s*.2,z,3.4,.14,.14,DARK)
            for i in (-1,0,1):
                m.box(x+i*1.2,y+s*.35,z+.06,.72,.4,.44,lit("fff3d6"),top=DARK)
        m.light(x,y+s*11,4,19,"d9dfcf")


def pavilion(m):
    # Three sloping concrete rooms below one thin perforated canopy.
    rooms = [([(57.5,37),(66.6,39.4),(67.2,49.8),(62.6,49.8),(57.5,47.4)],lambda y:4.25-(y-37)*.075),
             ([(56.5,8.4),(66.6,4.8),(70.6,27),(56.9,30.6)],lambda y:4.25-(y-4.8)*.04),
             ([(58,-14.8),(64.7,-13.4),(67,-1.6),(58.8,-4.4)],lambda y:3.35+(y+14.8)*.068)]
    for k,(ring,top) in enumerate(rooms):
        roof = [(*p,top(p[1])) for p in ring]
        for i,(a,b) in enumerate(edges(ring)):
            j = (i+1)%len(ring)
            m.quad((*a,.2),(*b,.2),roof[j],roof[i],CONCRETE)
            wall = m.wall(a,b)
            low = min(roof[i][2],roof[j][2])
            if m.detail:
                for z in (.95,1.65,2.35,3.05):
                    if z<low-.1:
                        m.beam(wall.pt(0,z,.03),wall.pt(wall.length,z,.03),.055,"878d8e",3)
            # Scattered backlit perforations, not continuous glowing bands.
            n = int(wall.length/1.5)
            for q in range(n):
                for r in range(3):
                    if (q*7+r*5+i*3+k)%9==0:
                        wall.panel((q+.5)*wall.length/n,1.08+.7*r,.8,.32,warm("b9925f"),.05)
        for i in range(1,len(roof)-1):
            m.tri(roof[0],roof[i],roof[i+1],PLANTS)
    for a,b,at in (((56.5,8.4),(66.6,4.8),(2.2,5,8.2)),((67,-1.6),(58.8,-4.4),(2,5.4)),
                   ((56.9,30.6),(56.5,8.4),(6,)),((57.5,37),(66.6,39.4),(3,6.4))):
        wall = m.wall(a,b)
        for s in at:
            wall.panel(s,.25,1.25,2.45,ORANGE,.07)
    holes = [[(60.8,40.6),(66.8,40.6),(67.2,48.6),(62.4,49)],
             [(59.4,9.6),(67.4,8),(69.4,26),(59.8,28)],
             [(60,-12.8),(63.8,-12),(66,-4.4),(60.8,-5.4)]]
    m.sides(CANOPY,4.72,CANOPY,5.18,"c5c9c7")
    m.cap(CANOPY,5.18,"d9dbd6",[h[::-1] for h in holes])
    for h in holes:
        m.sides(h[::-1],4.72,h[::-1],5.18,"cfd2d0")
    start = len(m.faces)
    m.cap(CANOPY,4.72,"c3c6c4",[h[::-1] for h in holes])
    m.faces[start:] = [(a,c,b,s) for a,b,c,s in m.faces[start:]]
    for x,y in ((55.6,46),(55.2,35),(55,27),(55,17),(55.2,9),(69,46),(71.6,24),
                (69.4,6),(57.2,-6),(57,-15.6),(67.6,-7),(65.4,34),(62,3)):
        if m.detail or y in (46,17,-6,24):
            m.column(x,y,.22,.15,4.5,"e4e7e6",6,cap=False)
    for x,y in ((61,34.4),(60,1.6),(68,3.2)):
        m.light(x,y,1.2,3.2,"ffb566")


def beach(m):
    # Sand falls toward protective granite. No access into the river is implied.
    a,b,c,d = (-45.8,-83),(30,-83),(30,-63),(-45.8,-63)
    m.quad((*a,.3),(*b,.3),(*c,.62),(*d,.62),"ecd9a8")
    slab(m,-14,-63.6,30,-62.9,.98,CONCRETE)
    bed(m,31,-80,46.5,-65,RUSSET)
    shore = [(-45.8,-91.3),(-43.4,-92),(-6.1,-90.8),(17.7,-91.7),(32.3,-91),(48,-88.7),
             (49.8,-83.1),(-45.8,-83.1)]
    m.prism(shore,.12,.34,"8f8c84")
    rng = Random(52)
    for i in range(19):
        for row,y in enumerate((-84.3,-87.4)):
            if m.detail or i%2==row:
                x = -43.6+4.85*i+rng.uniform(-.4,.4)
                m.box(x,y+rng.uniform(-.3,.3),.2,rng.uniform(3,4.4),1.5,rng.uniform(.45,.9),
                      ("b5aea2","a29e95","c1b8a8")[i%3],rng.uniform(-.08,.08),bottom=False)
    if m.detail:
        for i in range(64):
            x = -45+91*i/63
            r = rng.uniform(.45,.95)
            m.column(x,-89.6+rng.uniform(-.7,.7),.2,r,rng.uniform(.4,.95),
                     ("99958c","aaa398","858680")[i%3],5,r*.6,phase=rng.random()*6)
    for i in range(9):
        x,y = -38+8*i,(-70.5,-77,-73.5)[i%3]
        m.column(x,y,.35,.055,2.7,WHITE,4,cap=False)
        m.column(x,y,2.6,1.75,.75,BLUE,8 if m.detail else 6,0)
        if m.detail:
            for s in (-1,1):
                m.box(x+s*1.3,y-1.3,.42,.75,.8,.35,"4e92b4",.2*s)
                m.box(x+s*1.3,y-.95,.75,.75,.13,.65,"4e92b4",.2*s)
    # Loungers look west from the timber landing.
    for i in range(9):
        y = -84+2.35*i
        if m.detail:
            m.box(-51,y,.44,1.7,.72,.38,DARK)
            m.beam((-50.2,y,.8),(-49.6,y,1.35),.3,DARK,4)


def north(m):
    # Fitness court, enclosed dog run and planted edge.
    slab(m,-18,47.4,-5,59,.35,"c98d5f")
    slab(m,-3,50,51.5,58.8,.35,"e2d6bc")
    bed(m,-3,46.4,51.5,49.6)
    bed(m,-20.6,59.4,51.5,61.6,RUSSET)
    m.box(-14.4,50.2,.3,3,2.4,2.5,"c2c8c8",top="e1e4e2")
    dogs = [(-3,50),(51.5,50),(51.5,58.8),(-3,58.8)]
    for z in (.85,1.45) if m.detail else (1.45,):
        m.edge(dogs,z,.045,DARK,3)
    if m.detail:
        for x in (-10.6,-7.4):
            for y in (50,53,56):
                m.beam((x,y,.3),(x,y,2.7),.07,STEEL,4)
            m.beam((x,50,2.7),(x,56,2.7),.06,STEEL,4)
        for x in range(0,52,6):
            m.beam((x,50,.3),(x,50,1.45),.05,DARK,3)
            m.beam((x,58.8,.3),(x,58.8,1.45),.05,DARK,3)
        for x in (6,18,31,43):
            m.box(x,57.4,.35,3.2,.6,.45,TIMBER)
    # Salt marsh and wave-breaking stone sill along the upriver edge.
    m.quad((-18,73.6,.33),(91.8,73.6,.33),(91.8,79.8,.27),(-13,79.8,.27),leaf("9fa65c"))
    for i in range(5):
        slab(m,-14+21*i,70.8,-4+21*i,74.8,.6,CONCRETE)
        if m.detail:
            slab(m,-13+21*i,71.4,-5+21*i,72.2,1.02,TIMBER)
    rng = Random(8)
    for i in range(26):
        x = -11+4.03*i
        m.box(x,79.7,.05,3.8 if not m.detail else 3.1,1,.6+.25*rng.random(),
              ("99958c","aaa398")[i%2],rng.uniform(-.1,.1),bottom=False)
    if m.detail:
        for i in range(70):
            m.column(-14+103*rng.random(),76+2.8*rng.random(),.28,.5,.65+.5*rng.random(),
                     leaf(("7f9550","b0ac61","8ea253")[i%3]),4,0)
    # Dark diagonal approach across the northeast garden.
    line(m,(66,69.4),(91,57.6),.42,4,WALK)
    garden = [(72,33.6),(84,33.6),(92.5,48),(90,53),(73.4,60)]
    m.prism(garden,.12,.5,"8b7a62",RUSSET)
    slab(m,76,42,83,48,.62,PAVING)
    m.prism([(73.8,-5),(75.4,-4),(77.6,10),(82,19.4),(77.6,24),(75.2,24)],.12,.5,"8b7a62",PLANTS)


def planting(m):
    # Pine grove at the south entrance, crossed by narrow walks.
    beds = [(24,-42,38,-34.8),(41,-42,59,-34.8),(24,-51,36,-44.6),(39,-51,57.5,-44.6),
            (40.5,-62,54.5,-53.6)]
    for a,b,c,d in beds:
        bed(m,a,b,c,d,RUSSET)
    rng = Random(24)
    for a,b,c,d in beds:
        n = round((c-a)/3.6)
        for i in range(n):
            y = b+(d-b)*(.28 if i%2 else .74)
            m.tree(a+(i+.5)*(c-a)/n,y,.5,rng.uniform(4.6,7.4),"pine" if i%4 else "oak")
    for i in range(9):                                 # old avenue planetrees
        m.tree(-44.1,-22+7.5*i,.5,5.4+(i*7%5)*.35,"platanus")
    for i in range(7):
        m.tree(1+7.8*i,48,.5,4.6+(i*3%4)*.45,"honeylocust")
        m.tree(-18+10.6*i,60.5,.5,4.2+(i*5%4)*.5,"oak")
    for x,y in ((-39.5,-32.4),(-39,-52),(-30,-50.7),(17,-55.8),(18.4,-36.4),(34,-68),
                (42,-68),(38,-76),(44,-75)):
        m.tree(x,y,.45,rng.uniform(4.2,6.3),"honeylocust")
    # Young trees between the pavilion and greenway.
    for x,y in ((62.5,-37),(66.6,-26),(70.4,-15.4),(75.2,1),(76.6,12),(78.8,20),
                (76,37),(83.6,38),(88.4,47),(75.2,54),(84,53)):
        m.tree(x,y,.45,rng.uniform(4.8,6.8),"ginkgo" if y>-20 else "oak")
    if m.detail:
        # Low clumps soften the beds without copying individual plants.
        for a,b,c,d in beds+[(31,-80,46.5,-65),(-3,46.4,51.5,49.6),(73.5,36,88,48)]:
            for _ in range(int((c-a)*(d-b)/13)):
                x,y = rng.uniform(a+.7,c-.7),rng.uniform(b+.7,d-.7)
                m.column(x,y,.48,.62,rng.uniform(.45,.9),
                         leaf(("91a65b","b19354","6f8e4d")[_%3]),5,.25)


def furniture(m):
    # Railing at the west bulkhead and picnic tables facing the river.
    for z in (1.3,.8) if m.detail else (1.3,):
        m.rail([(-51.9,48,z),(-52.1,-12,z),(-52.4,-44,z),(-53.5,-61,z),(-53,-85,z)],.05,STEEL,3)
    if m.detail:
        for i in range(31):
            m.beam((-51.9-.016*i,48-3*i,.3),(-51.9-.016*i,48-3*i,1.3),.05,STEEL,3)
        for i in range(8):
            x,y = -43.4+3.8*(i%2),-48.6+4.3*(i//2)
            m.box(x,y,1.02,1.9,.85,.1,TIMBER)
            m.box(x,y,.34,.3,.6,.68,DARK,top=False)
            for s in (-1,1):
                m.box(x,y+s*.95,.34,1.9,.38,.46,TIMBER)
        for i in range(8):
            m.box(-32+6.8*i,-32.4,.32,4.6,.7,.46,TIMBER)
            m.box(-48,-22+8.6*i,.32,.7,3,.46,TIMBER)
    lamps = [(-46.6,-44+15*i) for i in range(7)]+[(-14+19*i,68.8) for i in range(6)]
    lamps += [(-30,-57.4),(-6,-58.8),(22,-58.8),(39,-43.2),(60,-43.2),(66,-20),(72.6,-10),(80,30)]
    for x,y in lamps:
        m.column(x,y,.3,.075,4.1,DARK,4,cap=False)
        m.column(x,y,4.4,.2,.16,lit("ffe0aa"),6,cap=DARK)
        m.light(x,y,4.3,7,"ffc981",True)


def build(m):
    with m.drape():
        for part in (ground,field,pavilion,beach,north,planting,furniture):
            part(m)
