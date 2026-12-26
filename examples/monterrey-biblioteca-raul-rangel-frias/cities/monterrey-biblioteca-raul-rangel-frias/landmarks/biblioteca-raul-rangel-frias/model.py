"""Biblioteca Universitaria Raúl Rangel Frías · Monterrey, Nuevo León."""
from math import cos, pi, radians, sin
from art import ashlar, brick, glass, glow, lit, rectangle, warm


PLACE = dict(
    name='Biblioteca Universitaria Raúl Rangel Frías',
    at=[-100.31287475, 25.71617495],
    angle=24,
    group='building',
    view=[12.2, -42.3, 7.08, 18.43, 62, 36],
    detail=133,
    replace=[[[79.04, -85.39], [83.83, -90.71], [89.14, -85.92], [86.13, -82.58], [87.54, -81.31],
      [85.8, -79.38], [88.14, -77.27], [83.12, -71.69], [87.62, -67.65], [82.8, -62.3],
      [75.97, -68.45], [71.55, -63.55], [78.39, -57.39], [73.57, -52.04], [66.73, -58.2],
      [62.31, -53.29], [69.15, -47.14], [64.33, -41.78], [57.5, -47.94], [53.08, -43.04],
      [66.35, -31.09], [61.33, -25.52], [48.06, -37.46], [42.44, -31.22], [40.0, -33.42],
      [40.0, -18.2], [45.0, -19.0], [47.59, -18.66], [50.0, -17.66], [52.07, -16.07],
      [53.66, -14.0], [54.66, -11.59], [55.0, -9.0], [54.66, -6.41], [53.66, -4.0],
      [52.07, -1.93], [50.0, -0.34], [47.59, 0.66], [45.0, 1.0], [41.3, 0.2], [39.47, 0.2],
      [36.0, 8.0], [26.0, 14.0], [23.05, 14.0], [19.09, 19.09], [16.44, 21.42],
      [13.5, 23.38], [10.33, 24.94], [6.99, 26.08], [3.52, 26.77], [0, 27.0], [-3.52, 26.77],
      [-6.99, 26.08], [-10.33, 24.94], [-13.5, 23.38], [-16.44, 21.42], [-19.09, 19.09],
      [-21.42, 16.44], [-23.38, 13.5], [-24.94, 10.33], [-26.08, 6.99], [-26.77, 3.52],
      [-27.0, -8.0], [-27.0, -21.0], [-42.0, -21.0], [-42.0, -25.0], [-66.0, -25.0],
      [-66.0, -33.0], [-33.0, -33.0], [-33.0, -64.0], [-12.0, -64.0], [-12.0, -41.0],
      [40.0, -41.0], [40.0, -39.04], [80.53, -84.06]]],
    lot={'ground': [[41.13, -42.42], [78.52, -83.95], [77.03, -85.28], [83.73, -92.72],
                [91.15, -86.02], [88.14, -82.68], [89.55, -81.41], [87.81, -79.48],
                [90.14, -77.37], [85.13, -71.8], [89.63, -67.76], [82.9, -60.29],
                [76.07, -66.45], [73.56, -63.65], [80.4, -57.49], [73.67, -50.03],
                [66.84, -56.19], [64.32, -53.4], [71.16, -47.25], [64.43, -39.77],
                [57.6, -45.93], [55.09, -43.14], [68.36, -31.19], [61.43, -23.52],
                [48.17, -35.46], [42.54, -29.21], [41.42, -30.23], [41.42, -19.87],
                [44.98, -20.43], [47.96, -20.04], [50.72, -18.9], [53.08, -17.08],
                [54.9, -14.72], [56.04, -11.96], [56.43, -9.0], [56.04, -6.04],
                [54.9, -3.28], [53.08, -0.92], [50.72, 0.9], [47.96, 2.04], [44.94, 2.44],
                [41.15, 1.62], [40.39, 1.62], [37.12, 8.99], [26.39, 15.42], [23.74, 15.42],
                [20.13, 20.07], [17.31, 22.55], [14.21, 24.61], [10.88, 26.25],
                [7.36, 27.45], [3.71, 28.18], [0, 28.42], [-3.71, 28.18], [-7.36, 27.45],
                [-10.88, 26.25], [-14.21, 24.61], [-17.31, 22.55], [-20.1, 20.1],
                [-22.55, 17.31], [-24.61, 14.21], [-26.25, 10.88], [-27.45, 7.36],
                [-28.19, 3.67], [-28.45, -9.42], [-28.45, -19.58], [-43.42, -19.58],
                [-43.42, -23.58], [-67.42, -23.58], [-67.42, -34.42], [-34.42, -34.42],
                [-34.42, -65.42], [-10.58, -65.42], [-10.58, -42.42]],
     'surface': 'plaza'},
)


