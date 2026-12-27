"""Pier 9B, Brooklyn Marine Terminal: a broad finger pier under one long shed.

Local x runs inland along the pier and y points north toward Pier 9A. The
origin is the middle of the shed. The map's terrain is 0.60 m there and rises
from the river to the yard, so the deck keeps its surveyed level of 2.66 m.
"""
from art import lit, metal, standing_seam

G = 2.06                   # deck, 2.66 m in the survey
YARD = 1.5                 # yard at the root of the pier
LOW = -.9                  # foot of the piles, under the water
END, SIDE = 104.1, 39.8    # half length and half width of the shed
EAVE, RIDGE = G+7.35, G+11.95
SPAN = 2*SIDE/3            # three equal gables
RIDGES = [-SPAN, 0, SPAN]
BAY = 2*END/12

SIDING = "a9cbd8"
PLINTH = "8d9595"
DOOR = "4b80a8"
FRAME = "6f9db8"
TRIM = "dfe6e5"
ROOF = standing_seam("a6aba8")
PATCH = ("979ea0", "b4b8b5", "8e9699")
SKY = "d3cebc"
JOINT = "989d9b"
GALV = metal("aeb5b5")
CONCRETE = "cdbda7"
FASCIA = "9c9081"
SHADOW = "3e443f"
PILE = "675d50"
CURB = "b8a78e"
BOLLARD = "d8b878"

# Deck outline with the open gap where the west apron has fallen away.
DECK = [(-104.8,-49.6),(95,-49.8),(95,47.9),(-7.9,47.6),(-105.8,47.3),(-108.9,45),
        (-109.1,27),(-108.2,27),(-106.9,35),(-104.7,38.2),(-104.7,-37.5),
        (-107,-33.5),(-108.3,-24),(-109,-24),(-108.9,-45.7)]
# What is left of the outer edge, standing clear of the shed.
REMNANTS = [[(-109.1,10),(-108.1,16),(-108.3,21.5),(-109.1,23)],
            [(-109,-13),(-107.9,-7),(-108.3,-2),(-109.1,0)]]

PLACE = dict(name="Pier 9B", at=[-74.0064139, 40.68749006], angle=-19.967, group="building",
             order=60, view=[-10,-4,6,17.6,58,38], detail=80, anchor=[0,0,14],
             replace=[[(-103,-38.5),(103,-38.5),(103,38.5),(-103,38.5)]],
             clear=[[(-110,-50.5),(104,-50.5),(104,48.5),(-110,48.5)]],
             pierCut=[[(-109.8,-46),(-105.2,-50.4),(104.8,-50.4),(104.8,48.4),(-106,48.2),(-109.8,45.4)]])


def height(y):
    """Roof surface above a point across the shed."""
    return RIDGE-(RIDGE-EAVE)*min(abs(y-r) for r in RIDGES)/(SPAN/2)


def patch(m, x0, x1, y0, y1, tint, up=.08):
    """A flat panel lying on one roof slope."""
    m.quad((x0,y0,height(y0)+up),(x1,y0,height(y0)+up),(x1,y1,height(y1)+up),(x0,y1,height(y1)+up),tint)


def deck(m):
    m.cap(DECK,G,CONCRETE)
    m.sides(DECK,G-.8,DECK,G,FASCIA)
    # Dark void under the deck, set back behind the outer piles.
    inner = [(-104.3,-48.3),(104.2,-48.5),(104.2,46.6),(-104.3,46.2)]
    m.sides(inner,LOW,inner,G-.7,SHADOW)
    # Both aprons fall to the level of the yard at the root of the pier.
    for a,b in ((-49.8,-SIDE),(SIDE,47.9)):
        m.quad((95,a,G),(105,a,YARD),(105,b,YARD),(95,b,G),CONCRETE)
        y,flip = (a,False) if a<0 else (b,True)
        face = ((95,y,LOW),(105,y,LOW),(105,y,YARD),(95,y,G))
        m.quad(*(face[::-1] if flip else face),FASCIA)
    for ring in REMNANTS:
        r = ring[::-1] if area(ring)<0 else ring
        m.prism(r,G-.7,G-.15,FASCIA,CONCRETE,bottom=True)
        for i in (0,3):
            m.column(ring[i][0]+.35,ring[i][1]*.96,LOW,.24,G+.7,PILE,6 if m.detail else 4,cap=False)
    n = 72 if m.detail else 24
    for i in range(n):
        x = -103+197*i/(n-1)
        for y in (-49.45,47.15):
            m.column(x,y,LOW,.27,G-LOW-.05,PILE,5 if m.detail else 3,cap=False)
    for y in [-43,-37,-29,29,37,43]:
        m.column(-108.7 if abs(y)>40 else -104.6,y,LOW,.27,G-LOW-.05,PILE,5 if m.detail else 3,cap=False)
    # Timber curbs broken at each mooring post.
    for i in range(17):
        x = -98+11.6*i
        for y in (-49.2,47.2):
            m.box(x,y,G,8.6,.5,.38,CURB,bottom=False)
            if m.detail:
                m.column(x+5.8,y*.985,G,.3,.62,BOLLARD,7,.24)
                m.column(x+5.8,y*.985,G+.62,.42,.2,BOLLARD,7)
    if m.detail:
        for i in range(1,12):
            x = -END+BAY*i
            for a,b in ((-48.8,-SIDE-.1),(SIDE+.1,46.8)):
                if x<94:
                    m.quad((x-.07,a,G+.05),(x+.07,a,G+.05),(x+.07,b,G+.05),(x-.07,b,G+.05),FASCIA)


