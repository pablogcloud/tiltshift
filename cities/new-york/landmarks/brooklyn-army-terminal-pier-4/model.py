"""Brooklyn Army Terminal Pier 4. A quarter-mile concrete finger pier with a
fenced public walk along one side, and the ferry landing beside its root.

Local x runs along the pier toward the shore, y toward the northeast side.
Heights are above the river. City pier records give every deck outline.
The map's shore is lower than the real one and its water rises near the bank,
so the decks sit a little closer together than surveyed to meet both.
"""
from math import cos, pi, sin
from art import circle, glass, leaf, lit, metal, pavers, water
from details import shrub

G = 1.8                 # pier deck, surveyed at 1.99
BARGE = 1.42            # floating landing, surveyed at .89
W, E, S, N = -187.5, 205.9, -15, 30.6      # pier deck
FENCE = 23.8            # between the parking deck and the public walk
END = -175              # and the open end of the pier

DECK = pavers("cbc3b4")
WALK = pavers("bdb8ad")
EDGE = "b9b2a4"
UNDER = "7b766d"
PILE = "5e5a54"
JOINT = "8b8478"
BLUE = "2d6fc4"
MESH = "4480cc"
JERSEY = "d6d0c3"
YELLOW = "e8bd3c"
LINE = "eeeae0"
POLE = metal("cfd4d4")
BELL = "2f6b58"
STEEL = metal("b9c0c2")
HULL = "aeb3b2"
BLACK = "2f3336"
MONO = "4b4a49"         # steel guide piles
ROOF = "f3f3ef"
POT = "b8583a"
SHADE = water("2f7f9b")
LAMPS = [169-45*i for i in range(8)]


def railing(m, path, gap=2.95, tint=BLUE, mesh=MESH, h=1.12):
    """Posts and rails with one sheet per straight run standing for the mesh."""
    for a,b in zip(path,path[1:]):
        dx,dy,dz = (q-p for p,q in zip(a,b))
        length = (dx*dx+dy*dy)**.5
        def at(t,z):
            return a[0]+dx*t, a[1]+dy*t, a[2]+dz*t+z
        m.beam(at(0,h),at(1,h),.055 if m.detail else .1,tint,4 if m.detail else 3)
        if mesh:
            q = (at(0,.14),at(1,.14),at(1,h-.17),at(0,h-.17))
            m.quad(*q,mesh)
            m.quad(*q[::-1],mesh)
        if not m.detail:
            continue
        m.beam(at(0,.12),at(1,.12),.035,tint,3)
        n = max(1,round(length/gap))
        for i in range(n+1):
            x,y,z = at(i/n,0)
            m.box(x,y,z,.1,.1,h,tint,top=False,bottom=False)


def jersey(m, x0, y0, x1, y1, tint=JERSEY, h=.84):
    """Straight run of sloped concrete barrier, parallel to an axis."""
    k,t = .3,.1
    if abs(x1-x0)>abs(y1-y0):
        lo,hi = sorted((x0,x1))
        ring = [(lo,y0-k),(hi,y0-k),(hi,y0+k),(lo,y0+k)]
        top = [(lo,y0-t),(hi,y0-t),(hi,y0+t),(lo,y0+t)]
    else:
        lo,hi = sorted((y0,y1))
        ring = [(x0-k,lo),(x0+k,lo),(x0+k,hi),(x0-k,hi)]
        top = [(x0-t,lo),(x0+t,lo),(x0+t,hi),(x0-t,hi)]
    m.prism(ring,G,G+h,tint,roof=top)


def lamp(m, x, y, inward):
    """Shepherd's crook with a green bell, reaching over the deck."""
    n = 6 if m.detail else 4
    m.column(x,y,G,.3,.55,POLE,n)
    m.column(x,y,G+.5,.11 if m.detail else .15,7.3,POLE,n,.075 if m.detail else .12,cap=False)
    k,r = (7 if m.detail else 3), 1.05
    path = [(x,y+inward*(r-r*cos(pi*i/k)),G+7.8+r*sin(pi*i/k)) for i in range(k+1)]
    m.rail(path,.07 if m.detail else .11,POLE,4 if m.detail else 3)
    hx,hy,hz = path[-1]
    if m.detail:
        m.lathe(hx,hy,[(.36,hz-.75),(.3,hz-.45),(.13,hz-.2),(.09,hz+.1)],BELL,8)
        m.column(hx,hy,hz-.86,.2,.12,lit("ffe3b0"),6)
    else:
        m.column(hx,hy,hz-.75,.38,.8,BELL,4,.1)
    m.light(hx,hy,hz-.95,15,"ffc987",True)


