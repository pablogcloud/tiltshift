"""India Street Pier and the Greenpoint ferry landing.

A narrow concrete pier on square piles, widened in a few places for planters
and benches, with a white truss gangway down to a floating landing.

Local x runs along the pier toward Brooklyn, y toward Huron Street. Heights
are above the river.
"""
from math import atan2, hypot, pi

from art import leaf, lit, metal, pavers
from details import shrub

G = 2.6                 # pier deck
SHORE = .95            # street end
BARGE = .85             # floating landing
STAGE = 1.6             # raised platform on the landing

CONCRETE = "d2cec4"
SOFFIT = "8f8c86"
PILE = "b3aea3"
TIDE = "5f5a52"
BAND = pavers("eeeae0")
SAND = pavers("cfc4af")
PINK = pavers("beb1a7")
GRAY = pavers("c6c2b9")
BOARDS = ("d8d3c7", "c7c1b4")
STEEL = metal("a5abac")
MESH = "b3b8b8"
WHITE = metal("eef0ee")
SLAT = "7f776f"
CURB = "bdb7ab"
SOIL = "77694f"
BLACK = metal("33383b")
RUST = "57493f"
TREAD = "d9d6cc"
BANNER = "3f9fd0"

# City survey outline, turned to the pier's own axis.
OUTLINE = [(-70.46,-13.14),(-64.26,-13.14),(-64.26,-5.6),(-38.07,-5.6),(-38.07,-3.15),
           (38.61,-3.15),(38.61,-5.69),(67.54,-5.69),(67.54,3.85),(40.78,3.85),
           (40.78,6.2),(-39.1,6.2),(-39.1,3.67),(-70.46,3.67)]
# Deck paving, cut into areas that never overlap.
PAVING = [((-70.46,-13.14,-64.26,-.8),PINK), ((-70.46,-.8,-65,3.67),PINK),
          ((-64.26,-5.6,-38.07,-.8),PINK), ((-38.07,-3.15,38.61,-.8),PINK),
          ((38.61,-3.15,67.54,-.8),PINK), ((49.6,-5.69,67.54,-3.15),PINK),
          ((38.61,-5.69,49.6,-3.15),GRAY), ((-65,-.8,67.54,1.1),BAND),
          ((-65,1.1,67.54,3.67),SAND), ((40.78,3.67,67.54,3.85),SAND)]
WIDE = (-39.1,3.67,40.78,6.2)
BEDS = [(-47.8,-5.3,-38.5,-3.1), (-38.7,3.95,-33,5.8), (33,3.95,40.4,5.8),
        (-27,1.95,-11,3.4), (3,1.95,17,3.4), (60.3,-5.35,67.2,-3.1)]
WEDGES = [[(-11,1.95),(-7.5,1.95),(-11,3.4)], [(-3,3.4),(3,1.95),(3,3.4)]]
BENCHES = [(-57.1,-3.7),(-51.6,-3.7),(-52,2.7),(-47,2.7),(-41.5,2.7),(20.6,4.7),(25.4,4.7),
           (20.6,2.6),(25.4,2.6),(32.6,2.6),(45.1,2.7),(50,2.7),(57.7,2.7),(62.4,2.7),(57.2,-4)]
LAMPS = [-67.6+12.15*i for i in range(12)]
GATE = -10.8            # centre of the gangway
DOCK = (-101,-10.4)     # centre of the floating landing

PLACE = dict(name="Greenpoint Ferry Landing", at=[-73.96245,40.7315], angle=3.37,
             group="attraction", order=40, anchor=[-60,-4,6], view=[-19,-3,2,17.95,57,30], detail=90,
             area=[(-107,-22.5),(-95,-22.5),(-95,-13.3),(-64.1,-13.3),(-64.1,-5.8),(67.6,-5.8),
                   (67.6,4),(40.9,6.4),(-39.2,6.4),(-70.6,3.8),(-70.6,-9),(-95,-9),(-95,1.6),(-107,1.6)],
             clear=[[(-70.7,-13.4),(-64,-13.4),(-64,4),(-70.7,4)],
                    [(-70.7,-5.9),(67.6,-5.9),(67.6,6.4),(-70.7,6.4)]],
             pierCut=[[(-71,-13.7),(-63.7,-13.7),(-63.7,6.7),(-71,6.7)],
                      [(-63.7,-6.2),(68.2,-6.2),(68.2,6.7),(-63.7,6.7)]])


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def rect(r):
    x0,y0,x1,y1 = r
    return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]


