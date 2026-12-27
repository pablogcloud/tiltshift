"""Pier 7, Brooklyn Marine Terminal. A blue corrugated cargo shed under three
long gables, with a taller glazed headhouse facing Atlantic Avenue.

Local x runs along the pier toward the street and y toward Brooklyn Bridge Park
Pier 6. Heights are above the yard. DECK is the pier surface and shed floor.
"""
from math import hypot
from art import ceramic, glass, pavers, room_window, standing_seam, warm

PLACE = dict(name="Pier 7", at=[-74.0022, 40.6914], angle=-19.959, group="building", order=84,
             detail=70, anchor=[126,6.5,18.5], view=[34,2,3,17.35,58,322],
             replace=[[(-216,-31.5),(136,-31.5),(136,53),(-216,53)]],
             pierCut=[[(-221,-40.2),(-2.3,-40.2),(-2.3,53.4),(-221,53.4)]])

DECK = .9
WEST, SEAM, EAST = -213.8, -2.45, 129.3       # shed ends and the shoreline joint
VALLEYS = (-30.3, -5.7, 18.9, 43.6)
RIDGES = (-18, 6.5, 31.2)
EAVE, VALLEY, RIDGE = DECK+7.4, DECK+7.6, DECK+11.58
NOTCH = (-29.5, -18.5, -23.5)                 # open bay for the condensers
LEAN = (19, 116.3, 51.2, DECK+4.8)            # truck dock lean-to
HEAD = (115.8, 134.8, -6.2, 19.2)
HEAD_EAVE, HEAD_RIDGE = DECK+12.05, DECK+16.28

SIDING = standing_seam("b0cedb")
TRIM = "6699b3"
DOOR = "527c94"
SLAT = "6f98ad"
BASE = "7f888d"
ROOF = "c3c4c0"                # newer sheeting over the water
OLD = "aeaca5"                 # weathered half with skylights
SKYLIGHT = "7f817b"
WHITE = "eef1f0"
VENT = "8b8d8b"
SHADE = "57595a"
APRON = (pavers("b5a797"), pavers("ab9883"), pavers("b09f8f"))
CONCRETE = "b9b3a8"
TIMBER = "6b5d50"
UNDER = "35393a"
YELLOW = "efc12f"
SCREEN = "b8a273"
PANE = "506c7c"


def rect_x(m, x, y0, y1, z0, z1, tint, out=1):
    """Upright face across the pier, looking toward the street or the river."""
    if out < 0:
        y0, y1 = y1, y0
    m.quad((x,y0,z0),(x,y1,z0),(x,y1,z1),(x,y0,z1),tint)


def gable(m, x, y0, ridge, y1, base, z0, top, z1, tint, out=1):
    rect_x(m,x,y0,y1,base,min(z0,z1),tint,out)
    low = min(z0,z1)
    pts = [(x,y0,low),(x,y1,low),(x,y1,z1),(x,ridge,top),(x,y0,z0)]
    pts = [p for i,p in enumerate(pts) if i < 2 or p[2] > low+.01]
    if out < 0:
        pts.reverse()
    for a,b in zip(pts[1:],pts[2:]):
        m.tri(pts[0],a,b,tint)


def rake(m, x, y0, ridge, y1, z0, top, z1, depth, proud, tint, out=1):
    """Deep painted board under both roof edges of a gable."""
    f = x+out*proud
    for (ya,za),(yb,zb) in (((y0,z0),(ridge,top)),((ridge,top),(y1,z1))):
        face = [(f,ya,za-depth),(f,yb,zb-depth),(f,yb,zb),(f,ya,za)]
        soffit = [(x,ya,za-depth),(x,yb,zb-depth),(f,yb,zb-depth),(f,ya,za-depth)]
        lid = [(f,ya,za),(f,yb,zb),(x,yb,zb),(x,ya,za)]
        for q in (face,soffit,lid):
            m.quad(*(q if out > 0 else q[::-1]),tint)


def slope(m, x0, x1, ya, za, yb, zb, tint):
    """Roof plane with y rising from ya to yb."""
    m.quad((x0,ya,za),(x1,ya,za),(x1,yb,zb),(x0,yb,zb),tint)