def area(ring):
    return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(ring,ring[1:]+ring[:1]))


def door(m, wall, s, w, h, z=G):
    wall.panel(s,z,w+.5,h+.25,FRAME,.05)
    wall.panel(s,z,w,h,DOOR,.1)
    if m.detail:
        for i in range(1,5):
            wall.panel(s,z+h*i/5,w,.09,FRAME,.14)


def walls(m):
    corners = [(-END,-SIDE),(END,-SIDE),(END,SIDE),(-END,SIDE)]
    south,east,north,west = m.walls(corners)
    for w,base in ((south,G),(north,G),(east,YARD-.5),(west,G-.8)):
        w.panel(w.length/2,base,w.length,G+1.35-base,PLINTH,0)
        w.panel(w.length/2,G+1.35,w.length,EAVE-G-1.35,SIDING,0)
    # Sawtooth end walls under the three roofs.
    for w in (east,west):
        for r in RIDGES:
            c = SIDE+r if w is east else SIDE-r
            m.tri(w.pt(c-SPAN/2,EAVE),w.pt(c+SPAN/2,EAVE),w.pt(c,RIDGE),SIDING)
    for w in (south,north):
        for i in range(12):
            door(m,w,BAY*(i+.5),6.2,5.4)
        if m.detail:
            for i in range(13):
                w.panel(min(max(BAY*i,.15),w.length-.15),G+1.35,.2,EAVE-G-1.35,TRIM,.06)
    # Narrow tall door near the yard end of the south wall.
    south.panel(south.length-3.6,G,1.9,5.4,DOOR,.1)
    for r in RIDGES:
        for d in (-5.4,5.4):
            door(m,east,SIDE+r+d,5.2,5.6,YARD+.05)
        door(m,west,SIDE-r,5.2,5.4)
    # A few work lights over doors. The shed itself stays dark.
    lamps = [(east,SIDE+r,G+5.8) for r in RIDGES]+[(south,BAY*k,G+5.8) for k in (2,7,11)]+[(north,BAY*k,G+5.8) for k in (4,10)]
    for w,s,z in lamps:
        w.box(s,z,.5,.4,.28,lit("ffd79a"),.25)
        m.light(*w.pt(s,z-.1,.9),9,"ffc27c")


