"""Ocean Breeze Fishing Pier. A straight southwest edge, a wavy northeast edge
and a hammerhead over the Lower Bay with a blue eight-sided pavilion.

Local x runs from the South Beach boardwalk out to sea, y toward the northeast.
Heights in this file are NAVD88 metres. Z moves them to the local ground.
"""
from math import atan2, cos, hypot, sin
from art import circle, lit, metal, standing_seam, water
from details import bench, lamp as post_lamp

Z = -.21                      # map ground at the anchor point
BOARDS = ("ab9a91", "9d8c84")
PATH = "d3bf98"
FASCIA = "80746d"
UNDER = "5d5651"
PILE = "77716b"
RAIL = metal("55666b")
STEEL = metal("c3cdd0")
YELLOW = "edbd48"
ROOF = standing_seam("6ea6d4")
TRIM = "dfe7ea"
SEA = water("2a7fb2")

# City survey outline, split into its northeast and southwest edges.
NORTH = [(-134.45,7.44),(-104.75,7.38),(-103.6,7.27),(-100.22,6.57),(-98.05,5.8),(-95.97,4.81),
         (-91.9,3.54),(-89.11,3),(-84.87,2.65),(-80.15,2.92),(-76.42,3.52),(-70.93,4.95),
         (-66.32,6.61),(-64.12,7.11),(-61.88,7.34),(-59.63,7.3),(-56.3,6.72),(-49.38,4.41),
         (-45.4,3.4),(-41.36,2.65),(-38.19,2.5),(-33.44,2.78),(-30.31,3.3),(-25.73,4.56),
         (-20.97,6.33),(-17.53,6.97),(-15.2,7.07),(-12.87,6.89),(-10.57,6.44),(-5.04,4.46),
         (.66,3.05),(4.52,2.43),(7.65,2.32),(10.77,2.48),(13.86,2.92),(18.4,4.07),(22.25,5.58),
         (24.73,6.31),(27.27,6.76),(29.84,6.93),(32.49,6.78),(36.5,6.01),(40.38,4.72),
         (42.85,3.57),(46.09,2.85),(51.02,2.29),(55.99,2.38),(61.2,3.14),(64.71,4.01),
         (68.14,5.17),(71.46,6.6),(75.23,6.91),(77.74,6.77),(80.23,6.34),(82.65,5.65),
         (86.8,4.13),(91.4,2.98),(96.11,2.39),(100.53,2.31),(103.05,2.54),(105.66,3.03)]
SOUTH = [(-134.45,-3.78),(-117.15,-3.54),(-51.77,-3.66),(-17.97,-3.88),(-10.35,-3.36),
         (6.59,-3.63),(14.22,-3.33),(35.37,-3.74),(47.77,-3.75),(72.57,-4.05),(105.66,-3.98)]
HEAD_N = [(105.66,13.24),(106.3,14.65),(107.43,15.71),(108.87,16.26),(109.91,16.31),(110.92,16.09),
          (111.84,15.62),(112.62,14.93),(113.19,14.07),(113.85,9.97),(113.96,6.33),(116.7,3.44),
          (117.54,2.35),(118.37,.47),(118.62,-1.5)]
HEAD_S = [(105.66,-10.97),(106.21,-16.19),(106.84,-17.07),(107.66,-17.76),(108.63,-18.23),
          (110.22,-18.45),(111.28,-18.25),(112.26,-17.8),(113.09,-17.12),(113.73,-16.26),
          (114.22,-13.33),(114.55,-8.42),(117.33,-5.43),(118.26,-3.6),(118.62,-1.64)]
OCTAGON = [(116.93,.43),(114.11,3.12),(110.3,3.01),(107.71,.52),
           (107.81,-3.56),(110.39,-5.96),(114.32,-5.99),(116.9,-3.5)]
CENTER = (112.33,-1.44)

# Lidar deck levels. Two short drops, each with a yellow-edged step and a ramp.
LEVELS = (4.87,4.56,4.24)
DROPS = (-61.,31.)
SLOPE = 4.5
EAVE, CROWN, TOP = 7.92, 10.05, 10.76
LAMPS = [-122.]+[-106.5+22.77*i for i in range(10)]

PLACE = dict(name="Ocean Breeze Fishing Pier", at=[-74.0745,40.5789], angle=-34.7, group="park",
             order=80, detail=95, anchor=[112.3,-1.4,11.4], view=[4,0,3,17.55,54,-14],
             area=NORTH[::6]+[(105.6,14),(110,16.4),(113.3,14),(114,6.4),(118.4,.5),(118.3,-3.6),
                  (114.5,-8.4),(113.6,-16.4),(110.2,-18.4),(106.2,-16.2),(105.6,-4),(-134.4,-3.8)],
             pierCut=[[-14.3,1.85,240.8,13.7],[112.2,-1.05,13.6,35.4]])