def pier(m):
    ring = [(W,S),(E,S),(E,N),(W,N)]
    m.quad((W+1.6,S+1.6,.14),(E-.4,S+1.6,.14),(E-.4,N-1.6,.14),(W+1.6,N-1.6,.14),SHADE)
    m.sides(ring,G-.75,ring,G,EDGE)
    m.cap(ring[::-1],G-.75,UNDER)
    # One surface each for the parking deck, the walk and the open end.
    m.quad((END,S,G),(E,S,G),(E,FENCE,G),(END,FENCE,G),DECK)
    m.quad((END,FENCE,G),(E,FENCE,G),(E,N,G),(END,N,G),WALK)
    m.quad((W,S,G),(END,S,G),(END,N,G),(W,N,G),WALK)
    # The shore end slopes to the street.
    m.quad((E,S,G),(E+4.6,S,1.2),(E+4.6,N,1.13),(E,N,G),"b4b1a9")
    m.tri((E+4.6,N,1.13),(E,N,.6),(E,N,G),EDGE)
    step = 7.85 if m.detail else 31.4
    for i in range(int((E-W-4)/step)+1):
        x = W+2+step*i
        for y,s in ((S+.9,-1),(N-.9,1)):
            m.column(x,y,-1.2,.38,G+.4,PILE,6 if m.detail else 4,cap=False)
            if m.detail:
                m.box(x,y+s*.5,G-1.35,1.1,1.1,.75,EDGE,top=False)
    if m.detail:
        for x in (-140,-95,-50,-5,40,85,130):
            m.quad((x-.07,S+.3,G+.025),(x+.07,S+.3,G+.025),(x+.07,N-.3,G+.025),(x-.07,N-.3,G+.025),JOINT)
    # Stalls along both sides and a double row with wheel stops in the middle.
    gaps = ((-112,-105),(-32,-22),(56,63))
    for i in range(106 if m.detail else 0):
        x = -160+2.75*i
        if any(a<x<b for a,b in gaps):
            continue
        for y,d in ((-13.9,4.9),(-.9,4.7),(5.5,4.7),(18.2,4.8)):
            m.quad((x-.06,y,G+.03),(x+.06,y,G+.03),(x+.06,y+d,G+.03),(x-.06,y+d,G+.03),LINE)
        for y in (4.1,5.2):
            m.box(x+1.37,y,G,1.8,.2,.15,"77736b",bottom=False)
    # Hatched crossings where the middle rows break.
    if m.detail:
        for a,b in gaps:
            for x in (a+.6,b-1.8):
                for j in range(9):
                    y = -.8+1.24*j
                    m.quad((x,y,G+.03),(x+1.7,y+.5,G+.03),(x+1.7,y+.72,G+.03),(x,y+.22,G+.03),LINE)


def edges_and_lamps(m):
    railing(m,[(E,S+.15,G),(W+.15,S+.15,G),(W+.15,N-.15,G),(E,N-.15,G)])
    # Barrier and blue fence keep the walk apart from the cars.
    for a,b in ((END,121),(127,187)):
        jersey(m,a,FENCE-.45,b,FENCE-.45)
        railing(m,[(a,FENCE,G),(b,FENCE,G)])
    railing(m,[(187,FENCE,G),(187,18.4,G),(202,18.4,G)])
    jersey(m,END,S+1.1,150,S+1.1)
    jersey(m,END,S+1.5,END,1.5)
    jersey(m,END,5,END,FENCE-.8)
    # Low curb on the outer edge of the walk near the shore.
    m.box(105,N-.95,G,190,.35,.28,"ddd5c1",bottom=False)
    for x in LAMPS:
        lamp(m,x,S+.55,1)
        lamp(m,x,N-.5,-1)
    # Red markers on piles off both outer corners.
    for x,y in ((-190.4,-20.5),(-189.6,35.8)):
        n = 10 if m.detail else 6
        m.column(x,y,-1.2,.45,4.4,MONO,n,cap=False)
        m.column(x,y,3.2,.8,1.5,"b8402f",n)
        m.column(x,y,4.7,.28,.45,BLACK,n)
        m.column(x,y,5.15,.17,.3,lit("ff5a45"),6)
        m.light(x,y,5.3,6,"ff6a50",True)
    # Old fender piles outside the southwest rail.
    for i in range(10 if m.detail else 5):
        x = 71+(5.6 if m.detail else 11.2)*i
        m.column(x,S-1.05,-1.2,.38,5.1+.9*(i*7%4)/3,PILE,7 if m.detail else 4)