# The library grid, the cut in the brick drum and the stairs to the lake
# share one axis. The entrance galleries turn toward the avenue.
CLAY = brick("c77e4c")
BURNT = brick("b0613d")
BRASS = "c59a52"
LIP = "984835"
SHADE = "68342c"
TREAD = brick("c28258")
CONCRETE = ashlar("c6c2b8")
SAND = ashlar("d4cfc3")
DECK = "c6c1b4"
CHALK = "dad1c1"
SEAM = "858589"
RIB = "726a5b"
GRILLE = "464344"
PANE = glass("3f4547")
LAMP = warm("565553")
SLOT = glass("484745")
HONEY = glow("9b7f52")
DRUM = 30.16
R = 27
AXIS = radians(-48)


def repeat_holes(m,w,start,count,z,spacing=.73,size=.47,rows=3):
    # A grid of deep openings in the cast wall. At distance show a
    # recessed band, preserving the breaks between adjacent panels.
    if not m.detail:
        w.panel(start+(count-1)*spacing/2,z,count*spacing-.17,
                (rows-1)*spacing+size,"887f74",.062)
        return
    for j in range(rows):
        for i in range(count):
            s = start+i*spacing
            t = HONEY if (i*11+4*j+int(z))%13 in (2,3) else SLOT
            w.panel(s,z+j*spacing,size,size,t,.041)
            w.panel(s,z+j*spacing-.065,size+.03,.065,CHALK,.055)


def vent(m,w,s,z,on):
    # Deep steel sun hood with the pane far behind the outer rim.
    tint = LAMP if on else PANE
    if not m.detail:
        w.panel(s,z,1.89,2.12,tint,.082)
        w.panel(s,z+2.12,1.89,.22,LIP,.09)
        return
    def ring(d,r):
        return [w.pt(s+u*r,z+.99+v*r,d) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))]
    base,front,opening = ring(.029,.96),ring(.95,.96),ring(.95,.837)
    m.quad(*base,tint)
    for i in range(4):
        k = (i+1)%4
        m.quad(base[i],base[k],front[k],front[i],LIP)
        m.quad(front[i],front[k],opening[k],opening[i],"91432f")
        m.quad(opening[i],opening[k],base[k],base[i],SHADE)
    w.panel(s,z+.57,1.66,.066,LIP,.076)