def at(edge, x):
    """Height of a surveyed edge at x."""
    for (a,p),(b,q) in zip(edge,edge[1:]):
        if x <= b:
            return p+(q-p)*max(0,x-a)/(b-a)
    return edge[-1][1]


def ribbon(x):
    """Inlaid path. It follows the wave at a gentler swing."""
    lo, hi = at(SOUTH,x), at(NORTH,x)
    y = lo+.63*(hi-lo)
    # The landward end curls in to meet the round inlay.
    t = max(0,min(1,(x+127)/14))
    return 1.8+(y-1.8)*t*t*(3-2*t)


def level(x, ramp=True):
    z = LEVELS[0]
    for x0,below in zip(DROPS,LEVELS[1:]):
        if x > x0+1e-6:
            z += (below-z)*(min(1,(x-x0)/SLOPE) if ramp else 1)
    return z+Z


def stations(a, b, step, extra=()):
    n = round((b-a)/step)
    out = sorted([a+(b-a)*i/n for i in range(n+1)]+[x for x in extra if a < x < b])
    return [x for i,x in enumerate(out) if not i or x-out[i-1] > .02]


def flat(m, a, b, lo, hi, za, zb, tint):
    m.quad((a,lo(a),za),(b,lo(b),zb),(b,hi(b),zb),(a,hi(a),za),tint)


def skirt(m, path, depth=.62):
    for a,b in zip(path,path[1:]):
        m.quad((*a[:2],a[2]-depth),(*b[:2],b[2]-depth),b,a,FASCIA)


def deck(m):
    breaks = [x for d in DROPS for x in (d-.6,d,d+SLOPE)]
    cuts = stations(-134.45,105.66,2 if m.detail else 4.3,breaks)
    south, north = lambda x:at(SOUTH,x), lambda x:at(NORTH,x)
    left, right = lambda x:ribbon(x)-.27, lambda x:ribbon(x)+.27
    for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
        board = BOARDS[i%2] if m.detail else "a4938a"
        za,zb = level(a),level(b)
        # The straight side takes the drop as a step, the wavy side as a ramp.
        low = level((a+b)/2,False)
        edge = any(abs(b-d) < .01 for d in DROPS)
        flat(m,a,b,south,left,low,low,YELLOW if edge else board)
        flat(m,a,b,left,right,za,zb,PATH if a > -128 else board)
        flat(m,a,b,right,north,za,zb,board)
        if max(za,zb)-low > .01:
            m.quad((a,left(a),low),(b,left(b),low),(b,left(b),zb),(a,left(a),za),FASCIA)
        if m.detail:
            m.quad((a,north(a),za-.62),(b,north(b),zb-.62),(b,south(b),low-.62),(a,south(a),low-.62),UNDER)
    for x,above,below in zip(DROPS,LEVELS,LEVELS[1:]):
        m.quad((x,south(x),below+Z),(x,left(x),below+Z),(x,left(x),above+Z),(x,south(x),above+Z),YELLOW)
    skirt(m,[(x,south(x),level(x,False)) for x in cuts])
    skirt(m,[(x,north(x),level(x)) for x in cuts[::-1]])

    # Hammerhead, one level with a rounded seaward bay.
    z = LEVELS[2]+Z
    cuts = stations(105.66,118.62,1.6 if m.detail else 4.4,[p[0] for p in HEAD_N+HEAD_S][::1 if m.detail else 2])
    for a,b in zip(cuts,cuts[1:]):
        flat(m,a,b,lambda x:at(HEAD_S,x),lambda x:at(HEAD_N,x),z,z,
             BOARDS[int((a+b)/3.2)%2] if m.detail else "a4938a")
    ring = HEAD_S+HEAD_N[::-1]
    skirt(m,[(105.66,-3.98,z)]+[(*p,z) for p in ring]+[(105.66,3.03,z)])
    if m.detail:
        m.cap(ring[::-1],z-.62,UNDER)


