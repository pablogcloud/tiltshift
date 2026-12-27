"""NYC Ferry Homeport on Pier C, Brooklyn Navy Yard.

A concrete pier on steel pipe piles with a haul-out slip at its river end,
finger floats on both sides, a boat hoist, container workshops, fuel tanks
and a small warehouse at the yard gate. The berths are drawn empty.

Local y runs along the pier toward the river, x toward Dock 72. Heights are
above the river.
"""
from math import hypot
from art import circle, glass, lit, metal, room_window, standing_seam, water

G = 2.3                   # pier deck
FLOAT = .62               # finger float deck
SLAB = ("cbc5b8", "c5bfb2")
FASCIA = "a8a195"
SOFFIT = "77736b"
TIMBER = "7a624d"
WALE = "5f4c3d"
PILE = "5b5f60"
MONO = metal("4b5356")
CAPS = "edeee9"
FLOATS = "b9b4a8"
HULL = "7d7b75"
ALLOY = "a7adad"
HOIST = metal("2f6fa6")
BLUE = metal("4d78a8")
CREAM = "e3dcc7"
RUBBER = "2c3033"
TANK = "b9bb9f"
WHITE = "e9e8e2"
PANEL = standing_seam("c5cac9")
DARK = metal("4a5256")
SHADE = water("2b6f88")

# Deck outline from the city pier survey. West and east long edges, slip, yard end.
WEST, EAST, END, RIVER = -8.5, 16.4, 67.7, 102.6
SLIP = (-1.9, 9.1)
YARD = [(-8.6,-91.7), (16.4,-108.4)]
# Finger floats: south edge and north edge of each, from the same survey.
EAST_FLOATS = [(98.4,101.5),(85.2,88.3),(71.7,74.8),(58.8,61.9),(45.5,48.6),(32.2,35.3),(19,22.1),
               (5.6,8.7),(-7.8,-4.7),(-21,-17.9),(-34.1,-31),(-47.6,-44.5),(-60.8,-57.7),
               (-74,-70.9),(-87.3,-84.2),(-100.4,-97.3)]
WEST_FLOATS = [(98.5,101.6),(84.6,87.7),(57.7,60.8),(44,47.1),(30.6,33.3)]
BARE = 72.6               # west berth with its piles in place and no float in 2024
SHED = [(2.5,-99.8),(13.2,-106.2),(13.6,-96.4),(2.5,-96.3)]

PLACE = dict(name="NYC Ferry Homeport", at=[-73.97665,40.70375], angle=-20.8216, group="attraction",
             order=40, anchor=[4,0,8], view=[4,16,2,17.9,57,208], detail=90,
             area=[(-37,29),(-9,29),(-9,-91.5),(16.8,-108.7),(18,-101),(46,-101),(46,102),(17,103),(-37,102)],
             replace=[[(2,-100.2),(13.4,-107),(14.2,-96),(2,-95.8)]],
             clear=[[(-9,-91.4),(16.8,-108.6),(16.8,103),(-9,103)]],
             pierCut=[[(-9,-91.2),(16.45,-108.1),(16.8,103.2),(-9,103.2)],
                      [(16,-101),(46,-101),(46,102.2),(16,102.2)],
                      [(-37.5,30),(-8.2,30),(-8.2,102.2),(-37.5,102.2)]])