def railing(m, path, step=2.43, tint=STEEL, h=1.1):
    """Pipe posts and handrail. The mesh is a few taut lines."""
    for a,b in zip(path,path[1:]):
        length = hypot(b[0]-a[0],b[1]-a[1])
        m.beam((*a[:2],a[2]+h),(*b[:2],b[2]+h),.045 if m.detail else .08,tint,4 if m.detail else 3)
        if m.detail:
            for k in (.12,.45,.78):
                m.wire((*a[:2],a[2]+k),(*b[:2],b[2]+k),.014,MESH if tint is STEEL else "4a4f52")
        n = max(1,round(length/(step if m.detail else step*4)))
        for i in range(n):
            x,y,z = mix(a,b,i/n)
            m.box(x,y,z,.08,.08,h,tint,bottom=False,top=False)


def deck(m):
    m.sides(OUTLINE,G-.48,OUTLINE,G,CONCRETE)
    m.cap(OUTLINE[::-1],G-.48,SOFFIT)
    for r,paint in PAVING:
        m.cap(rect(r),G,paint)
    x0,y0,x1,y1 = WIDE
    n = 72 if m.detail else 1
    for i in range(n):
        a,b = x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n
        m.cap(rect((a,y0,b,y1)),G,BOARDS[i%2])


def bents(m):
    """Flared cap beams on square piles, one bent to every half lamp bay."""
    for i in range(23):
        x = -67.6+6.075*i
        y0 = -13 if i==0 else -5.45 if x<-38.5 or x>39 else -3
        y1 = 6.05 if -38.6<x<40.3 else 3.55
        low,top = G-1.2,G-.47
        flare = min(1.2,(y1-y0)*.13)
        for s in (-1,1):
            face = [(x+s*.45,y0+flare,low),(x+s*.45,y1-flare,low),(x+s*.45,y1,top),(x+s*.45,y0,top)]
            m.quad(*(face if s>0 else face[::-1]),CONCRETE)
        m.quad((x-.45,y0+flare,low),(x+.45,y0+flare,low),(x+.45,y0,top),(x-.45,y0,top),CONCRETE)
        m.quad((x+.45,y1-flare,low),(x-.45,y1-flare,low),(x-.45,y1,top),(x+.45,y1,top),CONCRETE)
        if m.detail:
            m.quad((x-.45,y1-flare,low),(x+.45,y1-flare,low),(x+.45,y0+flare,low),(x-.45,y0+flare,low),SOFFIT)
        n = 4 if i==0 else 3 if y1-y0>8.5 else 2
        for j in range(n):
            y = y0+flare+.4+(y1-y0-2*flare-.8)*j/(n-1)
            if m.detail:
                m.box(x,y,-1.2,.62,.62,1.6,TIDE,top=False,bottom=False)
                m.box(x,y,.4,.6,.6,low-.4,PILE,top=False,bottom=False)
            else:
                m.box(x,y,-1.2,.62,.62,low+1.2,PILE,top=False,bottom=False)


def furniture(m):
    for k,r in enumerate(BEDS):
        m.prism(rect(r),G,G+.5,CURB,cap=SOIL)
        x0,y0,x1,y1 = r
        n = round((x1-x0)/.95) if m.detail else round((x1-x0)/3.2)
        for i in range(n):
            x = x0+(x1-x0)*(i+.5)/n
            y = (y0+y1)/2+((i*7+k*3)%5-2)*.13
            size = (.46+.1*((i*3+k)%4)) * (1 if m.detail else 1.25)
            shrub(m,x,y,G+.42,size,leaf(("6f9150","7f9a55","5f8a4c","8f9d5c")[(i*3+k)%4]),6 if m.detail else 4)
    for ring in WEDGES:
        m.prism(ring,G,G+.45,CURB,cap=SLAT)
    for x,y in BENCHES:
        if m.detail:
            for i in range(4):
                m.box(x,y-.42+.28*i,G+.36,3.4,.21,.08,SLAT)
            for u in (-1.35,0,1.35):
                m.box(x+u,y,G,.12,.95,.36,STEEL,top=False,bottom=False)
        else:
            m.box(x,y,G+.02,3.4,1.05,.42,SLAT,bottom=False)
    for x in LAMPS:
        lamp(m,x,1.7)