def roll_door(m, w, s, z, width, h, slats=5):
    w.panel(s,z,width+.34,h+.2,TRIM,.06)
    w.panel(s,z,width,h,DOOR,.1)
    if m.detail:
        for i in range(slats):
            w.panel(s,z+h*(i+.5)/slats,width,.07,SLAT,.13)


def roofs(m):
    a,b,n = NOTCH
    for i,ridge in enumerate(RIDGES):
        south, north = VALLEYS[i], VALLEYS[i+1]
        zs, zn = EAVE if i == 0 else VALLEY, EAVE if i == 2 else VALLEY
        for x0,x1,tint in ((WEST-.3,SEAM,ROOF),(SEAM,EAST+.1,OLD)):
            if i == 0 and x0 < a:
                cut = zs+(RIDGE-zs)*(n-south)/(ridge-south)
                slope(m,x0,a,south,zs,ridge,RIDGE,tint)
                slope(m,a,b,n,cut,ridge,RIDGE,tint)
                slope(m,b,x1,south,zs,ridge,RIDGE,tint)
            else:
                slope(m,x0,x1,south,zs,ridge,RIDGE,tint)
            slope(m,x0,x1,ridge,RIDGE,north,zn,tint)
        if m.detail:
            # One row of translucent sheets on each slope of the landward half.
            for ya,za,yb,zb in ((south,zs,ridge,RIDGE),(ridge,RIDGE,north,zn)):
                t0,t1 = (.52,.64) if ya == south else (.36,.48)
                for j in range(24):
                    x = 1.5+5.3*j
                    if i == 1 and x > HEAD[0]-3:
                        continue
                    p,q = ya+(yb-ya)*t0, ya+(yb-ya)*t1
                    u,v = za+(zb-za)*t0+.07, za+(zb-za)*t1+.07
                    slope(m,x,x+2.6,p,u,q,v,SKYLIGHT)
    x0,x1,y,z = LEAN
    slope(m,x0-.2,x1+.2,VALLEYS[3],EAVE,y+.2,z,OLD)
    if m.detail:
        # Raised joint where the pier half meets the land half.
        for i,ridge in enumerate(RIDGES):
            lo = [EAVE if i == 0 else VALLEY, EAVE if i == 2 else VALLEY]
            m.beam((SEAM,VALLEYS[i],lo[0]),(SEAM,ridge,RIDGE),.16,WHITE,4)
            m.beam((SEAM,ridge,RIDGE),(SEAM,VALLEYS[i+1],lo[1]),.16,WHITE,4)


def roof_plant(m):
    # Square ventilators stand every 24.4 m on the middle ridge.
    for x in (-194.4,-170,-145.5,-121.5,-96.8,-72.5,-48.3,-23.8,.6,25,49.3,73.8,98.1):
        m.box(x,RIDGES[1],RIDGE-.6,1.9,1.9,1.45,SHADE,top=False,bottom=False)
        m.box(x,RIDGES[1],RIDGE+.85,2.4,2.4,.4,VENT,bottom=m.detail)
    for x,y,z in ((103.4,-25.6,9.1),(74.7,-17,11.4),(100.6,-10.3,9.2),(98.2,-3,8.5),
                  (98,15.4,8.7),(110.4,13.8,9.2),(86.2,29.3,11.2),(110.4,29.3,11.2)):
        if m.detail:
            m.column(x,y,DECK+z-.6,.4,1.4,VENT,8,cap=False)
            m.dome(x,y,DECK+z+.7,.68,.62,VENT,8,3)
        else:
            m.box(x,y,DECK+z-.6,1,1,1.9,VENT,bottom=False)
    for x,y,z in ((109.4,-15,10.4),(106.4,13.9,9.2)):
        m.box(x,y,DECK+z-.5,2,1.8,1.7,"b9bcba",bottom=False)
    # Condensers on a steel platform in the open bay of the south slope.
    a,b,n = NOTCH
    m.box(-25.3,-26,DECK+5,7.6,4.2,.25,VENT)
    m.box(-25.3,-26,DECK+5.25,7.2,3.7,1.35,"a9adac",bottom=False)
    if m.detail:
        for i in range(4):
            for y in (-26.95,-25.05):
                m.column(-28+1.8*i,y,DECK+6.6,.68,.14,SHADE,8)
        for x in (-28.8,-21.8):
            for y in (-27.8,-24.2):
                m.box(x,y,DECK,.22,.22,5,VENT,top=False,bottom=False)