def deck(m):
    # The slab is one surface, divided at its construction joints up close.
    n = 13 if m.detail else 1
    low = -88.3
    for i in range(n):
        a, b = low+(END-low)*i/n, low+(END-low)*(i+1)/n
        m.quad((WEST,a,G),(EAST,a,G),(EAST,b,G),(WEST,b,G),SLAB[i%2])
    m.cap([YARD[0],YARD[1],(EAST,low),(WEST,low)],G,SLAB[1])
    for a, b in ((WEST,SLIP[0]),(SLIP[1],EAST)):
        k = 3 if m.detail else 1
        for i in range(k):
            y, z = END+(RIVER-END)*i/k, END+(RIVER-END)*(i+1)/k
            m.quad((a,y,G),(b,y,G),(b,z,G),(a,z,G),SLAB[(i+1)%2])
    for x, y in ((SLIP[0]+.8,END),(SLIP[1]-.8,END)):   # splayed corners at the head of the slip
        s = -1 if x < 3 else 1
        p = [(x,y),(x+s*.8,y),(x+s*.8,y+1.4)]
        m.cap(p if s > 0 else p[::-1],G+.01,SLAB[0])
    ring = [YARD[0],YARD[1],(EAST,RIVER),(SLIP[1],RIVER),(SLIP[1],END),(SLIP[0],END),(SLIP[0],RIVER),(WEST,RIVER)]
    m.sides(ring,G-.95,ring,G,FASCIA)
    m.cap(ring[::-1],G-.95,SOFFIT)
    m.cap(ring,.12,SHADE)
    # Pipe piles, one bent every other slab.
    step = 6.6 if m.detail else 13.2
    y = -86.
    while y < RIVER:
        xs = (WEST+1,-1.2,8.4,EAST-1) if y < END else (WEST+1,SLIP[0]-1,SLIP[1]+1,EAST-1)
        for x in xs if m.detail else (xs[0],xs[-1]):
            m.column(x,y,-.6,.38,G-.3,PILE,6 if m.detail else 4,cap=False)
        y += step
    # Timber fendering, low curbs and a short ramp to the yard.
    for x, s, y0 in ((WEST,-1,-90.5),(EAST,1,-107)):
        for z in (.75,1.75):
            if m.detail or z > 1:
                m.box(x+s*.16,(y0+RIVER)/2,z,.24,RIVER-y0,.28,WALE)
        k = 62 if m.detail else 16
        for i in range(k+1):
            m.box(x+s*.4,y0+(RIVER-y0)*i/k,-.5,.26,.32,G+.62,TIMBER,bottom=False)
        m.box(x-s*.2,(y0+RIVER)/2,G,.3,RIVER-y0-.4,.24,FASCIA,bottom=False)
    (ax,ay),(bx,by) = YARD
    length = hypot(bx-ax,by-ay)
    nx, ny = (by-ay)/length*5.5, -(bx-ax)/length*5.5
    m.quad((ax+nx,ay+ny,.08),(bx+nx,by+ny,.08),(bx,by,G),(ax,ay,G),SLAB[0])
    m.tri((ax+nx,ay+ny,.08),(ax,ay,G),(ax,ay,0),FASCIA)
    m.tri((bx+nx,by+ny,.08),(bx,by,0),(bx,by,G),FASCIA)


def monopile(m, x, y, top=5.4):
    m.column(x,y,-1,.42,top+1,MONO,8 if m.detail else 5,cap=False)
    m.column(x,y,top,.5,.5,CAPS,8 if m.detail else 5,0)


def finger(m, y0, y1, side):
    """Float, gangway and the two piles that hold the float."""
    root, tip = (17.9,43.7) if side > 0 else (-10.7,-36.4)
    cx, cy = (root+tip)/2, (y0+y1)/2
    w, d = abs(tip-root), y1-y0
    m.box(cx,cy,-.35,w,d,FLOAT+.35,HULL,top=FLOATS,bottom=False)
    # Gangway along the south edge on the east side, north edge on the west.
    gy = y0+.9 if side > 0 else y1-.9
    head = EAST if side > 0 else WEST
    foot = head+side*10
    a, b = (head,gy,G+.05), (foot,gy,FLOAT+.1)
    p, q = (a,b) if side > 0 else (b,a)
    m.quad((p[0],gy-.6,p[2]),(q[0],gy-.6,q[2]),(q[0],gy+.6,q[2]),(p[0],gy+.6,p[2]),ALLOY)
    for s in (-.6,.6):
        m.beam((a[0],gy+s,a[2]+1.05),(b[0],gy+s,b[2]+1.05),.05 if m.detail else .08,ALLOY,4 if m.detail else 3)
        if m.detail:
            m.beam((a[0],gy+s,a[2]),(b[0],gy+s,b[2]),.08,ALLOY,4)
            n = 6
            for i in range(n+1):
                t = i/n
                x, z = a[0]+(b[0]-a[0])*t, a[2]+(b[2]-a[2])*t
                m.wire((x,gy+s,z),(x,gy+s,z+1.05),.03,ALLOY)
                if i < n:
                    u = (i+1)/n
                    m.wire((x,gy+s,z),(a[0]+(b[0]-a[0])*u,gy+s,a[2]+(b[2]-a[2])*u+1.05),.025,ALLOY)
    other = y1-.2 if side > 0 else y0+.2
    monopile(m,tip+side*.7,cy)
    monopile(m,root+side*.7,other+(.55 if side > 0 else -.55))
    if m.detail:
        for t in (.45,.62,.79,.95):      # cleats on both edges
            for y in (y0+.3,y1-.3):
                m.box(root+(tip-root)*t,y,FLOAT,.5,.16,.2,DARK,bottom=False)
        m.box(cx+side*3,y0-.08,.12,w*.62,.16,.3,TIMBER,bottom=False)
        m.box(cx+side*3,y1+.08,.12,w*.62,.16,.3,TIMBER,bottom=False)