def landing(m):
    """Ease the raised deck down to the map's flat boardwalk."""
    z, foot, x, n = LEVELS[0]+Z, 2.86+Z, -134.45, 12
    lo, hi = -2.75, 7.4
    if m.detail:
        for i in range(n):
            a = x-.42*(i+1)
            t = z-(z-foot)*(i+1)/n
            m.quad((a,lo,t),(a+.42,lo,t),(a+.42,hi,t),(a,hi,t),BOARDS[i%2])
            m.quad((a+.42,hi,t),(a+.42,lo,t),(a+.42,lo,t+(z-foot)/n),(a+.42,hi,t+(z-foot)/n),FASCIA)
    else:
        m.quad((x-.42*n,lo,foot),(x,lo,z),(x,hi,z),(x-.42*n,hi,foot),"a4938a")
    end = x-.42*n
    m.quad((end-3.4,lo,foot),(end,lo,foot),(end,hi,foot),(end-3.4,hi,foot),BOARDS[0])
    for y in (lo,hi):
        a,b,c,d = (end,y,foot-.7),(x,y,foot-.7),(x,y,z),(end,y,foot)
        m.quad(*((a,b,c,d) if y == lo else (b,a,d,c)),FASCIA)
        m.beam((end,y,foot+1.05),(x,y,z+1.05),.05,RAIL,4)
        for t in (0,.5,1):
            m.box(end+(x-end)*t,y,foot+(z-foot)*t,.1,.1,1.05,RAIL,bottom=False)
    m.quad((end-3.4,hi,foot-.5),(end-3.4,lo,foot-.5),(end-3.4,lo,foot),(end-3.4,hi,foot),FASCIA)
    for y0,y1 in ((lo,hi),(hi,lo)):
        s = (end-3.4,y0,foot),(end,y0,foot)
        s = s if y0 == lo else s[::-1]
        m.quad((*s[0][:2],foot-.5),(*s[1][:2],foot-.5),s[1],s[0],FASCIA)


def fence(m, path, gap=2.3):
    """Steel posts and a broad handrail, with thin lines standing for the infill."""
    for a,b in zip(path,path[1:]):
        length, turn = hypot(b[0]-a[0],b[1]-a[1]), atan2(b[1]-a[1],b[0]-a[0])
        lift = lambda p,h:(p[0],p[1],p[2]+h)
        m.beam(lift(a,1.08),lift(b,1.08),.05 if m.detail else .085,RAIL,4 if m.detail else 3)
        if m.detail:
            for h in (.16,.4,.64,.88):
                m.wire(lift(a,h),lift(b,h),.016,RAIL)
        n = max(1,round(length/gap))
        for i in range(n):
            x,y,z = (p+(q-p)*i/n for p,q in zip(a,b))
            m.box(x,y,z,.1,.1,1.08,RAIL,turn,top=False,bottom=False)


def railings(m):
    step = 4.6 if m.detail else 9.2
    inset = .14
    south = [(x,at(SOUTH,x)+inset,level(x,False)) for x in stations(-129.2,105.66,step,DROPS)]
    north = [(x,at(NORTH,x)-inset,level(x)) for x in stations(-129.2,105.66,step if m.detail else 6,DROPS)]
    z = LEVELS[2]+Z
    k = 1 if m.detail else 2
    head = [(CENTER[0]+(x-CENTER[0])*.98,y*.992,z) for x,y in HEAD_S[::k]+HEAD_N[::-1][::k]]
    gap = 2.3 if m.detail else 9
    fence(m,south+head+north[::-1],gap)
    if m.detail:
        # Handrails either side of each short ramp.
        for d in DROPS:
            for off in (-.5,1.5):
                a,b = ((x,ribbon(x)+off,level(x)) for x in (d,d+SLOPE))
                m.beam((*a[:2],a[2]+.95),(*b[:2],b[2]+.95),.045,RAIL,4)
                for p in (a,b):
                    m.box(*p,.09,.09,.95,RAIL,bottom=False)


def lamps(m):
    spots = [(x,at(SOUTH,x)+.75,level(x,False)) for x in LAMPS]
    spots += [(109.8,y,LEVELS[2]+Z) for y in (10.4,-12.4)]
    for x,y,z in spots:
        if m.detail:
            post_lamp(m,x,y,z,4.25,"39484d")
        else:
            m.column(x,y,z,.11,3.9,"39484d",3,cap=False)
            m.column(x,y,z+3.86,.26,.39,lit("fff6bb"),4,.12)
            m.light(x,y,z+4.07,8.7,"ffba63",True)