def shed(m):
    a,b,n = NOTCH
    y0, y3 = VALLEYS[0], VALLEYS[3]
    # Long south side, broken by the open equipment bay.
    for p,q in ((WEST,a),(b,EAST)):
        w = m.wall((p,y0),(q,y0))
        w.panel(w.length/2,0,w.length,EAVE,SIDING,0)
        w.panel(w.length/2,DECK,w.length,1.15,BASE,.03)
        w.panel(w.length/2,EAVE-.28,w.length,.3,TRIM,.12)
    cut = EAVE+(RIDGE-EAVE)*(n-y0)/(RIDGES[0]-y0)
    w = m.wall((a,n),(b,n))
    w.panel(w.length/2,DECK,w.length,cut-DECK,SIDING,0)
    m.quad((a,y0,DECK),(a,n,DECK),(a,n,cut),(a,y0,EAVE),SIDING)
    m.quad((b,n,DECK),(b,y0,DECK),(b,y0,EAVE),(b,n,cut),SIDING)
    # North side over the water, then past the lean-to.
    for p,q in ((LEAN[0],WEST),(EAST,LEAN[1])):
        w = m.wall((p,y3),(q,y3))
        w.panel(w.length/2,0,w.length,EAVE,SIDING,0)
        w.panel(w.length/2,DECK,w.length,1.15,BASE,.03)
        w.panel(w.length/2,EAVE-.28,w.length,.3,TRIM,.12)
    # Cargo doors come in pairs, one pair every second 6.1 m bay.
    south, north = m.wall((WEST,y0),(EAST,y0)), m.wall((LEAN[0],y3),(WEST,y3))
    for w,n_pairs,first in ((south,28,6.6),(north,19,7)):
        for i in range(n_pairs):
            s = first+12.2*i
            x = w.xy(s)[0]
            if w is south and a-4.2 < x < b+4.2 or w is north and x > 10:
                continue
            for d in (-2,2):
                roll_door(m,w,s+d,DECK,3.5,5.3)
    # Truck docks under the lean-to.
    x0,x1,y,z = LEAN
    w = m.wall((x1,y),(x0,y))
    w.panel(w.length/2,0,w.length,z,SIDING,0)
    w.panel(w.length/2,.02,w.length,1.0,BASE,.03)
    for i in range(20):
        roll_door(m,w,3.2+4.77*i,1.1,2.9,3,3)
    for x,out in ((x0,-1),(x1,1)):
        p = [(x,y3,0),(x,y,0),(x,y,z),(x,y3,EAVE)]
        m.quad(*(p if out > 0 else p[::-1]),SIDING)
    # Small annex in the corner beside the yard.
    m.prism([(14,y3),(19,y3),(19,47.7),(14,47.7)],0,DECK+3.3,SIDING,cap=OLD)
    # River end. Three plain gables.
    for i,ridge in enumerate(RIDGES):
        s,e = VALLEYS[i],VALLEYS[i+1]
        zs,ze = EAVE if i == 0 else VALLEY, EAVE if i == 2 else VALLEY
        gable(m,WEST,s,ridge,e,DECK,zs,RIDGE,ze,SIDING,-1)
        rake(m,WEST,s,ridge,e,zs,RIDGE,ze,.7,.3,TRIM,-1)
        w = m.wall((WEST,e),(WEST,s))
        w.panel(w.length/2,DECK,w.length,1.15,BASE,.03)
        for d in (-2,2):
            roll_door(m,w,w.length/2+d,DECK,3.5,5.3)