def hoist(m):
    """Blue straddle hoist parked at the head of the slip, slings empty."""
    left, right, south, north, top = -3.5, 10.7, 42.2, 55.2, G+10.2
    n = 8 if m.detail else 5
    for x in (left,right):
        m.box(x,(south+north)/2,top-1,.85,north-south+1,1,HOIST)
        m.box(x,(south+north)/2,G+1.5,.7,north-south,.75,HOIST)
        for y in (south+.4,north-.4):
            m.box(x,y,G+2.2,.75,.8,top-G-3.2,HOIST,top=False,bottom=False)
            for d in (-.85,.85):
                m.beam((x-.45,y+d,G+.8),(x+.45,y+d,G+.8),.8,RUBBER,n)
                for e in (-.46,.46):
                    ring = [(x+e,y+d+.8*py,G+.8+.8*pz) for py,pz in circle(0,0,1,n)]
                    ring = ring if e > 0 else ring[::-1]
                    for i in range(1,n-1):
                        m.tri(ring[0],ring[i],ring[i+1],RUBBER)
        if m.detail:
            m.beam((x,south+.6,G+2.3),(x,south+4,top-1),.16,HOIST,4)
            m.beam((x,north-.6,G+2.3),(x,north-4,top-1),.16,HOIST,4)
    m.box((left+right)/2,south,top,right-left+1.2,1,1,CREAM)
    m.box(left-.75,south+4,G+1.7,.8,2.2,1.7,HOIST)
    for y in (south+3.4,north-2.6):
        for x, s in ((left,1),(right,-1)):
            m.wire((x+s*.6,y,top-.6),(x+s*1.4,y,G+4.4),.045,DARK)
        xs = [left+1.4,left+3.4,(left+right)/2,right-3.4,right-1.4]
        zs = [G+4.4,G+2.7,G+2.1,G+2.7,G+4.4]
        for i in range(4):
            m.quad((xs[i],y-.18,zs[i]),(xs[i+1],y-.18,zs[i+1]),(xs[i+1],y+.18,zs[i+1]),(xs[i],y+.18,zs[i]),"d9b64c")


CONTAINERS = ["a3604f","e4e1d8",("c9b274","b9b8b1"),"66788a","5b93bb","a96352","a35d4d","ad6756","5f97bd",WHITE]

def containers(m):
    """One row of standard 40 ft boxes used as workshops and stores."""
    for i, tint in enumerate(CONTAINERS):
        y = -9.6-2.52*i
        pair = tint if isinstance(tint,tuple) else (tint,)
        w = 12.19/len(pair)
        for k, t in enumerate(pair):
            x = 5.4+(k-(len(pair)-1)/2)*w
            m.box(x,y,G+.12,w-.06,2.44,2.75,t,bottom=False)
        if m.detail:
            for s in (-1,1):          # door leaves and lock rods at both ends
                x = 5.4+s*6.13
                for d in (-.62,-.3,.3,.62):
                    m.beam((x,y+d,G+.3),(x,y+d,G+2.7),.03,ALLOY,3)
                m.box(x,y,G+.2,.05,.05,2.6,DARK,bottom=False)
    first, last = -9.6+1.22, -9.6-2.52*(len(CONTAINERS)-1)-1.22
    if m.detail:
        for i in range(20):           # pressed ribs on the two exposed long sides
            x = -.2+i*.59
            m.box(x,first+.03,G+.3,.2,.06,2.4,"8f5344",bottom=False)
            m.box(x,last-.03,G+.3,.2,.06,2.4,"d3d3cd",bottom=False)
        m.box(8.4,-12.1,G+2.87,1.2,2,.8,WHITE,bottom=False)
        m.box(3.4,-12.1,G+2.87,1.8,1.6,.9,DARK,bottom=False)
        m.box(4,-17.2,G+2.87,3,.9,.4,WHITE,bottom=False)
    # Office trailer beside the row, and a low plant enclosure at the river end.
    m.box(5.4,-36.6,G+.4,8.8,2.5,2.6,WHITE,top="d7d6cf")
    for i in range(4):
        x = 2.4+i*2
        m.quad((x-.5,-37.88,G+1.5),(x+.5,-37.88,G+1.5),(x+.5,-37.88,G+2.4),(x-.5,-37.88,G+2.4),
               room_window("5f7684",x,-37.9,1.5))
    m.box(8.4,-6.6,G,6,2.6,2.2,"7e8a90",bottom=False)
    m.box(1.8,-6.8,G,4,2,1.7,DARK,bottom=False)


def tanks(m):
    """Four long fuel vaults on a curbed pad on the downstream edge."""
    m.box(-6,-67.2,G,3.8,40.6,.3,"d2ccbf",bottom=False)
    for i in range(4):
        y = -52.2-10*i
        m.box(-5.9,y,G+.3,3,9.2,2.4,TANK,top="c4c5ab",bottom=False)
        m.box(-5.9,y+3.2,G+2.7,1.3,1.5,.45,DARK,bottom=False)
        if m.detail:
            m.column(-5.9,y+.4,G+2.7,.3,.3,DARK,8)
            m.beam((-5.1,y-3.4,G+2.7),(-5.1,y-3.4,G+4.4),.06,ALLOY,4)
            for d in (-3,0,3):
                m.box(-4.38,y+d,G+.3,.08,.22,2.4,"a5a78d",bottom=False)
    for z in (.7,1.15):
        m.beam((-7.75,-47.5,G+z),(-7.75,-87.2,G+z),.09,BLUE,4 if m.detail else 3)
    if m.detail:
        for i in range(14):
            m.box(-7.75,-47.6-i*3.04,G,.12,.12,1.2,BLUE,bottom=False)