def bench(m, x, y):
    if not m.detail:
        return
    for s in (-.75,.75):
        m.box(x+s,y,G,.09,.4,.42,BLUE,bottom=False)
    m.box(x,y,G+.42,2,.5,.07,BLUE)
    m.box(x,y-.24,G+.55,2,.06,.38,BLUE)


def car(m, x, y, tint, flip=1):
    z = G+.05
    m.box(x,y,z+.25,1.8,4.4,.55,tint,bottom=False)
    base = [(x-.84,y-1.3*flip-.15),(x+.84,y-1.3*flip-.15),(x+.84,y+1.3),(x-.84,y+1.3)]
    if flip<0:
        base = [(x-.84,y-1.3),(x+.84,y-1.3),(x+.84,y+1.45),(x-.84,y+1.45)]
    roof = [(x+(a-x)*.8,y+(b-y)*.62) for a,b in base]
    if m.detail:
        m.prism(base,z+.8,z+1.38,glass("34414b"),cap=tint,roof=roof)
        for v in (-1.4,1.4):
            m.box(x,y+v,z-.04,1.84,.62,.5,BLACK,top=False,bottom=False)
    else:
        m.prism(base,z+.8,z+1.38,"4c5860",cap=tint,roof=roof)


def umbrella(m, x, y, tint):
    m.column(x,y,G,.05,2.2,STEEL,4,cap=False)
    n = 8 if m.detail else 5
    m.lathe(x,y,[(1.35,G+2.05),(0,G+2.65)],tint,n)
    m.cap(circle(x,y,1.35,n)[::-1],G+2.05,tint)
    m.column(x,y,G+.7,.55,.06,"d8d3c6",n)
    if m.detail:
        for s in (-1,1):
            m.box(x,y+s*.95,G+.4,1.1,.3,.07,"d8d3c6")


def on_deck(m):
    for i,(y,tint) in enumerate(((-7.5,"c9473c"),(-3,"d3a65c"),(3,"4d78b4"),(9,"c9473c"),
                                 (14,"51635f"),(18.5,"d3a65c"))):
        umbrella(m,-180.4-.5*(i%2),y,tint)
    for y in (-10,18.5):
        m.box(-177.3,y,G,.5,7.5,.45,"a7a59f",bottom=False)
    for x in (-168,-160,-152,-120,-84,-30,6,52,96,140):
        bench(m,x,FENCE+.75)
    # Cars gather at the shore end.
    paint = ("e9eae8","3d4650","a23a35","bfc4c6","28333d","e9eae8","56697c")
    lots = [(145,-11.4),(142.3,-11.4),(136.8,-11.4),(134,-11.4),(120.3,-11.4),(128.5,1.7),(125.8,1.7),
            (117.5,1.7),(109.3,1.7),(128.5,8),(123,8),(120.3,8),(114.8,8),(101,8),(87.3,20.6),
            (32.3,20.6),(-14.5,20.6),(-66.7,1.7),(-118.9,20.6),(-149.2,-11.4),(-152,8)]
    for i,(x,y) in enumerate(lots):
        car(m,x,y,paint[i*3%7],1 if i%3 else -1)
    # Forecourt by the ferry: lockers, bike dock, planters and barriers.
    for y in (-10,-5.6):
        m.box(183.5,y,G,3.4,1.9,2.35,"39406f",top=ROOF,bottom=False)
        m.box(183.5,y,G+2.35,3.7,2.2,.12,ROOF)
    for i in range(7):
        x,y = 175.2,-11.6+2.8*i
        r = .72+.13*(i%3)
        m.column(x,y,G,r*.82,.75,POT,8 if m.detail else 5,r,cap="5e4a3a")
        shrub(m,x,y,G+.62,r*(1.05+.2*(i%2)),leaf(("5f8f45","7d4a43","6d9a4c")[i%3]),6 if m.detail else 4)
    if m.detail:
        for y in (.2,3):
            m.box(187,y,G,11,.32,.12,"8d9194",bottom=False)
            for i in range(13):
                x = 182+.82*i
                m.box(x,y,G+.32,.08,1.6,.42,"2f6fb8",bottom=False)
                m.box(x,y+.5,G+.74,.4,.08,.28,BLACK,bottom=False)
    else:
        m.box(187,1.6,G,11,4.2,.7,"456f9e",bottom=False)
    jersey(m,177.5,5.9,197.5,5.9)
    jersey(m,198.2,-.5,198.2,5.6)
    jersey(m,198.2,6,198.2,12.4,YELLOW)
    jersey(m,203.4,20,203.4,28.6,YELLOW)
    for i in range(9 if m.detail else 0):
        y = 7+1.2*i
        m.quad((201.2,y,G+.03),(204.6,y,G+.03),(204.6,y+.5,G+.03),(201.2,y+.5,G+.03),"d9d04e")