def piles(m):
    def bent(x, lo, hi, z, n):
        m.box(x,(lo+hi)/2,z-1.12,.75,hi-lo-.5,.52,UNDER,top=False)
        for i in range(n):
            y = lo+.9+(hi-lo-1.8)*i/(n-1)
            m.column(x,y,-1.6,.33,z-1.1+1.6,PILE,7 if m.detail else 4,cap=False)
    count = 26 if m.detail else 13
    for i in range(count):
        x = -129+(232*i/(count-1))
        bent(x,at(SOUTH,x),at(NORTH,x),level(x+.4,False),3 if m.detail else 2)
    for x in (107.6,112.4):
        bent(x,at(HEAD_S,x)+.6,at(HEAD_N,x)-.6,LEVELS[2]+Z,5 if m.detail else 3)
    if m.detail:
        m.column(116.6,-1.5,-1.6,.33,5,PILE,7,cap=False)


def sea(m):
    """Fill the gap the survey deck leaves in the bay, from the shoreline outward."""
    cuts = [-57.]+stations(-52,105.66,8 if m.detail else 12)
    with m.drape():
        for a,b in zip(cuts,cuts[1:]):
            m.quad((a-(.8 if a == -57 else 0),at(SOUTH,a)-.9,.16),(b,at(SOUTH,b)-.9,.16),
                   (b,at(NORTH,b)+.9,.16),(a+(.4 if a == -57 else 0),at(NORTH,a)+.9,.16),SEA)
        ring = [(104.7,-4.8)]+[(CENTER[0]+(x-CENTER[0])*1.13,y*1.05) for x,y in HEAD_S+HEAD_N[::-1]]+[(104.7,3.9)]
        m.cap(ring,.16,SEA)


def pavilion(m):
    z = LEVELS[2]+Z
    cx,cy = CENTER
    shrink = lambda k:[(cx+(x-cx)*k,cy+(y-cy)*k) for x,y in OCTAGON]
    m.sides(OCTAGON,EAVE+Z-.26,OCTAGON,EAVE+Z,TRIM)
    crown = shrink(.1)
    m.sides(OCTAGON,EAVE+Z,crown,CROWN+Z,ROOF)
    m.cap(OCTAGON[::-1],EAVE+Z-.26,"c9d3d6")
    # Small cap and point at the crown.
    m.column(cx,cy,CROWN+Z-.05,.46,.2,metal("4f7fa6"),8 if m.detail else 4)
    m.column(cx,cy,CROWN+Z+.15,.13,TOP-CROWN-.15,metal("4f7fa6"),6 if m.detail else 3,.03)
    posts = shrink(.84)
    for i,(x,y) in enumerate(posts):
        m.column(x,y,z,.16,EAVE+Z-.26-z,TRIM,8 if m.detail else 4,cap=False)
        if m.detail:
            m.box(x,y,z,.5,.5,.42,"a79c94",.39,bottom=False)
            u,v = posts[(i+1)%8]
            m.beam((x,y,EAVE+Z-.5),(u,v,EAVE+Z-.5),.11,TRIM,4)
    m.column(cx,cy,EAVE+Z-.5,.3,.2,lit("ffe2ae"),8 if m.detail else 4)
    m.light(cx,cy,EAVE+Z-.6,9,"ffc987")


def furniture(m):
    # A curved run of six benches at every other swell, parted by a small table.
    for mid in (-103,-13.5,77):
        for d in (-7.3,-4.8,-2.3,2.3,4.8,7.3):
            x = mid+d
            turn = atan2(ribbon(x+1)-ribbon(x-1),2)
            y,z = ribbon(x),level(x)
            if m.detail:
                bench(m,x,y,z,2.2,turn)
            else:
                m.box(x,y,z,2.2,.56,.5,"bc7353",turn,bottom=False)
        if m.detail:
            m.box(mid,ribbon(mid),level(mid),.7,.7,.85,STEEL,.4,bottom=False)
    # Fish-cleaning tables against the straight rail near the head.
    for x in (66,83,99):
        y,z = at(SOUTH,x)+1.0,level(x)
        m.box(x,y,z+.82,2.3,.85,.1,STEEL)
        if m.detail:
            for d in (-.85,.85):
                m.box(x+d,y,z,.12,.6,.82,RAIL,bottom=False,top=False)
            m.box(x,y-.38,z+.92,2.3,.07,.3,STEEL)
    # Round inlay just inside the entrance.
    if m.detail:
        m.column(-128.3,1.8,LEVELS[0]+Z,1.85,.035,PATH,20)
        m.column(-128.3,1.8,LEVELS[0]+Z+.035,1.1,.03,"b9a78c",16)


def build(m):
    sea(m)
    deck(m)
    landing(m)
    railings(m)
    lamps(m)
    piles(m)
    pavilion(m)
    furniture(m)
