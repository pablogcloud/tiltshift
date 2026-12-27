"""Brooklyn Cruise Terminal on Pier 12, Red Hook. A 1950s freight shed with
three long gables, the 2006 boarding house at its landward end and two rolling
gangways on the harbor apron.

Local x runs out along the pier, toward the northeast, and y toward the harbor.
Z starts at the map's ground.
"""
from art import circle, glass, lit, metal, room_window, standing_seam, water

G = .35                     # deck and terminal floor
X0, X1, W = -106.8, 106.8, 39.8
HALF = W/3
RIDGES = (2*HALF, 0, -2*HALF)
EAVE, RIDGE = G+7.4, 12.38+G
SPLIT = 35.                 # brown roof to the west, bare metal to the east

TAN = standing_seam("b39d80")
TIN = standing_seam("b4b9bd")
WHITE = "eceeec"
SIDING = "e3e7e7"
BLUE = "2d587f"
DOOR = "3b6488"
PANE = "3b5a68"
TEAL = "4d8f91"
FRAME = "f3f3ef"
STEEL = metal("a7afb2")
VENT = metal("aab4b8")
ROOF = "c5c8c6"
CONCRETE = "bdb6a8"
FASCIA = "8c8375"
PILE = "61584d"
DARK = "39454d"
RUBBER = "25292c"

# Edges sit about .6 m past the survey line to cover the map's shore strip.
DECK = [(-109.2,-49.3),(107.5,-50.1),(112.3,-45.5),(112.5,12),(107.3,12),(107.3,40.4),
        (52,40.4),(52,47.9),(-158.7,47.5),(-159.2,33.1),(-109.2,33.2)]
WALK = [(52,44.6),(108,44.6),(108.9,43.6),(108.9,27),(112.5,27),(112.5,44.1),(108.8,47.8),(52,47.9)]
SHED = [(X0,-W),(X1,-W),(X1,W),(X0,W)]
HEAD = [(-154.4,18.4),(-106.9,18.4),(-106.9,33.1),(-154.4,33.1)]

PLACE = dict(name="Brooklyn Cruise Terminal", at=[-74.0134889,40.6826572], angle=38.388,
             group="attraction", view=[-62,0,5,17.35,56,62], detail=90,
             anchor=[0,0,14],
             replace=[SHED, HEAD],
             # Drop the map's flat ground under the pier so the deck owns its surface.
             cut=[[(-159.2,33.2),(-109.2,33.2),(-109.2,47.8),(-158.7,47.4)],
                  [(-109.2,-49.2),(107.4,-50),(112.2,-45.5),(112.4,44),(108.7,47.7),(-109.2,47.8)]],
             clear=[SHED, HEAD])


def height(y):
    """Roof height across the three gables."""
    c = min(RIDGES, key=lambda r: abs(y-r))
    return RIDGE-(RIDGE-EAVE)*min(1, abs(y-c)/HALF)


def end_wall(m, x, side, tint):
    """Pentagon under each gable. side is -1 for the landward end."""
    for c in RIDGES:
        ring = [(x,c-HALF,G),(x,c+HALF,G),(x,c+HALF,EAVE),(x,c,RIDGE),(x,c-HALF,EAVE)]
        if side < 0:
            ring = ring[::-1]
        for i in range(1,4):
            m.tri(ring[0],ring[i],ring[i+1],tint)


def on_end(m, x, side, y, z, w, h, tint, out=.06, h2=None):
    """Panel on an end wall. h2 slopes the top edge toward +y."""
    x += side*out
    a,b = (x,y-w/2,z),(x,y+w/2,z)
    c,d = (x,y+w/2,z+(h if h2 is None else h2)),(x,y-w/2,z+h)
    m.quad(*((a,b,c,d) if side > 0 else (b,a,d,c)),tint)


def on_side(m, side, x, z, w, h, tint, out=.06):
    y = side*(W+out)
    a,b = (x-w/2,y),(x+w/2,y)
    if side > 0:
        a,b = b,a
    m.quad((*a,z),(*b,z),(*b,z+h),(*a,z+h),tint)