def truss(m, a, b, h=1.25, n=9):
    """Side of an aluminium gangway."""
    def at(t,z):
        return tuple(p+(q-p)*t for p,q in zip(a,b))[:2]+(a[2]+(b[2]-a[2])*t+z,)
    for z in (0,h):
        m.beam(at(0,z),at(1,z),.08,STEEL,4)
    for i in range(n if m.detail else 0):
        m.beam(at(i/n,0 if i%2 else h),at((i+1)/n,h if i%2 else 0),.05,STEEL,3)
        m.beam(at(i/n,0),at(i/n,h),.04,STEEL,3)


def landing(m):
    x0,x1,y0,y1 = 175.35,186.15,-49.3,-21.75
    m.box((x0+x1)/2,(y0+y1)/2,-.6,x1-x0,y1-y0,BARGE+.6,HULL,top=pavers("9fa5a5"),bottom=False)
    g0,g1 = -37.2,-33.9
    m.quad((x1-3,g0,BARGE+.12),(E,g0,G+.02),(E,g1,G+.02),(x1-3,g1,BARGE+.12),"a3a7a5")
    m.quad((x1-3,g1,BARGE-.08),(E,g1,G-.2),(E,g0,G-.2),(x1-3,g0,BARGE-.08),UNDER)
    for y in (g0,g1):
        truss(m,(x1-3,y,BARGE+.1),(E,y,G))
    z = BARGE
    gray = dict(tint=STEEL,mesh=None,gap=1.6)
    railing(m,[(x1-.2,g1+.3,z),(x1-.2,y1-.2,z),(x0+.3,y1-.2,z),(x0+.3,-25.6,z)],**gray)
    railing(m,[(x1-.2,g0-.3,z),(x1-.2,y0+.2,z),(x0+.3,y0+.2,z),(x0+.3,-44.6,z)],**gray)
    railing(m,[(x0+.3,-29,z),(x0+.3,-41.2,z)],**gray)
    # Two boarding ramps rise toward the bay between dark fenders.
    for y in (-27.3,-42.9):
        m.quad((x0-.6,y+1.1,z+1),(x0-.6,y-1.1,z+1),(x0+7,y-1.1,z+.06),(x0+7,y+1.1,z+.06),"c5a987")
        m.quad((x0-.6,y-1.1,z+.85),(x0-.6,y+1.1,z+.85),(x0+7,y+1.1,z+.02),(x0+7,y-1.1,z+.02),UNDER)
        for s in (-1,1):
            truss(m,(x0-.6,y+s*1.15,z+.95),(x0+7,y+s*1.15,z+.05),1.1,6)
            m.box(x0-.55,y+s*2.1,-.5,1,1.5,z+1.9,BLACK)
            if m.detail:
                for v in (-.4,.4):
                    m.box(x0-1.07,y+s*2.1+v,-.3,.06,.22,z+1.6,"e8e8e2",bottom=False)
    for x,y in ((x1-1.2,-30.5),(x0+1.2,-35.1),(x1-1.2,-47)):
        for s in (-.7,.7):
            m.box(x,y+s,z,.14,.14,3.4,BLACK,bottom=False)
        m.box(x,y,z+3.4,.18,1.6,.16,BLACK)
        m.light(x,y,z+3.2,7,"ffe0ac",True)
    m.box(x1-1.1,-24.4,z,.9,1.6,1.7,"b5a78e",bottom=False)
    # Steel spuds that hold the barge, then the sleeved piles off the slip.
    n = 10 if m.detail else 6
    for x,y in ((x1+.9,-24.6),(x1+.9,-46.4),(178.6,y1+.95),(178.6,y0-.95)):
        m.column(x,y,-1.2,.55,8.5,MONO,n)
        if m.detail:
            inside = abs(x-x1)<1.5
            m.box(x-(.75 if inside else 0),y+(0 if inside else (-.7 if y>-30 else .7)),z-.15,1.8,1.8,.18,STEEL)
    for x,y in ((152.5,-18.4),(164,-18.4),(152.5,-34),(164,-34)):
        m.column(x,y,-1.2,.92,4.2,MONO,n)
        m.column(x,y,3,.56,5.2,MONO,n)