def study(m):
    # An incomplete cylindrical reading room around a square stack.
    n = 40 if m.detail else 20
    a = [radians(-60+240*i/n) for i in range(n+1)]
    rim = [(R*cos(t),R*sin(t)) for t in a]
    body = rim+[(-27,-7.99),(-16,-7.99),(-16,.7),(0,.7),(0,-24.6)]
    m.prism(body,0,DRUM,CLAY,cap=DECK)
    for i in range(n):
        w = m.wall(rim[i],rim[i+1])
        s = w.length*.5
        if m.detail:
            w.panel(s,29.92,w.length,.23,"cf8b61",.051)
        if i in (0,n-1):
            continue
        if not (13*n//40 <= i < 15*n//40):
            for j in range(3):
                vent(m,w,s,11.74+4.47*j,(5*i+3*j)%11 in (0,1,2,4,5))
            w.row(2 if m.detail else 3,24.84,2.2,.62 if m.detail else .91,
                  lambda k: HONEY if (i+2*k)%5 in (0,3) else SLOT)
        elif m.detail:
            for j in range(4):
                w.panel(s,10.96+4.2*j,.37,.37,SLOT)
        if m.detail and 27<=i<=38:
            w.panel(s,.57,1.51,2.56,LAMP if i%4 else SLOT)
            w.panel(s,4.03,1.03,1.63,SLOT)
        if i in ((4,12,19,25,33,37) if m.detail else (2,7,12,17)):
            m.light(*w.pt(s,11.54,1.37),9.91,"ffb166")
    # The inner atrium follows the changing gap between square and arc.
    # A bronze frame spans short pieces of the glazed roof.
    radial = []
    for i,t in enumerate(a):
        v = 15.1/max(abs(cos(t)),abs(sin(t)))
        radial.append(((v*cos(t),v*sin(t),30.32),(22.04*cos(t),22.04*sin(t),30.32)))
    for i in range(n):
        u,v = radial[i]
        q,p = radial[i+1]
        m.quad(u,v,p,q,glass("637581") if i%6 else glow("777359"))
        if m.detail or i%3==0:
            m.wire(u,v,.089,BRASS)
        if m.detail:
            m.wire(v,p,.1,RIB)
            m.wire(u,q,.1,RIB)
    # Two exposed faces of the book stack, with staggered small lights.
    m.box(-.25,-2.9,0,31.5,35.8,30.74,CONCRETE,top=CHALK,bottom=False)
    for u,v,origin in [((-16,-7.99),(-16,-20.8),2.02),
                       ((-16,-20.8),(15.5,-20.8),2.35)]:
        w = m.wall(u,v)
        for j in range(5):
            repeat_holes(m,w,origin,12,7.33+j*4.58)
    m.box(.4,.11,30.74,19.6,12.5,.36,SEAM,top=DECK,bottom=False)
    for x,y,h in ((-6.6,3.0,1.77),(5.5,-2.7,2.3)):
        m.box(x,y,31.1,5.2,5.3,h,SEAM,top=CHALK,bottom=False)
        if m.detail:
            m.box(x,y,31.1+h,3.82,3.51,.087,GRILLE,bottom=False)
            for k in range(7):
                m.box(x,y-1.5+.5*k,31.18+h,3.71,.16,.08,SEAM,bottom=False)
    if m.detail:
        for j in range(4):
            m.box(-8.44+j*1.7,-4.1,31.1,1.35,1.62,1.15,CONCRETE,bottom=False)
            m.column(-8.44+j*1.7,-4.1,32.25,.48,.065,GRILLE,n=8)


def lake_end(m):
    # The broad stair climbs a little under 30 m from the water.
    # Its inclined masonry cheek and treads meet the main reading drum.
    n = 126 if m.detail else 26
    foot,run = -66.0,67.3
    lo,hi = -33.,-25.
    dz,dx = DRUM/n,run/n
    # The low opening in the 2011 lake view coincides with a level
    # strip in the terrain below the first part of the incline.
    left,right,head = -51.86,-42.36,4.15
    z1,z2 = ((x-foot)*DRUM/run for x in (left,right))
    for y in (lo,hi):
        p = [(foot,y,0),(left,y,0),(left,y,z1)]
        m.tri(*(p if y==lo else p[::-1]),CLAY)
        for a,b,h,j,k in ((left,right,head,z1,z2),(right,foot+run,0,z2,DRUM)):
            q = [(a,y,h),(b,y,h),(b,y,k),(a,y,j)]
            m.quad(*(q if y==lo else q[::-1]),CLAY)
    for x in (left,right):
        p = [(x,lo,0),(x,hi,0),(x,hi,head),(x,lo,head)]
        m.quad(*(p if x==left else p[::-1]),BURNT)
    m.quad((left,lo,head),(left,hi,head),(right,hi,head),(right,lo,head),SHADE)
    m.light(-47.1,-28.7,3.52,5.53,"ffc983")
    if m.detail:
        m.box(-47.14,-29.,4.01,.23,6.35,.14,lit("f2c88d"),top=False)
    for i in range(n):
        x,z = foot+dx*i,dz*i
        m.quad((x,hi,z),(x,lo,z),(x,lo,z+dz),(x,hi,z+dz),BURNT)
        m.quad((x,lo,z+dz),(x+dx,lo,z+dz),(x+dx,hi,z+dz),(x,hi,z+dz),TREAD)
        if m.detail:
            for p,q in ((lo,1),(hi,-1)):
                tri = [(x,p,z),(x+dx,p,z+dz),(x,p,z+dz)]
                m.tri(*(tri if q==1 else tri[::-1]),CLAY)
    # A wall crosses the stair and descends toward its lower landing.
    for x in (-27,-16.1):
        p = [(x,-26,0),(x,-7.96,0),(x,-7.96,DRUM)]
        m.tri(*(p if x>-20 else p[::-1]),CLAY)
    m.quad((-27,-26,0),(-16.1,-26,0),(-16.1,-7.96,DRUM),(-27,-7.96,DRUM),"cf8a5e")
    w = m.wall((-27,-.64),(-27,-8))
    w.panel(4.72,21.22,1.73,1.86,SLOT,.06)
    w.panel(4.72,.68,1.32,1.18,PANE,.06)
    if m.detail:
        for z in (7.77,13.94,20.15):
            m.light(-28.9,-10.52,z,7.94,"efa04d")
    # Filled end of the arc. One wide arch lights the room under the stair.
    end = [(1.3,-33),(8.2,-31),(13.5,-27.3),(16,-22.6),
           (15,-20.7),(.12,-20.7),(.12,-24.9),(1.3,-25)]
    m.prism(end,0,DRUM-.02,CLAY,cap=DECK)
    w = m.wall((-66,-33),(1.3,-33))
    w.arch(42.55,9.81,13.04,6.6,PANE,.071,18)
    if m.detail:
        for j in range(-8,9):
            s = j*.741
            h = (6.49**2-s*s)**.5
            w.panel(42.55+s,9.79,.088,h,"a8977f",.099)
        for u,z,n in ((7.84,.97,4),(11.02,1.05,3),
                      (15.26,5.11,4),(24.93,5.11,4)):
            for k in range(n):
                w.panel(u+k*.71,z,.205,1.54,SLOT,.067)
        for z,s,n in ((11.53,50.97,5),(15.93,50.97,5),(20.43,56.47,2)):
            for j in range(n):
                vent(m,w,s+j*2.91,z,j%3==1)
        for j in range(4):
            x = -47.2+j*11.05
            m.light(x,hi-.72,DRUM*(x-foot)/run+.59,5.7,"efb173")
        for j in range(2):
            m.light(-26+j*5.2,-34,9.93,5.84,"ffbf6a")
    # High glazed joints between the stack, return and outer brick wall.
    w = m.wall((-16,-20.9),(2.35,-20.9))
    w.panel(17.29,14.5,2.08,15.77,LAMP)
    if m.detail:
        for k in range(4):
            w.panel(16.26+k*.69,14.5,.072,15.8,BRASS,.065)
        for k in range(17):
            w.panel(17.29,14.6+.97*k,2.1,.068,BRASS,.072)
    for z in (5.3,10,14.7):
        m.light(-18,-17.9,z,6.5,"ffc66c")


def portico(m):
    # The four galleries are entered along a common shaded path.
    c,s = cos(AXIS),sin(AXIS)
    def xy(u,v):
        return u*c-v*s,u*s+v*c
    def box(x1,x2,y1,y2,z,h,tint,top=DECK):
        m.box(*xy((x1+x2)*.5,(y1+y2)*.5),z,x2-x1,y2-y1,h,
              tint,AXIS,top=top,bottom=z>.01)
    box(51.6,119.1,3.6,10.65,3.88,1.14,BURNT)
    box(52.4,116.62,9.41,10.58,0,3.9,CLAY)
    box(52.63,119.57,3.64,9.47,.0,.172,"ba9a80")
    for u in (55.3,62.9,70.5,78.1,85.7,93.3,100.9,108.5,116.1):
        box(u-.43,u+.43,3.6,4.69,0,3.88,CLAY)
        if m.detail:
            box(u+.57,u+4.08,5.6,5.72,3.8,.082,lit("f3c592"))
        m.light(*xy(u+1.84,5.26),3.26,4.27,"ffc577")
    for j,u in enumerate((63.75,77.7,91.5,105.3)):
        y = 28.5 if not j else 19.85
        r = 3.75 if not j else 3.6
        h = (9.14,8.73,9.08,9.13)[j]
        box(u-r,u+r,9,y,0,h,CLAY,top="b1886d")
        box(u-r+.61,u+r-.61,11,y-.78,h,.13,DECK)
        if m.detail:
            w = m.wall(xy(u+r,y),xy(u-r,y))
            for i in range(4):
                w.panel(r+(i-1.5)*.7,5.4,.35,1.36,SLOT)
            w = m.wall(xy(u-r,8.94),xy(u+r,8.94))
            w.panel(r,5.13,2*r-1.22,2.51,LAMP,.039)
            for k in range(6):
                w.panel(r+(k-2.5)*.94,5.12,.061,2.54,BRASS,.066)
            m.light(*xy(u,7.44),5.34,5.08,"ffc267")
    # Corner porch. Two linked openings at right angles below a blank
    # brick tower. Retain the folded approach right through the base.
    box(105.3,116.46,7.,13.8,0,6.39,BURNT)
    box(116.35,123.5,1.6,8.75,3.24,9.76,CLAY,top="be8968")
    box(117.07,122.78,2.32,8.03,13,.14,DECK)
    box(116.35,123.5,7.91,8.75,0,3.24,CLAY)
    box(116.35,117.18,1.6,4.41,0,3.24,CLAY)
    box(122.61,123.5,1.6,2.49,0,3.24,CLAY)
    box(116.46,123.41,1.64,8.66,0,.172,"c4a584")
    if m.detail:
        box(117.5,122.31,1.81,2.,3.08,.14,lit("e7ad73"))
        box(122.84,123.,3.,7.34,3.08,.14,lit("e7ad73"))
    for u,v,z in ((119.2,4.15,2.27),(124.54,5.62,5.17),(119.84,.75,4.25)):
        m.light(*xy(u,v),z,7.4,"ffb359")


def rotunda(m):
    # Small eastern hall. Concrete below a very shallow bronze dome.
    n = 48 if m.detail else 20
    m.column(45,-9,0,10,9.81,CONCRETE,n,cap=DECK)
    m.column(45,-9,9.8,5.61,.26,RIB,n,cap=False)
    m.lathe(45,-9,[(5.61,10.06),(4.86,10.76),(3.52,11.39),
                   (2.12,11.78),(.83,11.94)],"b3a28e",n)
    m.column(45,-9,11.93,.83,.04,"b3a28e",n)
    arc = [(45+10*cos(pi*i/n),-9+10*sin(pi*i/n)) for i in range(-n//2,n//2+1)]
    for i in range(0,n,2):
        w = m.wall(arc[i],arc[i+2])
        for z in (.49,5.51):
            w.panel(w.length/2,z,.73 if m.detail else 1.47,.9,HONEY if i%6 else SLOT,.076)
    if m.detail:
        for i in range(0,n,8):
            w = m.wall(arc[i],arc[i+2])
            m.light(*w.pt(w.length/2,1.07,1.08),5.7,"f4cb99")


def base(m):
    # A deep lateral wing incorporates the low block by the lake.
    def slab(x1,x2,y1,y2,z,paint):
        m.box((x1+x2)/2,(y1+y2)/2,0,x2-x1,y2-y1,z,paint,top=DECK,bottom=False)
    slab(-33.,-12.,-64.,-39.,8.9,SAND)
    slab(-33.,40.,-41.,-21.,9.54,CONCRETE)
    slab(15.,40.,-32.,-8.,9.66,SAND)
    slab(34.,45.,-18.2,.2,9.3,CONCRETE)
    m.prism([(23,-14),(40,-14),(40,-1),(36,8),(26,14),(18,14)],0,9.47,SAND,cap=DECK)
    # The low internal end under the north face of the stair.
    slab(-42.,-2.,-25.,-21.,8.4,CLAY)
    w = m.wall((-33.,-33.),(-33.,-64.))
    # Purple columns break the deep horizontal reveal above the doors
    # on the auditorium and a taller slit pier closes the lake façade.
    w.panel(4.91,.21,6.05,3.17,PANE)
    w.panel(15.38,4.54,23.91,2.51,"746f79")
    w.panel(29.33,2.64,.92,3.58,GRILLE)
    for j in range(7):
        m.column(-33.17,-40.78-2.71*j,4.55,.244,2.49,"6c57a1",10 if m.detail else 6)
    if m.detail:
        for j in range(4):
            w.panel(3.13+j*1.24,.17,.103,3.19,CHALK,.079)
        for j in range(5):
            w.panel(3.99+j*5.72,3.76,.2,.76,SEAM,.14)
            m.light(-33.81,-36.89-j*5.72,3.98,4.46,"eec4a3")
        m.box(-32.42,-62.38,8.9,1.15,3.24,1.4,CONCRETE,top=CHALK,bottom=False)
    m.box(-22.5,-50.9,8.9,18.2,17.4,.32,SEAM,top="bbae99",bottom=False)
    m.box(-28.55,-60.56,8.9,6.44,4.39,1.37,CONCRETE,top=DECK,bottom=False)
    w = m.wall((-33,-64),(-12,-64))
    w.panel(14.4,.24,6.93,3.33,LAMP)
    repeat_holes(m,w,2.13,17,5.23)
    for y in (0,1):
        m.light(-16.5-6.9*y,-65.4,1.17,5.41,"efc285")
    # Along the two angular façades, continuous banks of vents are
    # separated by solid margins and groups of dark ground-floor doors.
    for a,b,n in (((-12,-41),(39.9,-41),43),((40,-30.8),(40,-18.2),10),
                  ((36,8),(26,14),10),((40,-.04),(36,8),8)):
        w = m.wall(a,b)
        count = max(1,int(w.length/5.11))
        width = (w.length-2.7)/count
        repeat_holes(m,w,(w.length-(n-1)*.77)*.5,n,5.36,.77,.53)
        for i in range(count):
            s = 1.35+width*(i+.5)
            w.panel(s,.32,width-.41,3.31,LAMP if i%4 in (0,1) else PANE)
            if m.detail:
                for j in (-1,0,1):
                    w.panel(s+j*width*.235,.32,.089,3.31,"948c80",.071)
            if (i+1)%4==1:
                m.light(*w.pt(s,1.45,1.25),6.15,"f6bf88")
    if m.detail:
        for i in range(4):
            m.box(30.58,-28.6+1.69*i,9.66,3.71,1.39,.93,SEAM,top=CHALK,bottom=False)
            m.box(30.58,-28.6+1.69*i,10.59,3.05,1.13,.059,RIB,bottom=False)
        for i in range(6):
            m.box(-16.9,-61.12+.28*i,8.9,6.04,.17,.33,SEAM,bottom=False)
        for i in range(8):
            m.box(-29.3+1.9*i,-50.91,9.22,.079,16.9,.056,DECK,bottom=False)


def build(m):
    base(m)
    study(m)
    rotunda(m)
    lake_end(m)
    portico(m)