def deck(m):
    m.cap(DECK,G,CONCRETE)
    m.sides(DECK,G-1.1,DECK,G,FASCIA)
    m.cap(WALK,G,CONCRETE)
    m.sides(WALK,G-1.1,WALK,G,FASCIA)
    m.cap(WALK[::-1],G-1.1,FASCIA)
    # Open water inside the walkway, and an easy slope down to the street.
    for x,y,w,d in ((80.5,42.5,57,4.4),(110.1,19.5,5.4,15.2),(108.1,34,1.8,14)):
        m.box(x,y,-.6,w,d,.55,water("2f86b4"),bottom=False)
    m.quad((-109.2,18.4,G),(-111.6,18.4,.03),(-111.6,-49.3,.03),(-109.2,-49.3,G),CONCRETE)
    # Timber fender piles stand along the open edges.
    step = 5.2 if m.detail else 21
    n = int(208/step)
    for i in range(n+1):
        x = -156+(262/n)*i
        m.box(x,48.05,-2.2,.45,.5,G+2.25,PILE,bottom=False)
    n = int(214/step)
    for i in range(n+1):
        m.box(-107+214*i/n,-50.1,-2.2,.45,.5,G+2.25,PILE,bottom=False)
    for i in range(int(86/step)+1):
        y = -44+i*step
        if y < 12 or 27 < y < 44:
            m.box(112.7,y,-2.2,.5,.45,G+2.25,PILE,bottom=False)
    # Large floating fenders where the ships lie.
    for x in (-149,-123,-70,-20,30):
        m.beam((x-2.9,49.6,-.35),(x+2.9,49.6,-.35),1.25,RUBBER,10 if m.detail else 5)
        for s in (-1,1):
            ring = [(x+s*2.9,49.6+u,-.35+v) for u,v in circle(0,0,1.25,10 if m.detail else 5)]
            if s < 0:
                ring = ring[::-1]
            for i in range(1,len(ring)-1):
                m.tri(ring[0],ring[i],ring[i+1],RUBBER)
    if m.detail:
        m.box(-53,46.6,G,206,.35,.3,PILE,bottom=False)
        m.box(-1,-48.6,G,212,.35,.3,PILE,bottom=False)
        for i in range(14):
            m.column(-150+18.8*i,45.8,G,.28,.65,DARK,6,.36)
        for i in range(11):
            m.column(-100+20*i,-47.7,G,.28,.65,DARK,6,.36)


def roof(m):
    out = .55
    for c in RIDGES:
        for s in (-1,1):
            y = c+s*HALF
            z = EAVE
            if abs(y) > W-.1:       # outer eaves reach past the wall
                y += s*.9
                z -= .9*(RIDGE-EAVE)/HALF
            for a,b,tint in ((X0-out,SPLIT,TAN),(SPLIT,X1+out,TIN)):
                p = ((a,y,z),(b,y,z),(b,c,RIDGE),(a,c,RIDGE))
                m.quad(*(p if s < 0 else p[::-1]),tint)
            # Blue bargeboards at the front, pale ones over the basin.
            for x,side,tint in ((X0-out,-1,BLUE),(X1+out,1,WHITE)):
                p = ((x,y,z-.75),(x,c,RIDGE-.75),(x,c,RIDGE+.08),(x,y,z+.08))
                m.quad(*(p if s*side < 0 else p[::-1]),tint)
                q = tuple((x-side*out,b,h) for _,b,h in p)
                m.quad(p[0],p[1],q[1],q[0],tint) if s*side > 0 else m.quad(q[0],q[1],p[1],p[0],tint)
            if abs(y) > W:
                p = ((X0-out,y,z-.35),(X1+out,y,z-.35),(X1+out,y,z+.04),(X0-out,y,z+.04))
                m.quad(*(p if s < 0 else (p[1],p[0],p[3],p[2])),WHITE)
                q = ((X0-out,s*W,z-.35),(X1+out,s*W,z-.35),(X1+out,y,z-.35),(X0-out,y,z-.35))
                m.quad(*(q if s > 0 else q[::-1]),"b9bdbc")
            # Translucent sheets run in a broken line down each bare slope.
            slope = (RIDGE-EAVE)/HALF
            for i in range(10):
                x = SPLIT+5+6.75*i
                y1,y2 = c+s*7.2,c+s*5.9
                p = ((x-1.8,y1,RIDGE-7.2*slope+.06),(x+1.8,y1,RIDGE-7.2*slope+.06),
                     (x+1.8,y2,RIDGE-5.9*slope+.06),(x-1.8,y2,RIDGE-5.9*slope+.06))
                m.quad(*(p if s < 0 else p[::-1]),"d8d5cd")
        if m.detail:
            for a,b,tint in ((X0-.5,SPLIT,"a99b86"),(SPLIT,X1+.5,"b1b6ba")):
                m.box((a+b)/2,c,RIDGE-.03,b-a,.45,.12,tint,bottom=False)
    # Ridge ventilators, positions judged from above.
    rows = ((RIDGES[0],(.06,.165,.35,.46,.63)),(RIDGES[1],(.07,.17,.35,.47)),(RIDGES[2],(.06,.167,.344,.45)))
    for c,places in rows:
        for t in places:
            x,y = X0+213.6*t,c-1.3
            m.box(x,y,RIDGE-1,2,2,1.15,"b7a78f",bottom=False)
            m.column(x,y,RIDGE+.15,.82,1.45,VENT,12 if m.detail else 6)
            if m.detail:
                m.column(x,y,RIDGE+1.15,1.0,.3,STEEL,12)
    for t in (.685,.74,.797,.855,.91):
        m.box(X0+213.6*t,-1.2,RIDGE-.7,1.3,1.3,1.35,VENT,bottom=False)
    if m.detail:
        for i in range(34):
            x = X0+6+(i*.618%1)*132
            y = -36+72*(i+.5)/34
            m.column(x,y,height(y)-.15,.17,1+.35*(i%3),STEEL,5)
        for x,y in ((-86,17),(-79,6),(-72,-5),(-28,-3),(-30,-8),(-10,6)):
            m.box(x,y,height(y)-.4,1.7,1.7,.95,"b8ab96",bottom=False)
    # Two raised pipe runs crossing a slope.
    for x,c,s in ((-35,RIDGES[2],-1),(51,RIDGES[0],1)):
        m.beam((x,c+s*.5,RIDGE+.25),(x,c+s*HALF,EAVE+.45),.22,"6f665a",4)


