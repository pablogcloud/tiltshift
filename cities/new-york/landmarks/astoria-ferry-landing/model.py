"""Astoria ferry landing in Hallets Cove. A moored steel barge under an arched
white membrane canopy, joined to the esplanade by an aluminum gangway.

Local x runs along the barge (downstream end negative), y toward the shore.
Heights are above the river at the barge. The map's water
climbs about .6 m between there and the shore.
"""
from math import atan2, hypot
from art import clear_glass, lit, metal, pavers, water

DECK = 1.5              # lowered from about 2.1 m to suit the map's flat shore
SHORE = .75             # esplanade edge as the map draws it
L, W = 13.72, 5.35      # half length and half width
GX, GW, HEAD = -.7, 1.5, 29.5   # gangway center, half width, bulkhead line

HULL = "969d9c"
PLATE = "b3b5b0"
FENDER = metal("8e9896")
STEEL = metal("b4bcbc")
ALUM = metal("c5cac9")
TREAD = "cdbfa6"
RAMP = "d8b968"
PAVE = pavers("d3cdc2")
PILE = "4b4442"
WHITE = "e5e8e4"
SEAM = "cfd4d1"
SHADE = water("2f8fb4")   # river under the gangway, where the survey pier was
UNDER = "dcdcd2"
DARK = metal("3b464d")
BLUE = "2b4a73"

X0, BAY, BAYS = 12.2, 3.05, 8           # canopy half length, rib spacing
Y0, Y1 = -5.05, 4.15                    # river and shore eaves

PLACE = dict(name="Astoria Ferry Landing", at=[-73.935695, 40.771719], angle=-22.35,
             group="attraction", order=60, anchor=[0,0,9], view=[-.5,8,2,19.35,58,-52], detail=60,
             area=[(-15.5,-8),(15.5,-8),(15.5,5.6),(1.2,5.6),(1.2,31.5),(-2.6,31.5),(-2.6,5.6),(-15.5,5.6)],
             pierCut=[[(-15,-6.5),(15,-6.5),(15,6.2),(-15,6.2)],
                      [(-3.4,5.5),(2,5.5),(2,31),(-3.4,31)]])


def arch(y):
    t = (y-(Y0+Y1)/2)/((Y1-Y0)/2)
    return DECK+3.65+1.55*(1-t*t)


def canopy(m):
    n = 8 if m.detail else 6
    ys = [Y0+(Y1-Y0)*i/n for i in range(n+1)]
    xs = []
    for i in range(BAYS):
        xs += [(-X0+BAY*i,0),(-X0+BAY*(i+.5),.1)] if m.detail else [(-X0+BAY*i,0)]
    xs.append((X0,0))
    # The membrane dips a little between ribs. Both faces are drawn.
    for (xa,da),(xb,db) in zip(xs,xs[1:]):
        for p,q in zip(ys,ys[1:]):
            a,b,c,d = (xa,p,arch(p)-da),(xb,p,arch(p)-db),(xb,q,arch(q)-db),(xa,q,arch(q)-da)
            m.quad(a,b,c,d,WHITE)
            m.quad(*[(x,y,z-.05) for x,y,z in (d,c,b,a)],UNDER)
    ribs = range(BAYS+1) if m.detail else (0,BAYS)
    for i in ribs:
        x = -X0+BAY*i
        end = i in (0,BAYS)
        path = [(x,y,arch(y)-(.03 if end else .13)) for y in ys]
        m.rail(path,.085 if end else .06,STEEL,5 if m.detail else 3)
        if m.detail and not end:
            for p,q in zip(ys,ys[1:]):
                m.quad((x-.05,p,arch(p)+.03),(x+.05,p,arch(p)+.03),(x+.05,q,arch(q)+.03),(x-.05,q,arch(q)+.03),SEAM)
    for y in (Y0,Y1):
        m.beam((-X0,y,arch(y)-.03),(X0,y,arch(y)-.03),.085,STEEL,5 if m.detail else 3)
    # Leaning columns fork into four struts that reach alternate ribs.
    for x in (-9.15,-3.05,3.05,9.15):
        for y,lean,outer,inner in ((-2.5,.35,-4.6,-.75),(2.05,-.35,3.75,-.15)):
            fork = (x,y,DECK+2.7)
            m.beam((x,y+lean,DECK),fork,.13,STEEL,7 if m.detail else 4)
            for s in (-1,1):
                for t in (outer,inner):
                    if m.detail or s*x < 0 or abs(x) > 6:
                        m.beam(fork,(x+s*(BAY-.02),t,arch(t)-.14),.075,STEEL,5 if m.detail else 3)
            if m.detail:
                m.column(x,y,DECK+2.5,.19,.09,STEEL,8)
                m.box(x,y+(.3 if y<0 else -.3),DECK+2.56,.62,.24,.08,lit("fff1d2"))
    for x in (-9.15,-3.05,3.05,9.15):
        m.light(x,-3,DECK+2.45,7,"ffd9a0",True)