def canopy(m):
    """Folded white roof over the waiting area on the bulkhead."""
    # Plan from the narrow end by the pier to the broad end past the gangway.
    rows = [(-18.2,204.8,209.4,3.55,3.75),(-29.5,204.8,212.8,3.3,3.8),(-41.4,204.8,215.8,4.3,5)]
    for (ya,a0,a1,za,zb),(yb,b0,b1,zc,zd) in zip(rows,rows[1:]):
        top = [(a0,ya,G+za),(b0,yb,G+zc),(b1,yb,G+zd),(a1,ya,G+zb)]
        t = .42
        m.quad(*top,ROOF)
        m.quad(*[(x,y,z-t) for x,y,z in top[::-1]],"e6e6e0")
        for p,q in ((top[1],top[0]),(top[3],top[2])):
            m.quad((*p[:2],p[2]-t),(*q[:2],q[2]-t),q,p,BLACK)
    for (y,a,b,za,zb),s in ((rows[0],1),(rows[-1],-1)):
        p,q = ((b,y,G+zb),(a,y,G+za)) if s>0 else ((a,y,G+za),(b,y,G+zb))
        m.quad((*p[:2],p[2]-.42),(*q[:2],q[2]-.42),q,p,BLACK)
    for y,za,zb,b in ((-19.6,3.5,3.7,208.6),(-24.5,3.4,3.7,210),(-29.5,3.3,3.75,211.4),
                      (-38.8,4.05,4.7,213.6)):
        for x,h in ((206.7,za),(b,zb)):
            m.column(x,y,G-1,.11,h+.72,"eceeec",6 if m.detail else 4,cap=False)
    # The waiting deck stands over the water, then eases down to the plaza.
    m.prism([(E,-43),(213.6,-43),(209.6,S),(E,S)],-.6,G,EDGE,WALK)
    m.quad((213.6,-43,G),(217.6,-43,1.3),(213.6,S,1.2),(209.6,S,G),WALK)
    m.quad((213.6,-43,-.6),(217.6,-43,-.6),(217.6,-43,1.3),(213.6,-43,G),EDGE)
    railing(m,[(206.3,-42.7,G),(213.4,-42.7,G)])
    railing(m,[(206.3,S-.2,G),(206.3,-33.6,G)])
    railing(m,[(206.3,-37.6,G),(206.3,-42.5,G)])
    for y in (-22,-27,-40):
        m.box(209,y,G,.5,2.6,.45,"8f7a60")
        m.light(208.5,y,G+3,7,"ffe6bd")


def build(m):
    pier(m)
    edges_and_lamps(m)
    on_deck(m)
    landing(m)
    canopy(m)


PLACE = dict(name="Brooklyn Army Terminal Pier 4", at=[-74.02785,40.64753], angle=-38.3,
             group="attraction", anchor=[10,8,10], view=[126,-6,2,17.3,61,-14], detail=100,
             area=[(W,S),(174,S),(174,-50),(187,-50),(187,-42),(E,-42),(E,N),(W,N)],
             clear=[[(W-4,S-7),(E,S-7),(E,N+7),(W-4,N+7)],[(150,-51),(E,-51),(E,S),(150,S)],
                    [(E,-43),(216.5,-43),(210,-17),(E,-17)]],
             pierCut=[[(W-1,S-1),(E+.1,S-1),(E+.1,N+1),(W-1,N+1)],
                      [(174.8,-50),(E+.1,-50),(E+.1,-20.5),(174.8,-20.5)]])