def shed(m):
    for s in (-1,1):
        p = ((X0,s*W,G),(X1,s*W,G),(X1,s*W,EAVE),(X0,s*W,EAVE))
        m.quad(*(p if s < 0 else (p[1],p[0],p[3],p[2])),standing_seam(SIDING))
        for i in range(20):
            x = X0+5.3+10.68*i
            blue = i%5 != 3
            on_side(m,s,x,G,4.4,4.5,DOOR if blue else "cdd3d4")
            if m.detail:
                on_side(m,s,x,G+4.5,4.9,.25,BLUE,.09)
                for h in (1.1,2.2,3.3):
                    on_side(m,s,x,G+h,4.4,.07,"2f5373" if blue else "b7bfc1",.09)
                on_side(m,s,x+4.6,G,1.1,2.2,"4c5b66")
                on_side(m,s,x+4.6,G+4.7,1.5,1.1,"8e989b")
                m.box(x+2.9,s*(W+.2),G+4.9,.4,.35,.25,lit("ffd9a0"))
            if i%2 == 0:
                m.light(x+2.9,s*(W+2.6),G+2.2,6,"ffc98c")
    end_wall(m,X0,-1,WHITE)
    end_wall(m,X1,1,standing_seam("ccd2d4"))
    for c in RIDGES:
        for y in (c-6,c+6):
            on_end(m,X1,1,y,G,4.4,4.5,DOOR)
        if m.detail:
            on_end(m,X1,1,c,EAVE+.5,3,1.5,"8e989b")