def lamp(m, x, y, h=4.35):
    """White pole under a stack of shallow louvres."""
    m.column(x,y,G,.075,h-.5,WHITE,6 if m.detail else 3,.055,cap=False)
    if m.detail:
        m.column(x,y,G,.2,.3,WHITE,6)
        m.column(x,y,G+h-.62,.13,.4,lit("fff0d2"),6,cap=False)
        for z,r in ((h-.6,.27),(h-.4,.32)):
            m.lathe(x,y,[(r,G+z),(.1,G+z+.09)],WHITE,8)
        m.lathe(x,y,[(.1,G+h-.24),(.47,G+h-.2),(.2,G+h-.04),(0,G+h)],WHITE,8)
    else:
        m.column(x,y,G+h-.55,.24,.35,lit("fff0d2"),4,cap=False)
        m.column(x,y,G+h-.2,.47,.2,WHITE,5,.1)
    m.light(x,y,G+h-.45,10.5,"ffcf96",True)


def rails(m):
    q = .22
    z = G
    railing(m,[(67.4,3.63,z),(40.56,3.63,z),(40.56,5.98,z),(-38.88,5.98,z),(-38.88,3.45,z),
               (-70.24,3.45,z),(-70.24,GATE+1.35,z)])
    # The south rail skips the open concrete platform and returns behind it.
    railing(m,[(-70.24,GATE-1.35,z),(-70.24,-12.92,z),(-64.48,-12.92,z),(-64.48,-5.38,z),
               (-38.29,-5.38,z),(-38.29,-2.93,z),(49.7,-2.93,z),(49.7,-5.47,z),(67.4,-5.47,z)])


def entrance(m):
    """Ease the deck onto the esplanade."""
    a,b = 67.54,75.8
    m.quad((a,-3,G),(b,-3,SHORE),(b,3.85,SHORE),(a,3.85,G),GRAY)
    m.tri((a,-3,SHORE-.6),(b,-3,SHORE-.6),(b,-3,SHORE),CONCRETE)
    m.quad((a,-3,SHORE-.6),(b,-3,SHORE),(b,-3,SHORE),(a,-3,G),CONCRETE)
    m.tri((b,3.85,SHORE),(b,3.85,SHORE-.6),(a,3.85,SHORE-.6),CONCRETE)
    m.quad((b,3.85,SHORE),(a,3.85,SHORE-.6),(a,3.85,G),(b,3.85,SHORE),CONCRETE)
    for y in (-2.85,3.7):
        railing(m,[(a,y,G),(b,y,SHORE)])


def gangway(m):
    a,b = -70.3,-96.2
    hi,lo = G+.06,STAGE+.08
    y0,y1 = GATE-1.15,GATE+1.15
    m.quad((b,y0,lo),(a,y0,hi),(a,y1,hi),(b,y1,lo),TREAD)
    m.quad((b,y1,lo-.18),(a,y1,hi-.18),(a,y0,hi-.18),(b,y0,lo-.18),"a9aca9")
    for y in (y0,y1):
        at = lambda t,h: (a+(b-a)*t,y,hi+(lo-hi)*t+h)
        for h,r in ((-.05,.1),(1.25,.085)):
            m.beam(at(0,h),at(1,h),r,WHITE,4)
        n = 16 if m.detail else 8
        for i in range(n):
            up = i%2
            m.beam(at(i/n,1.25*up),at((i+1)/n,1.25*(1-up)),.05,WHITE,3)
            if m.detail:
                m.beam(at(i/n,0),at(i/n,1.25),.045,WHITE,3)
        if m.detail:
            m.wire(at(0,.62),at(1,.62),.02,"dfe3e2")
    # Hinge frame, two blank banners and the ticket machines at the head.
    for y in (y0-.25,y1+.25):
        m.box(-69.9,y,G,.16,.16,2.35,STEEL,bottom=False)
    m.box(-69.9,GATE,G+2.35,.16,2.96,.16,STEEL)
    for y in (-8.2,-12.6):
        m.column(-69.75,y,G,.06,5.7,STEEL,5 if m.detail else 3)
        m.box(-69.75,y+.52,G+3.3,.05,.86,2.25,BANNER)
    for y in (-4.4,-5.7):
        m.box(-69.6,y,G,.62,.85,1.75,metal("dfe3e4"),bottom=False)
        m.quad(*[(-69.27,y+u,G+v) for u,v in ((-.3,.95),(.3,.95),(.3,1.5),(-.3,1.5))],lit("a9d4e4"))
    m.light(-69,GATE,G+2.3,6,"ffe0b0")