def wings(m):
    """Street gables on either side of the headhouse."""
    for i in (0,2):
        s,e,ridge = VALLEYS[i],VALLEYS[i+1],RIDGES[i]
        zs,ze = EAVE if i == 0 else VALLEY, EAVE if i == 2 else VALLEY
        gable(m,EAST,s,ridge,e,0,zs,RIDGE,ze,SIDING)
        rake(m,EAST,s,ridge,e,zs,RIDGE,ze,1.15,.75,TRIM)
        m.box(EAST+.6,(s+e)/2,5.1,1.2,e-s,.75,TRIM)
        w = m.wall((EAST,s),(EAST,e))
        w.panel(w.length/2,.02,w.length,5.3,BASE,.03)
        for j in range(4):
            roll_door(m,w,3.4+5.95*j,.1,4.7,4.5,6)
        if m.detail:
            w.panel(ridge-s,RIDGE-3.1,1.5,1.2,SHADE,.05)


def headhouse(m):
    x0,x1,s,e = HEAD
    mid = RIDGES[1]
    front = x1-1.5
    slope(m,x0-.15,x1+.1,s,HEAD_EAVE,mid,HEAD_RIDGE,ROOF)
    slope(m,x0-.15,x1+.1,mid,HEAD_RIDGE,e,HEAD_EAVE,ROOF)
    gable(m,x0,s,mid,e,VALLEY-.2,HEAD_EAVE,HEAD_RIDGE,HEAD_EAVE,SIDING,-1)
    gable(m,front,s,mid,e,0,HEAD_EAVE,HEAD_RIDGE,HEAD_EAVE,SIDING)
    rake(m,front,s,mid,e,HEAD_EAVE,HEAD_RIDGE,HEAD_EAVE,1.25,1.5,TRIM)
    for a,b in (((x0,s),(front,s)),((front,e),(x0,e))):
        w = m.wall(a,b)
        w.panel(w.length/2,0,w.length,HEAD_EAVE,SIDING,0)
        w.panel(w.length/2,HEAD_EAVE-.3,w.length,.3,TRIM,.08)
        flip = a[0] > b[0]
        for j in range(4):
            p = 2.6+3.6*j
            if j < 2:
                q = w.length-p if not flip else p
                w.panel(q,9.8,1.25,1.4,WHITE,.05)
                w.panel(q,9.9,1.05,1.2,room_window(PANE,*w.pt(q,9.9)),.08)
        if m.detail:
            w.panel(w.length/2,HEAD_EAVE-1.1,4.2,.55,SHADE,.05)
    # Leaning blades that carry the roof edge down to the ground.
    for y,k in ((s,1),(e,-1)):
        low,high = y+k*.75, y+k*1.9
        f = x1
        face = [(f,y,0),(f,low,0),(f,high,HEAD_EAVE),(f,y,HEAD_EAVE)]
        inner = [(front,low,0),(front,high,HEAD_EAVE),(f,high,HEAD_EAVE),(f,low,0)]
        outer = [(front,y,0),(f,y,0),(f,y,HEAD_EAVE),(front,y,HEAD_EAVE)]
        for q in (face,inner,outer):
            m.quad(*(q if k > 0 else q[::-1]),TRIM)
    w = m.wall((front,s),(front,e))
    c = mid-s
    top = 10.1
    # Two glazed bays, three storeys each, with the same lit rooms at any distance.
    for centre in (c-7.6,c+7.6):
        w.panel(centre,.1,8.2,top,ceramic("9cc3d6"),.04)
        for floor,(z,h) in enumerate(((.35,2.85),(4.15,2.3),(7.3,2.6))):
            for j in range(4):
                q = centre+(j-1.5)*2.02
                w.panel(q,z,1.84,h,room_window(PANE,*w.pt(q,z)),.09)
        if m.detail:
            for j in range(5):
                w.box(centre+(j-2)*2.02,.1,.12,.16,top,WHITE,.1)
            for z in (3.4,6.65,7.2):
                w.panel(centre,z,8.1,.1,WHITE,.12)
    for q in (c-3.35,c+3.35):
        w.box(q,.1,.55,.5,top+.4,TRIM,.2)
    # Pierced block screen over the entrance. The sign panel is blank.
    z0,z1,half = 4.3,10.6,3
    w.panel(c,z0,2*half,z1-z0,"6b6250" if m.detail else "8f8060",.12)
    if m.detail:
        for j in range(10):
            w.panel(c-half+2*half*j/9,z0,.2,z1-z0,SCREEN,.3)
        for j in range(10):
            w.panel(c,z0+(z1-z0-.18)*j/9,2*half+.2,.18,SCREEN,.33)
        for i in range(9):
            for j in range(9):
                if (i+j)%2 == 0:
                    w.panel(c-half+2*half*(i+.5)/9,z0+(z1-z0)*(j+.5)/9-.13,.3,.3,SCREEN,.28)
    w.panel(c,6.9,2.1,1.15,"8fc3ad",.4)
    # Folded entrance canopy and doors.
    w.panel(c,.1,5.6,3,glass("3e5360"),.06)
    w.panel(c,.12,2.2,2.5,warm("b59a72"),.1)
    a,b = front,HEAD[1]+1.7
    for ya,za,yb,zb in ((mid-4.6,DECK+2.75,mid,DECK+3.7),(mid,DECK+3.7,mid+4.6,DECK+2.75)):
        slope(m,a,b,ya,za,yb,zb,WHITE)
        m.quad((a,ya,za-.35),(a,yb,zb-.35),(b,yb,zb-.35),(b,ya,za-.35),WHITE)
        m.quad((b,ya,za-.35),(b,yb,zb-.35),(b,yb,zb),(b,ya,za),TRIM)
    for y,k in ((mid-4.6,1),(mid+4.6,-1)):
        q = [(a,y,DECK+2.4),(b,y,DECK+2.4),(b,y,DECK+2.75),(a,y,DECK+2.75)]
        m.quad(*(q if k > 0 else q[::-1]),TRIM)
        m.column(b-.35,y+k*.5,0,.09,DECK+2.5,WHITE,6 if m.detail else 3,cap=False)
    # Turbine vent and thin mast near the front of the ridge.
    m.column(127,3.3,DECK+14.6,.3,1.4,VENT,6,cap=False)
    m.dome(127,3.3,DECK+15.9,.5,.6,VENT,8 if m.detail else 5,3 if m.detail else 2)
    m.beam((133.6,mid,HEAD_RIDGE-.1),(133.6,mid,HEAD_RIDGE+1.5),.05,SHADE,4 if m.detail else 3)
    m.light(HEAD[1]+1,mid,2.6,11,"ffd09a",False)