def front(m):
    # Glazed middle gable. Panes step up to the ridge around a blank roundel.
    n, w = 8, 2.05
    for i in range(n):
        y = (i-(n-1)/2)*w
        lo,hi = sorted((height(y-w/2),height(y+w/2)))
        z0,z1 = G+5.55,G+7.45
        on_end(m,X0,-1,y,z0,w,z1-z0,room_window(PANE,X0,y,z0))
        left,right = height(y-w/2)-1.25-z1,height(y+w/2)-1.25-z1
        on_end(m,X0,-1,y,z1,w,left,room_window(PANE,X0,y,z1),h2=right)
        on_end(m,X0,-1,y,G,w,4.1,room_window(PANE,X0,y,G))
    for i in range(n+1):
        y = (i-n/2)*w
        if m.detail or i%2 == 0:
            m.box(X0-.14,y,G,.2,.2,height(y)-1.25-G,FRAME,bottom=False)
    for z in (G+4.1,G+5.45,G+7.4):
        m.box(X0-.14,0,z,.2,n*w+.2,.2,FRAME)
    # A plain disc keeps the round panel without its emblem.
    x = X0-.34
    for r,tint,d in ((1.45,FRAME,0),(1.2,"3f7899",.05)):
        ring = [(x-d,-a,b) for a,b in circle(0,G+8.75,r,20 if m.detail else 10)]
        for i in range(1,len(ring)-1):
            m.tri(ring[0],ring[i],ring[i+1],tint)
    # Doors and windows under the canopy of the south gable.
    for i in range(7):
        y = -13.4-3.55*(i+.5)
        on_end(m,X0,-1,y,G+(.05 if i in (1,5) else 1),2.5,3.1 if i in (1,5) else 2.1,
               room_window(PANE,X0,y,G))
        if m.detail:
            on_end(m,X0,-1,y,G+3.2,2.9,.18,BLUE,.09)
    # Long canopy over the drop-off lane.
    lo, hi, out = G+4.55, G+5.15, X0-6.7
    y0, y1 = -40.4, 14.2
    m.quad((out,y1,lo+.3),(out,y0,lo+.3),(X0,y0,hi),(X0,y1,hi),standing_seam("a9b6ae"))
    m.quad((out,y0,lo),(out,y1,lo),(X0,y1,lo),(X0,y0,lo),"cfd4d0")
    m.quad((out,y1,lo-.3),(out,y0,lo-.3),(out,y0,lo+.32),(out,y1,lo+.32),BLUE)
    m.quad((out,y0,lo-.3),(X0,y0,lo-.3),(X0,y0,hi),(out,y0,lo+.32),BLUE)
    m.quad((X0,y1,lo-.3),(out,y1,lo-.3),(out,y1,lo+.32),(X0,y1,hi),BLUE)
    for i in range(11):
        y = y0+.5+(y1-y0-1)*i/10
        if m.detail or i%2 == 0:
            m.box(out+.5,y,0,.38,.38,lo,BLUE,bottom=False)
        if i%2:
            m.box(out+3.4,y,lo-.1,1.4,.3,.08,lit("ffe3b4"))
            m.light(out-1.2,y,1.8,6.5,"ffd29a")
    # Blue lighting mast at the south corner.
    m.beam((-113,-43.5,0),(-113,-43.5,16),.24,BLUE,6,.15)
    m.box(-113,-43.5,15.5,.4,2.6,.45,DARK)


def band(m, x0, x1, y0, y1, top, base=G, tint=WHITE):
    """White block with the blue line that caps each parapet."""
    x,y,w,d = (x0+x1)/2,(y0+y1)/2,x1-x0,y1-y0
    m.box(x,y,base,w,d,top-base-.4,tint,top=False,bottom=base>G)
    m.box(x,y,top-.4,w+.12,d+.12,.4,BLUE,top=ROOF,bottom=False)


def boarding(m):
    floor, top = G+5.1, G+9.5
    # Ground floor sits back behind round columns.
    m.box(-127,25.2,0,40.4,5.6,floor-.5,"d9dddc",top=False,bottom=False)
    m.box(-127,27.6,floor-.55,40.4,10.8,.55,WHITE)
    # Upper gallery, open toward the ships.
    m.box(-127,24.7,floor,40.4,5,top-floor-1.5,WHITE,top=False,bottom=False)
    m.box(-127,27.6,top-1.6,40.4,10.8,1.2,WHITE,top=False)
    m.box(-127,27.6,top-.4,40.5,10.95,.4,BLUE,top=ROOF,bottom=False)
    for i in range(10):
        x = -145+4*i
        z = floor+.35
        m.quad((x+1.5,27.27,z),(x-1.5,27.27,z),(x-1.5,27.27,z+2),(x+1.5,27.27,z+2),room_window(PANE,x,27,z))
    for i in range(7):
        x = -146.2+6.4*i
        m.column(x,32.4,0,.42,top-1.6,"c9cecd",10 if m.detail else 5,cap=False)
    for h in ((.35,.7,1.05) if m.detail else (1.05,)):
        m.beam((-147,32.85,floor+h),(-107,32.85,floor+h),.05,DARK,3)
    # Stair block, lifts and the low entrance on the street side.
    band(m,-154.4,-147,25.5,33,13.17+G,0)
    band(m,-154.4,-147,22.3,25.5,G+4.6,0)
    band(m,-126.9,-119,18.4,24.2,G+12.2,0)
    band(m,-116.6,-108.6,22.1,28,G+12.4,0)
    band(m,-119,-116.6,19.6,24.2,G+10.2,0)
    m.box(-135.8,20.5,G+4.4,17.8,4.2,.7,WHITE,top=ROOF)
    for i in range(6):
        x = -143+2.8*i
        z = .3
        m.quad((x-1.2,22.33,z),(x+1.2,22.33,z),(x+1.2,22.33,z+3.4),(x-1.2,22.33,z+3.4),room_window(PANE,x,22,z))
        if i in (0,5):
            m.box(x,18.8,0,.4,.4,G+4.4,BLUE,bottom=False)
    m.light(-136,16.6,2.2,6,"ffd29a")
    # Plain blue sign panel on the street face.
    m.box(-135,22.1,G+7.1,7,.14,1.2,"6fa3c4")
    if m.detail:
        for x in (-140,-132,-121):
            m.box(x,28.5,top,1.8,1.4,.9,VENT,bottom=False)
    for x in (-143,-130,-117):
        m.light(x,33.6,floor+.9,5,"ffdcae")