def warehouse(m):
    """White-roofed warehouse and field office at the yard end."""
    top = G+5
    m.prism(SHED,G-.6,top,PANEL,cap=False)
    m.cap(SHED,top-.02,"f0f0ec")
    walls = m.walls(SHED)
    for w in walls:
        w.box(w.length/2,top-.3,w.length+.1,.16,.42,WHITE,out=.03)
    north, east = walls[2], walls[1]
    north.panel(3.1,G+.05,3.6,3.7,"9aa3a5")
    if m.detail:
        for i in range(5):
            north.panel(3.1,G+.7+i*.68,3.6,.05,"7d8688",.06)
        for w, s in ((north,3.1),):
            for d in (-1.95,1.95):
                w.box(s+d,G,.2,.2,3.9,DARK,out=.08)
        m.box(6.2,-99,top-.02,1,1,.35,"c6cbc9",bottom=False)
        m.column(10.4,-101.4,top-.02,.25,.6,ALLOY,8)
    north.panel(6.6,G+.05,1,2.15,DARK)
    for s in (8.2,9.8):
        north.panel(s,G+1.3,1.1,1.1,room_window("58707e",*north.pt(s,G+1.3)))
    for s in (1.8,4,6.2,8.4):
        east.panel(s,G+1.3,1.1,1.1,room_window("58707e",*east.pt(s,G+1.3)))
    m.beam((*north.xy(3.1,.05),G+4.3),(*north.xy(3.1,.5),G+4.3),.16,lit("ffdca6"),5)
    m.light(*north.xy(3.1,1),G+4,9,"ffcf94")


def stores(m):
    """Open shelter with plain crates, pallet tanks and shore power boxes."""
    m.box(6,-83,G+2.75,7.4,4.2,.16,"d9d9d3")
    for x in (2.5,9.5):
        for y in (-84.9,-81.1):
            m.box(x,y,G,.16,.16,2.75,DARK,top=False,bottom=False)
    m.box(5.4,-83,G,5,2.8,1.5,"a59f90",bottom=False)
    for i, tint in enumerate(("d8b64f","c7cbc8","b66a4b","8d9a93")):
        m.box(3.6+i*1.6,-87.2,G,1.2,1.2,1.1,tint,bottom=False)
    for i in range(9 if m.detail else 5):
        k = i if m.detail else i*2
        m.box(-6.6,22-k*2.6,G,1.2,1.1,1.25,("d6bd63","e2e4e0","e2e4e0")[k%3],bottom=False)
    if m.detail:
        for y0, y1 in EAST_FLOATS[:-1]:
            m.box(15.3,y0-1.8,G,.5,.7,1.35,WHITE,bottom=False)
            m.box(15.3,y0-1.8,G+1.35,.6,.8,.1,BLUE,bottom=False)


def lamp(m, x, y):
    """Tall pole with a cross of four area lights."""
    z = G+9
    m.column(x,y,G,.13,9,ALLOY,6 if m.detail else 4,.08,cap=False)
    if m.detail:
        m.column(x,y,G,.3,.7,FASCIA,8)
    for dx, dy in ((.62,0),(-.62,0),(0,.62),(0,-.62)):
        m.box(x+dx,y+dy,z-.1,.62,.5,.16,DARK,bottom=False)
        v = [(x+dx-.26,y+dy-.2),(x+dx-.26,y+dy+.2),(x+dx+.26,y+dy+.2),(x+dx+.26,y+dy-.2)]
        m.quad(*[(*p,z-.11) for p in v],lit("ffe6be"))
    m.light(x,y,z-.3,15,"ffd09a",True)


def build(m):
    deck(m)
    for y0, y1 in EAST_FLOATS:
        finger(m,y0,y1,1)
    for y0, y1 in WEST_FLOATS:
        finger(m,y0,y1,-1)
    monopile(m,-37.1,BARE)
    monopile(m,-11.4,BARE-1.3)
    for x in (WEST+.6,SLIP[0]-.5,SLIP[1]+.5,EAST-.6):
        monopile(m,x,RIVER+1.1,5.8)
    hoist(m)
    containers(m)
    tanks(m)
    warehouse(m)
    stores(m)
    for y0, _ in EAST_FLOATS[:-1]:
        lamp(m,15.7,y0-3.4)
    for y in (-41,-65,-88.5):
        lamp(m,-7.9,y)