def deck(m):
    """Raised concrete apron around the shed on open timber piling."""
    west, south, north = -219.3, -39, 52
    n = 17 if m.detail else 1
    for i in range(n):
        p,q = -214.9+(SEAM+214.9)*i/n, -214.9+(SEAM+214.9)*(i+1)/n
        m.quad((p,south,DECK),(q,south,DECK),(q,VALLEYS[0],DECK),(p,VALLEYS[0],DECK),APRON[i*5%3])
        m.quad((p,VALLEYS[3],DECK),(q,VALLEYS[3],DECK),(q,north,DECK),(p,north,DECK),APRON[(i*5+1)%3])
    m.quad((NOTCH[0],VALLEYS[0],DECK),(NOTCH[1],VALLEYS[0],DECK),
           (NOTCH[1],NOTCH[2],DECK),(NOTCH[0],NOTCH[2],DECK),APRON[1])
    m.cap([(west,-34.5),(-214.9,south),(-214.9,VALLEYS[0]),(WEST,VALLEYS[0]),(WEST,VALLEYS[3]),
           (-214.9,VALLEYS[3]),(-214.9,north),(west,47.4)],DECK,APRON[2])
    # South apron continues along the bulkhead, then falls to the yard.
    n = 10 if m.detail else 1
    for i in range(n):
        p,q = SEAM+(124-SEAM)*i/n, SEAM+(124-SEAM)*(i+1)/n
        m.quad((p,south,DECK),(q,south,DECK),(q,VALLEYS[0],DECK),(p,VALLEYS[0],DECK),APRON[(i*5+2)%3])
    m.quad((124,south,DECK),(136,south,.22),(136,VALLEYS[0],.22),(124,VALLEYS[0],DECK),APRON[0])
    m.quad((136,south,-.2),(136,VALLEYS[0],-.2),(136,VALLEYS[0],.22),(136,south,.22),CONCRETE)
    m.quad((136,VALLEYS[0],-.2),(EAST,VALLEYS[0],-.2),(EAST,VALLEYS[0],.6),(136,VALLEYS[0],.22),CONCRETE)
    m.quad((SEAM,south,-1.2),(124,south,-1.2),(124,south,DECK),(SEAM,south,DECK),CONCRETE)
    m.quad((124,south,-1.2),(136,south,-1.2),(136,south,.22),(124,south,DECK),CONCRETE)
    # North apron ends in a short ramp to the truck yard.
    m.quad((SEAM,VALLEYS[3],DECK),(9,VALLEYS[3],.22),(9,north,.22),(SEAM,north,DECK),APRON[1])
    m.quad((9,north,-.2),(SEAM,north,-.2),(SEAM,north,DECK),(9,north,.22),CONCRETE)
    m.quad((9,VALLEYS[3],-.2),(9,north,-.2),(9,north,.22),(9,VALLEYS[3],.22),CONCRETE)
    # Slab edge over a dark recess, with fender piles standing at the edge.
    edge = [(SEAM,north),(-214.9,north),(west,47.4),(west,-34.5),(-214.9,south),(SEAM,south)]
    inner = [(SEAM,north-.8),(-214.5,north-.8),(west+.8,47),(west+.8,-34.1),(-214.5,south+.8),(SEAM,south+.8)]
    for k in range(5):
        a,b,c,d = edge[k],edge[k+1],inner[k],inner[k+1]
        m.quad((*a,DECK-.42),(*b,DECK-.42),(*b,DECK),(*a,DECK),CONCRETE)
        m.quad((*c,-1.4),(*d,-1.4),(*d,DECK-.42),(*c,DECK-.42),UNDER)
        m.quad((*c,DECK-.42),(*d,DECK-.42),(*b,DECK-.42),(*a,DECK-.42),UNDER)
        length = hypot(b[0]-a[0],b[1]-a[1])
        gap = 3.05 if m.detail else 12.2
        count = max(1,round(length/gap))
        for i in range(count):
            t = (i+.5)/count
            x,y = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
            m.column(x,y,-1.4,.2 if m.detail else .3,1.4+DECK+(.12 if i%3 else .3),TIMBER,
                     5 if m.detail else 3)