def roof(m):
    over = .4
    drop = (RIDGE-EAVE)/(SPAN/2)*over
    for r in RIDGES:
        lo,hi = r-SPAN/2,r+SPAN/2
        zl = zh = EAVE
        if r==RIDGES[0]:
            lo,zl = lo-over,EAVE-drop
        if r==RIDGES[-1]:
            hi,zh = hi+over,EAVE-drop
        X = END+.35
        m.quad((-X,lo,zl+.06),(X,lo,zl+.06),(X,r,RIDGE+.06),(-X,r,RIDGE+.06),ROOF)
        m.quad((-X,r,RIDGE+.06),(X,r,RIDGE+.06),(X,hi,zh+.06),(-X,hi,zh+.06),ROOF)
        # Pale rake boards at both ends and a rolled cap along the ridge.
        for x,s in ((-X,-1),(X,1)):
            for (a,za),(b,zb) in (((lo,zl),(r,RIDGE)),((r,RIDGE),(hi,zh))):
                face = ((x,a,za-.34),(x,b,zb-.34),(x,b,zb+.08),(x,a,za+.08))
                m.quad(*(face if s>0 else face[::-1]),TRIM)
                back = ((x-s*.35,a,za-.34),(x-s*.35,b,zb-.34),(x,b,zb-.34),(x,a,za-.34))
                m.quad(*(back if s>0 else back[::-1]),TRIM)
        m.quad((-X,r-.45,RIDGE-.03),(X,r-.45,RIDGE-.03),(X,r,RIDGE+.16),(-X,r,RIDGE+.16),TRIM)
        m.quad((-X,r,RIDGE+.16),(X,r,RIDGE+.16),(X,r+.45,RIDGE-.03),(-X,r+.45,RIDGE-.03),TRIM)
    for y in (-SIDE-over,SIDE+over):
        m.box(0,y,EAVE-drop-.24,2*END+.7,.26,.3,TRIM)
    for y in (-SPAN/2,SPAN/2):
        m.box(0,y,EAVE,2*END+.6,.7,.24,JOINT,bottom=False)
    # Translucent sheets sit in a row halfway up every slope.
    for r in RIDGES:
        for side in (-1,1):
            y0,y1 = sorted((r+side*5.6,r+side*7.5))
            for b in range(12):
                x = -END+BAY*b
                if m.detail:
                    for i in range(3):
                        patch(m,x+1.2+5.35*i,x+5.3+5.35*i,y0,y1,SKY)
                else:
                    patch(m,x+1.6,x+BAY-1.6,y0+.2,y1-.2,SKY)
    # Building joint across the middle of all three roofs.
    for r in RIDGES:
        for a,b in ((r-SPAN/2+.4,r-.5),(r+.5,r+SPAN/2-.4)):
            patch(m,5.8,6.25,a,b,JOINT,.13)
    # Newer sheets, mostly on the north slopes.
    for i,(x,w,r,a,b) in enumerate(((-93,4,2,1,5),(-79,5,2,1,5.2),(-66,3,2,8.2,12.6),(-49,5.5,2,.9,5.2),
            (-22,5,2,8,12.6),(-8,6,2,8,12.6),(9,4,2,.9,5.2),(27,5,2,8,12.7),(47,3.6,2,8,12.6),
            (-84,3,1,8,12.4),(-70,2.6,1,1.2,5),(58,6,1,1,5),(72,5.5,1,8,12.2),(88,7,1,2,5.2))):
        if m.detail or i%3==1:
            patch(m,x,x+w,RIDGES[r]+a,RIDGES[r]+b,PATCH[i%3],.09)
    equipment(m)


def equipment(m):
    # Round ventilators follow the middle ridge.
    for x in (-81.3,-72.5,-60.3,-48.2,-36.2,-24.1,-11.6,.6,12.7,24.8,37,49.9,62,73.7,82.6,86.4):
        n = 10 if m.detail else 6
        m.column(x,0,RIDGE-.2,.55,.65,GALV,n,cap=False)
        m.column(x,0,RIDGE+.4,.98,.42,GALV,n,.9,cap=False)
        m.column(x,0,RIDGE+.82,.9,.24,GALV,n,.25)
    for x,y in ((-50,-33.5),(-46.4,1.8),(2,12.5),(62.5,2.2),(63,-33.2),(63,33.5),(89.5,5.8)):
        m.column(x,y,height(y)-.1,.24 if m.detail else .3,.95,GALV,6 if m.detail else 4)
    # Access stairs lying on two outer slopes.
    for x,eave,ridge in ((-55.6,-SIDE,RIDGES[0]-.5),(42,SIDE,RIDGES[2]+.5)):
        a,b = (eave,height(eave)+.35),(ridge,height(ridge)+.35)
        quad = ((x-.45,a[0],a[1]),(x+.45,a[0],a[1]),(x+.45,b[0],b[1]),(x-.45,b[0],b[1]))
        m.quad(*(quad if eave<0 else quad[::-1]),"858b88")
        if m.detail:
            for d in (-.5,.5):
                m.beam((x+d,a[0],a[1]+.85),(x+d,b[0],b[1]+.85),.05,GALV,4)
                for i in range(9):
                    y,z = a[0]+(b[0]-a[0])*i/8,a[1]+(b[1]-a[1])*i/8
                    m.beam((x+d,y,z-.3),(x+d,y,z+.85),.04,GALV,3)


def build(m):
    deck(m)
    walls(m)
    roof(m)