def tunnel(m, a, b, w=2.5, h=2.7, bays=8):
    """Glazed passage between two floor points, sloped along its length."""
    (x1,y1,z1),(x2,y2,z2) = a,b
    along = abs(x2-x1) > abs(y2-y1)
    dx,dy = (0,w/2) if along else (w/2,0)
    if (x2-x1)*dy-(y2-y1)*dx < 0:
        dx,dy = -dx,-dy
    def p(t,s,k):
        return (x1+(x2-x1)*t+s*dx,y1+(y2-y1)*t+s*dy,z1+(z2-z1)*t+k)
    m.quad(p(0,-1,h),p(1,-1,h),p(1,1,h),p(0,1,h),FRAME)
    m.quad(p(0,1,0),p(1,1,0),p(1,-1,0),p(0,-1,0),"b9bfbf")
    for s in (-1,1):
        def face(u,v,k,l,tint,out=0):
            r = s*(1+out)
            q = (p(u,r,k),p(v,r,k),p(v,r,l),p(u,r,l))
            m.quad(*(q if s < 0 else (q[1],q[0],q[3],q[2])),tint)
        face(0,1,0,.4,FRAME)
        face(0,1,.4,h-.3,glass(TEAL))
        face(0,1,h-.3,h,FRAME)
        if m.detail:
            for i in range(bays):
                u,v = i/bays,(i+1)/bays
                m.beam(p(u,s*1.03,.4 if i%2 else h-.3),p(v,s*1.03,h-.3 if i%2 else .4),.07,FRAME,3)
    for t,flip in ((0,1),(1,0)):
        q = (p(t,-1,0),p(t,1,0),p(t,1,h),p(t,-1,h))
        m.quad(*(q[::-1] if flip else q),FRAME)


def gangway(m, x0, x1, link):
    """Rolling gantry carrying two ramps along the berth."""
    ya, yb, top = 36.6, 43.8, G+12.3
    for x in (x0,x1):
        for y in (ya,yb):
            m.box(x,y,G+.7,.65,.65,top-G-.7,FRAME)
            m.box(x,y,G+.25,3,.6,.5,FRAME)
            if m.detail:
                for s in (-1,1):
                    m.beam((x+s*1.2,y-.35,G+.42),(x+s*1.2,y+.35,G+.42),.42,RUBBER,8)
        m.box(x,(ya+yb)/2,top-.6,.6,yb-ya,.6,FRAME)
        m.box(x,(ya+yb)/2,G+1.6,.45,yb-ya,.45,FRAME)
    for y in (ya,yb):
        for z in (G+2.2,G+4.9):
            m.beam((x0,y,z),(x1,y,z),.19,FRAME,4)
        n = 8 if m.detail else 4
        for i in range(n):
            a,b = x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n
            m.beam((a,y,G+(2.2 if i%2 else 4.9)),(b,y,G+(4.9 if i%2 else 2.2)),.14,FRAME,4 if m.detail else 3)
    for y,z1,z2 in ((38.5,5.2,7),(41.9,7,5.2)):
        tunnel(m,(x0+.6,y,G+z1),(x1-.6,y,G+z2))
    near = link > (x0+x1)/2
    z = 7 if near else 5.2
    tunnel(m,(link,32.6,G+5.1),(link,37.2,G+z),bays=3)
    # Folded gray bellows at the ship end.
    x = x0+3 if near else x1-3
    m.box(x,44.4,G+(7 if not near else 5.2),2.6,2.6,2.7,"858e93")
    m.light((x0+x1)/2,40,G+7,8,"d9efe8")


def build(m):
    deck(m)
    shed(m)
    roof(m)
    front(m)
    boarding(m)
    gangway(m,-116.5,-92,-114)
    gangway(m,-148,-122.5,-125.5)