def fittings(m):
    """Yellow mooring bollards, curb blocks and barriers on the aprons."""
    spots = [(-207+12.2*i,-38.2) for i in range(28)]+[(-207+12.2*i,51.2) for i in range(17)]
    spots += [(-218.4,-31+12.2*i) for i in range(7)]
    for x,y in spots:
        if m.detail:
            m.column(x,y,DECK,.3,.5,YELLOW,6,.24,cap=False)
            m.column(x,y,DECK+.5,.42,.3,YELLOW,6,.36)
        else:
            m.box(x,y,DECK,.8,.8,.8,YELLOW,bottom=False)
    if m.detail:
        for i in range(20):
            if i%6 != 5:
                m.box(18+4.1*i,-37.2,DECK,3.4,.5,.85,"d9704a" if i in (3,10) else "c4c1ba",bottom=False)
        for x in (WEST+1.5,NOTCH[0]-.6,NOTCH[1]+.6,60,120):
            m.box(x,VALLEYS[0]-.7,DECK,.5,.5,.9,YELLOW,bottom=False)
    # Wall lamps under the eaves.
    for i in range(14):
        x = -201.3+24.4*i
        m.light(x,VALLEYS[0]-.9,DECK+5.7,7,"ffc78a",True)
        if x < 0:
            m.light(x,VALLEYS[3]+.9,DECK+5.7,7,"ffc78a",True)
    for y in (-18,31.2):
        m.light(EAST+1.4,y,DECK+3.9,8,"ffc78a",True)
    for x in (32,56,80,104):
        m.light(x,LEAN[2]+.9,DECK+3.6,7,"ffc78a",True)


def build(m):
    deck(m)
    shed(m)
    wings(m)
    roofs(m)
    roof_plant(m)
    headhouse(m)
    fittings(m)