def landing(m):
    cx,cy = DOCK
    w,d = 11,22.7
    m.box(cx,cy,-.5,w,d,BARGE+.5,BLACK,top="8c8f8e",bottom=False)
    m.box(cx+1.1,GATE,BARGE,7.6,6.6,STAGE-BARGE,metal("6f7678"),top="a7adae",bottom=False)
    for s in (-1,1):
        # One boarding ramp to each end, slightly off the centre line.
        x = cx+(.9 if s<0 else -1)
        y0,y1 = GATE+s*3.3,cy+s*(d/2+.6)
        for u,r in ((-1.05,.07),(1.05,.07)):
            m.beam((x+u,y0,STAGE+1),(x+u,y1,BARGE+1.55),r,WHITE,4 if m.detail else 3)
            if m.detail:
                m.wire((x+u,y0,STAGE+.5),(x+u,y1,BARGE+1.05),.025,"dfe3e2")
                for i in range(6):
                    p,q = mix((x+u,y0,STAGE+.05),(x+u,y1,BARGE+.6),i/5),mix((x+u,y0,STAGE+1),(x+u,y1,BARGE+1.55),i/5)
                    m.beam(p,q,.04,WHITE,3)
        ramp = [(x-1.05,y0,STAGE+.04),(x+1.05,y0,STAGE+.04),(x+1.05,y1,BARGE+.6),(x-1.05,y1,BARGE+.6)]
        m.quad(*(ramp if s>0 else ramp[::-1]),TREAD)
        under = [(a,b,c-.16) for a,b,c in ramp]
        m.quad(*(under[::-1] if s>0 else under),"8b8f8e")
        # Lifting frame above the ramp.
        for u in (-1.45,1.45):
            m.box(x+u,cy+s*8.7,BARGE,.26,.26,3.4,BLACK,bottom=False)
        m.box(x,cy+s*8.7,BARGE+3.4,3.3,.3,.26,BLACK)
        # Stout pipe fenders stand in a shallow curve on both sides of the bow.
        for side in (-1,1):
            n = 5 if m.detail else 3
            for i in range(n):
                t = i/(n-1)
                px = x+side*(1.75+t*(2.5))
                m.column(px,cy+s*(d/2+.32+.5*t*t),-.9,.3 if m.detail else .42,3.6,RUST,6 if m.detail else 4,cap="46403a")
    # Tall guide piles in their collars.
    for x,y in ((cx-6.3,cy+6.9),(cx+6.3,cy+6.9),(cx-6.3,cy-6.9),(cx+6.3,cy-6.9)):
        m.column(x,y,-1.2,.44,7.6,RUST,8 if m.detail else 5,cap="46403a")
        m.box(x-(.5 if x>cx else -.5),y,BARGE-.1,1.5,1.5,.35,BLACK)
    e = .25
    for s in (-1,1):
        far = cy+s*(d/2-1.1)
        railing(m,[(cx-w/2+e,GATE,BARGE),(cx-w/2+e,far,BARGE)],tint=BLACK)
        railing(m,[(cx+w/2-e,GATE+s*3.4,BARGE),(cx+w/2-e,far,BARGE)],tint=BLACK)
    if m.detail:
        for x,y in ((cx-4.2,cy+5),(cx+4,cy-6.2),(cx-3.8,cy-7)):
            m.box(x,y,BARGE,1,.7,.8,metal("8a4038" if y>cy else "9aa1a1"),bottom=False)
    for s in (-1,1):
        x,y = cx+3.9,cy+s*5
        m.column(x,y,BARGE,.05,2.9,BLACK,4,cap=False)
        m.box(x,y,BARGE+2.85,.3,.3,.18,lit("ffe6bd"))
        m.light(x,y,BARGE+2.7,7,"ffd9a0",True)


def build(m):
    deck(m)
    bents(m)
    furniture(m)
    rails(m)
    entrance(m)
    gangway(m)
    landing(m)