def truss(m, a, b, low, high, panels, r=.055):
    """Open side panel between two plan points. low and high are z at each end."""
    n = 4 if m.detail else 3
    def pt(t,k):
        z0,z1 = low[0]+(low[1]-low[0])*t, high[0]+(high[1]-high[0])*t
        return a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, z0+(z1-z0)*k
    for k in (0,1):
        m.beam(pt(0,k),pt(1,k),r*1.25,ALUM,n)
    count = panels if m.detail else max(1,panels//2)
    for i in range(count+1):
        if m.detail or i in (0,count):
            m.beam(pt(i/count,0),pt(i/count,1),r,ALUM,n)
        if i < count:
            m.beam(pt(i/count,i%2),pt((i+1)/count,1-i%2),r*.8,ALUM,n)


def railing(m, a, b):
    truss(m,a,b,(DECK+.12,)*2,(DECK+1.12,)*2,max(2,round(hypot(b[0]-a[0],b[1]-a[1])/1.5)),.04)
    if m.detail:
        for h in (.4,.68):
            m.wire((*a,DECK+h),(*b,DECK+h),.014,"b7bebd")


def barge(m):
    m.box(0,0,-.8,2*L,2*W,DECK+.8,HULL,top=PLATE,bottom=False)
    if m.detail:
        # Rub rail around the deck edge.
        for y in (-W-.05,W+.05):
            m.box(0,y,DECK-.26,2*L+.2,.1,.2,"7d8584")
        for x in (-L-.05,L+.05):
            m.box(x,0,DECK-.26,.1,2*W,.2,"7d8584")
    # Four mooring piles in collars off the two ends.
    for s in (-1,1):
        for y in (3.6,-3.4):
            x = s*(L+.95)
            m.column(x,y,-1.5,.45,DECK+1.5+5.2,PILE,14 if m.detail else 8)
            if m.detail:
                for d in (-.62,.62):
                    m.box(x-s*.12,y+d,DECK-.35,1.75,.26,.42,FENDER)
                    m.beam((s*L,y+d,DECK-1.05),(x+s*.3,y+d,DECK-.3),.08,FENDER,4)
                m.box(x+s*.62,y,DECK-.35,.26,1,.42,FENDER)
            else:
                m.box(x-s*.05,y,DECK-.35,1.6,1.5,.42,FENDER)
    railing(m,(-L+.2,-1.9),(-L+.2,W-.2))
    railing(m,(L-.2,-1.9),(L-.2,W-.2))
    railing(m,(-L+.2,W-.2),(GX-GW-.1,W-.2))
    railing(m,(GX+GW+.1,W-.2),(L-.2,W-.2))
    railing(m,(-6.6,-W+.2),(5.6,-W+.2))


def berths(m):
    for x in (-9.6,8.8):
        # Boarding ramp for the bow, between two flared guide fenders.
        m.box(x,-W-.75,DECK-.12,2.3,2.1,.2,"8d8f88",top=RAMP)
        for s in (-1,1):
            a,b = (x+s*1.65,-W),(x+s*3.1,-W-2)
            truss(m,a,b,(.45,.45),(DECK+1.5,DECK+1.5),2,.1)
            m.box(*b,.4,.3,.34,DECK+1.25,FENDER,atan2(b[1]-a[1],b[0]-a[0]))
            m.box(x+s*1.45,-W+.35,DECK,.26,.26,1.9,FENDER,bottom=False)
            if m.detail:
                m.beam((a[0],a[1],DECK-.25),(b[0],b[1],DECK-.25),.09,FENDER,4)
                m.beam((x+s*1.15,-W-1.75,DECK+.95),(x+s*1.15,-W+.3,DECK+.95),.035,ALUM,4)


def gangway(m):
    near = 3.9
    rise = lambda y: DECK+.2-.12*(y-near)/(HEAD-near)
    a,b = rise(near),rise(HEAD+.3)
    x0,x1,y0,y1 = GX-GW,GX+GW,near,HEAD+.3
    m.quad((-2.75,11.6,.44),(1.3,11.6,.44),(1.3,HEAD,.86),(-2.75,HEAD,.86),SHADE)
    m.quad((x0,y0,a),(x1,y0,a),(x1,y1,b),(x0,y1,b),TREAD)
    m.quad((x0,y1,b-.16),(x1,y1,b-.16),(x1,y0,a-.16),(x0,y0,a-.16),"7f8685")
    for x in (x0,x1):
        truss(m,(x,y0),(x,y1),(a-.12,b-.12),(a+1.2,b+1.2),16,.06)
        if m.detail:
            k = .16 if x==x0 else -.16
            m.beam((x+k,y0,a+.88),(x+k,y1,b+.88),.03,STEEL,4)
    m.quad((x0,y0-.9,DECK+.02),(x1,y0-.9,DECK+.02),(x1,y0,a),(x0,y0,a),PLATE)
    # Paved landing that eases the gangway down to the map's path.
    z0,y2,z1 = b-.02,HEAD+4.2,SHORE+.17
    p,q = (x0-.55,x1+.55)
    m.quad((p,y1-.6,z0),(q,y1-.6,z0),(q,y2,z1),(p,y2,z1),PAVE)
    for x,flip in ((p,1),(q,0)):
        face = [(x,y1-.6,-.4),(x,y2,-.4),(x,y2,z1),(x,y1-.6,z0)]
        m.quad(*(face[::-1] if flip else face),HULL)
    m.quad((p,y1-.6,-.6),(q,y1-.6,-.6),(q,y1-.6,z0),(p,y1-.6,z0),HULL)


def gate(m):
    # Plain dark frames on the esplanade with the open entrance between them.
    for x in (GX-GW-.3,GX+GW+.3):
        for y in (HEAD+.35,HEAD+2.35):
            m.box(x,y,SHORE-.3,.2,.2,3.75,DARK,bottom=False)
        m.box(x,HEAD+1.35,SHORE+3.45,.26,2.3,.16,DARK)
        m.box(x,HEAD+1.35,SHORE+1.1,.08,1.8,1.15,DARK)
        m.box(x,HEAD-.1,-.6,.42,.5,1.7,FENDER)
        m.light(x,HEAD+1.35,SHORE+3.3,6,"ffd9a0",True)
        if m.detail:
            m.box(x,HEAD+1.35,SHORE+3.39,.16,1.5,.06,lit("fff1d2"))
            m.beam((x,HEAD+.35,SHORE+2.6),(x,HEAD+2.35,SHORE+2.6),.05,DARK,4)


def waiting(m):
    if not m.detail:
        m.box(-5.6,1.2,DECK+.35,.08,3.4,1.9,clear_glass("a9cfd8"))
        m.box(4.2,1.2,DECK+.35,.08,3.4,1.9,clear_glass("a9cfd8"))
        return
    # Glazed windbreaks, backless benches and unlettered ticket machines.
    for x in (-5.6,4.2):
        for y in (-.5,1.2,2.9):
            m.box(x,y,DECK,.1,.1,2.35,STEEL,bottom=False)
        m.box(x,1.2,DECK+2.3,.12,3.5,.1,STEEL)
        for y in (.35,2.05):
            m.box(x,y,DECK+.35,.05,1.55,1.85,clear_glass("a9cfd8"))
    for x in (-8.6,-7,6,7.6,9.2):
        m.box(x,3.1,DECK+.42,1.35,.48,.08,"b9a184")
        for s in (-.45,.45):
            m.box(x+s,3.1,DECK,.08,.4,.42,STEEL,bottom=False)
    for x in (2,2.9):
        m.box(x,3.4,DECK,.6,.5,1.65,BLUE,bottom=False)
        m.box(x,3.13,DECK+1,.4,.03,.38,"9fb3c4")


def build(m):
    barge(m)
    berths(m)
    gangway(m)
    gate(m)
    canopy(m)
    waiting(m)
