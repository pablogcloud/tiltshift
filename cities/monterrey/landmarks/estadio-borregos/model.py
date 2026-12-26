"""Estadio Borregos · Monterrey, Nuevo León. Terrain study for city integration."""
from math import pi, sin, cos
from art import ashlar, display, glass, lit, metal, rectangle, seats, standing_seam, turf, warm


PLACE = dict(
    name='Estadio Borregos',
    at=[-100.28562485, 25.65443847],
    angle=0.55,
    group='stadium',
    view=[1.48, -5.02, 0.74, 17.98, 54, -29],
    detail=146,
    replace=[[[-79, -56], [-57, -56], [-57, -62], [-43, -62], [-43, -63.5], [-37, -67.5], [37, -72],
      [49, -72], [49, -64], [65, -64], [65, -75.5], [76, -75.5], [76, -44], [74.5, -44],
      [74.5, 70.5], [55.5, 70.5], [55.5, 63.7], [41.6, 63.7], [39, 67.8], [39, 76], [26, 76],
      [26, 84.5], [-35, 84.5], [-35, 76], [-42.4, 76], [-42.4, 63.7], [-55.2, 63.7],
      [-55.2, 56], [-79, 56]]],
)


# This is a terrain study. The city origin is on the excavated field.
# Keep the 7 m from the artificial turf to the western street entrance.
FIELD = 0.20
WALK = FIELD+7
BASE = FIELD-.50
WALL = 'adaba3'
EDGE = 'd6d2c8'
SAND = ashlar('cba981')
SOFFIT = '927459'
ALUMINUM = metal('c5cacc')
STEEL = metal('3e4b54')
INK = '243340'
PALE = lit('f9ead0')
LAMP = lit('f3f9ff')
BLUE = '2e4eb0'
SILVER = 'a1aab4'
MOSS = '67814a'


def yard(m, x, y, z, width, length, tint):
    m.cap(rectangle(x, y, width, length), FIELD+z, tint)


def playing_surface(m):
    """Ten-yard blue in-goals, an American football grid and fine secondary markings."""
    m.prism(rectangle(0, 0, 84.7, 121.2), BASE, FIELD, WALL, turf('638545'))
    white = turf('f1f1e3')
    for d in (-1, 1):
        yard(m, 0, d*50.292, .025, 48.768, 9.144, turf('234191'))
        yard(m, 0, d*55.34, .047, 50.68, .96, white)
        yard(m, d*24.86, 0, .048, .96, 109.728, white)
    for n in range(-10, 11, 1 if m.detail else 2):
        yard(m, 0, 4.572*n, .058, 48.77, .24 if n%2 == 0 else .14, white)
    if m.detail:
        for d in (-1, 1):
            for k in range(-49, 50):
                if k%5:
                    yard(m, d*6.096, .9144*k, .050, .55, .12, white)
            for k in range(-9, 10):
                yard(m, d*23.38, k*4.572+2.286, .05, .65, .13, white)
            # Gold lines under the white boundary, kept separate from the yard stripes.
            gold = turf('d9bc62')
            yard(m, d*33.2, 0, .038, .14, 102.2, gold)
            yard(m, 0, d*51.1, .042, 66.54, .14, gold)
            yard(m, 0, d*34.7, .041, 40.4, .14, gold)
            for side in (-1, 1):
                yard(m, side*20.18, d*42.9, .04, .14, 16.4, gold)
        for i in range(28):
            a, b = 2*pi*i/28, 2*pi*(i+1)/28
            def arc(t, r):
                return (r*cos(t), r*sin(t), FIELD+.044)
            m.quad(arc(a,9.08), arc(a,9.23), arc(b,9.23), arc(b,9.08), gold)
    for d in (-1, 1):
        # The pad and curved elbow sit beyond the back line.
        x, y = 2.8194, d*54.864
        gold = 'f4c33a'
        m.column(0, y+2*d, FIELD, .26, 1.83, BLUE, 7 if m.detail else 4)
        profile = [(y+2*d,1.8), (y+1.9*d,2.41), (y+1.4*d,2.96), (y,3.048)]
        for a,b in zip(profile, profile[1:]):
            m.beam((0,a[0],FIELD+a[1]), (0,b[0],FIELD+b[1]), .112, gold, 4)
        m.beam((-x,y,FIELD+3.048), (x,y,FIELD+3.048), .09, gold, 4)
        for u in (-x,x):
            m.beam((u,y,FIELD+3.048), (u,y,FIELD+12.1), .085, gold, 4)


def bank(m, dx, dy, start, end, span, bays):
    """A pale raker between every pair of seating blocks. Only the west bank has a players' cut."""
    def p(s, t, z=0):
        r = start+(end-start)*t
        return (s*dy+dx*r, -s*dx+dy*r, FIELD+1.38+5.62*t+z)

    def apron(s, r, z):
        return (p(s,r)[0], p(s,r)[1], z)

    # The long edges are the horizontal rows used by the SDK's seat shader.
    last = -span/2
    cuts = []
    for i in range(bays+1):
        w = 1.64 if dx < 0 and i == bays//2 else .62
        s = -span/2+i*span/bays
        left, right = max(-span/2,s-w), min(span/2,s+w)
        if i:
            cuts.append((last,left,True))
        cuts.append((left,right,False))
        last = right
    shades = (seats('4261c4'), seats('3354b1'), seats('4162bc'))
    for i,(a,b,chair) in enumerate(cuts):
        tunnel = dx < 0 and a < 0 < b
        if tunnel:
            # A low stair landing at the back spans the field tunnel. No fake black door.
            m.quad(p(a,.48), p(b,.48), p(b,1), p(a,1), WALL)
            m.quad(apron(a,-.025,FIELD+.045),apron(b,-.025,FIELD+.045),
                   apron(b,.48,FIELD+.045),apron(a,.48,FIELD+.045),WALL)
            m.quad(apron(a,.48,BASE), apron(b,.48,BASE), p(b,.48), p(a,.48), INK)
            for s in (a,b):
                m.quad(apron(s,0,BASE), p(s,0), p(s,.48), apron(s,.48,BASE), WALL)
            m.quad(p(a,.30,.84), p(b,.30,.84), p(b,.48), p(a,.48), EDGE)
            m.quad(p(a,.30,.52), p(b,.30,.52), p(b,.30,.84), p(a,.30,.84), EDGE)
            for s in (a,b):
                m.quad(p(s,.30), p(s,.30,.84), p(s,.48), apron(s,.48,FIELD+1.7), EDGE)
            continue
        m.quad(apron(a,0,BASE), apron(b,0,BASE), p(b,0), p(a,0), 'cecabf')
        if chair and m.detail:
            # Blue and charcoal seats intermingle, with the darkest groups near the front.
            for row in range(9):
                for j in range(8):
                    v, u = row/9, (row+1)/9
                    s = a+(b-a)*j/8
                    e = a+(b-a)*(j+1)/8
                    pick = (row*31+j*43+row*j*7+i*13+j*j*3+5*dx)%29
                    tint = seats('2a4388') if pick < (7 if row < 4 else 5) else shades[pick%3]
                    m.quad(p(s,v),p(e,v),p(e,u),p(s,u),tint)
        elif chair or not m.detail:
            m.quad(p(a,0),p(b,0),p(b,1),p(a,1),shades[i%3] if chair else EDGE)
        else:
            # Show the stair risers nearest the eye, and a rail on alternating aisles.
            count = 13
            for j in range(count):
                t, u = j/count, (j+1)/count
                aa, bb = p(a,t), p(b,t)
                cc, dd = p(b,u,-5.62/count), p(a,u,-5.62/count)
                m.quad(aa,bb,cc,dd,EDGE)
                m.quad(dd,cc,p(b,u),p(a,u),'9e9d97')
            if i%4 == 0:
                s = (a+b)/2
                m.wire(p(s,0,.8),p(s,1,.8),.038,SILVER)
                for t in (0,.5,1):
                    m.wire(p(s,t,-.15),p(s,t,.8),.035,SILVER)
        if m.detail and chair:
            m.wire(p(a,0,.67),p(b,0,.67),.044,SILVER)
            for s in (a,(a+b)/2,b):
                m.wire(p(s,0),p(s,0,.67),.03,SILVER)
    for s in (-span/2,span/2):
        m.quad(apron(s,0,BASE), p(s,0), p(s,1), apron(s,1,BASE), WALL)
        if m.detail:
            m.wire(p(s,0,.82),p(s,1,.82),.055,SILVER)
    m.quad(apron(-span/2,1,BASE),apron(span/2,1,BASE),
           p(span/2,1),p(-span/2,1),WALL)


def floodlights(m):
    """Four exposed ladder frames on each side, with service rails and paired lamp arrays."""
    crest = WALK+25.5
    for d in (-1,1):
        x = -62.2 if d < 0 else 68.7
        foot = WALK+(10.6 if d < 0 else 4.42)
        for y in (-49.85,-10.5,9.65,49.4):
            w = 5.35
            for u in (y-w,y+w):
                m.box(x,u,foot,.48,.39,crest-foot,STEEL)
            rungs = 5 if d < 0 else 7
            for i in range(1,rungs):
                r = foot+(crest-1.28-foot)*i/rungs
                if m.detail:
                    m.box(x,y,r,.41,2*w,.36,STEEL)
                else:
                    m.wire((x,y-w,r),(x,y+w,r),.17,'384559')
            m.box(x,y,crest-1.38,.96,2*w+.24,1.1,STEEL)
            if m.detail:
                for u in (crest-1.,crest-.54):
                    for j in range(11):
                        b = y+(j-5)*.914
                        a = x-d*.499
                        m.quad((a,b-.34,u-.17),(a,b+.34,u-.17),
                               (a,b+.34,u+.17),(a,b-.34,u+.17),LAMP)
                m.box(x+d*.15,y,crest-1.46,1.4,11,.11,SILVER)
                m.wire((x+d*.72,y-w,crest),(x+d*.72,y+w,crest),.04,SILVER)
                for a in (-w,0,w):
                    m.wire((x+d*.72,y+a,crest-1.4),(x+d*.72,y+a,crest),.04,SILVER)
                for a in (x-.27,x+.27):
                    m.wire((a,y-w-.26,foot),(a,y-w-.26,crest),.047,SILVER)
                for k in range(1,22):
                    z = foot+k*(crest-foot)/22
                    m.wire((x-.27,y-w-.26,z),(x+.27,y-w-.26,z),.041,SILVER)
            else:
                m.box(x-d*.47,y,crest-1.16,.18,9.99,.83,LAMP)
            m.light(x-d*.8,y,crest-.84,31,'eef4ff')
            if m.detail:
                m.light(x-d*.64,y,crest-.83,4.4,'e9f6ff',True)


def portals(m):
    """Corner passages between the three sets of rakers, with a deck bridging each opening."""
    for d in (-1,1):
        outer = 55.2 if d < 0 else 56.5
        # Landing, a raised wall at each side and a shadowed opening toward the north.
        place = (39.0+outer)/2*d
        m.box(place,59.48,WALK-1.97,outer-39,8.44,1.97,WALL,top=EDGE)
        m.box(place,63.53,BASE,outer-39,.37,WALK-BASE-1.92,INK)
        m.box(place,59.64,BASE,outer-39,8,.47,WALL)
        if m.detail:
            for k in (39.3,outer-.33):
                m.box(k*d,59.53,BASE,.62,8.35,WALK-BASE-1.95,WALL)
            m.wire((39*d,55.48,WALK+.99),(outer*d,55.48,WALK+.99),.06,STEEL)
            for j in range(7):
                x = d*(39+(outer-39)*j/6)
                m.wire((x,55.48,WALK),(x,55.48,WALK+.99),.04,STEEL)
            m.light(place,56.85,WALK-2.49,4.5,'ffdba5')


def south(m):
    """The plaza has no grandstand. A planted bank faces the open end of the field."""
    m.prism([(-42.48,-63.52),(-37,-67.5),(37,-72),(48.96,-72),
             (48.96,-64),(39.2,-64),(39.2,-59.23),(-42.48,-59.23)],
            BASE,FIELD+.84,WALL,'8b9a61')
    for d in (-1,1):
        outer = 57 if d < 0 else 56.5
        m.box(d*(39.4+outer)/2,-58.60,BASE,outer-39.4,6.6,WALK-BASE,WALL,top=EDGE)
    points = [(-39.4,-62.1,6.68),(-36.72,-67.2,5.44),(36.8,-71.67,5.85),(39.4,-71.67,6.12)]
    for (x,y,high),(u,v,low) in zip(points,points[1:]):
        a,b=(x,y,FIELD+high),(u,v,FIELD+low)
        m.quad((x,-59.34,FIELD+.84),(u,-59.34,FIELD+.84),b,a,MOSS)
        m.quad((x,y,BASE),(u,v,BASE),b,a,'998e7b')
        if m.detail:
            m.wire((x,y,FIELD+high+.98),(u,v,FIELD+low+.98),.055,STEEL)
            for j in range(21 if u-x>20 else 2):
                f = j/(21 if u-x>20 else 2)
                h,k=x+(u-x)*f,y+(v-y)*f
                z=FIELD+high+(low-high)*f
                m.wire((h,k,z),(h,k,z+.98),.042,STEEL)
    for d,y,high in ((-1,-62.1,6.68),(1,-71.67,6.12)):
        x=39.4*d
        m.quad((x,-59.34,BASE),(x,y,BASE),(x,y,FIELD+high),(x,-59.34,FIELD+.84),WALL)


def northern_end(m):
    """Screen and low service pavilions behind the transverse bank."""
    m.box(-4.5,80.1,BASE,61,8.4,WALK-BASE,WALL,top=EDGE)
    for x,w in ((-29.7,9.8),(-17.4,13.1),(4.8,17.4),(21.1,9.4)):
        m.box(x,80.51,WALK,w,6.78,3.74,'c8bcac',top='c1bfb5')
        if m.detail:
            m.box(x,77.11,WALK,w*.32,.18,2.76,INK)
            m.box(x,80.6,WALK+3.72,w+.32,7.15,.21,ALUMINUM)
            m.light(x,76.92,WALK+2.6,4.75,'fbe6ba')
    for x in (-24.2,-13.8):
        m.box(x,80.22,WALK,.51,.79,10.31,STEEL)
    m.box(-19,80.18,WALK+3.91,17.4,1.12,10.31,INK)
    m.box(-19,79.61,WALK+4.30,16.42,.11,8.6,display('263546'))
    if m.detail:
        for k in range(6):
            m.box(-26.6+3.04*k,80.84,WALK+4.02,.13,.21,9.98,STEEL)
        for k in range(3):
            m.wire((-27.4,80.98,WALK+4.9+4*k),(-10.6,80.98,WALK+4.9+4*k),.085,SILVER)
        m.box(-19,79.95,WALK+3.77,18.1,2.0,.18,WALL)


def west(m):
    """Deep cantilever, four glazed suites upstairs and a two-storey central opening behind."""
    m.box(-67.10,0,BASE,23.8,112,WALK-BASE,WALL,top=EDGE)
    mid = WALK+5.44
    roof = WALK+10.76
    # Broad aluminium lid and projecting balcony. The field-side edges glow after dark.
    m.box(-62.94,0,roof,32.12,112,.50,SOFFIT,top=standing_seam('b7bcc1'))
    m.box(-61.85,0,mid,14.2,111.82,.48,SOFFIT,top='aaa59e')
    m.box(-46.89,0,roof+.12,.15,112,.33,PALE)
    m.box(-54.76,0,mid+.12,.14,111.9,.30,PALE)
    for side in (-1,1):
        m.box(-68.82,side*29.55,WALK,17.68,40.5,5.44,SAND)
        m.box(-72.82,side*29.35,mid,9.52,40.92,5.32,WALL,top='b5b8b7')
        m.box(-77.67,side*29.45,mid+.81,.26,40.12,3.67,glass('415f69'))
        m.box(-76.45,side*29.33,mid,5.12,41.2,.31,EDGE)
        m.box(-77.65,side*29.52,WALK+.75,.21,39.2,3.55,glass('526866'))
        m.box(-60.01,side*29.76,WALK,1.74,35.88,5.4,SAND)
        # The cut reaches through to the arena. No mass closes the ground floor behind it.
        m.box(-70.54,side*9.29,WALK,14.64,.61,10.77,SAND)
        m.box(-72.60,side*8.96,WALK+.23,10.18,.20,3.44,glass('466466'))
        if m.detail:
            for k in range(10):
                y = side*(10.3+4.26*k)
                m.box(-77.91,y,WALK,.46,.29,5.4,EDGE)
                m.box(-77.93,y,mid+.70,.48,.19,4.05,ALUMINUM)
            for k in range(5):
                y = side*(13.03+8.40*k)
                m.box(-59.01,y,WALK,.31,1.9,3.5,INK)
                m.box(-58.94,y,WALK+3.31,.24,1.91,.16,PALE)
            m.box(-65.37,side*49.96,WALK,5.2,.64,5.45,WALL)
            for y in (side*9.33,side*46.57):
                m.light(-58.5,y,WALK+4.1,9,'ffd399')
    for y in (-32.74,-10.9,10.9,32.74):
        w = 19.67
        m.box(-62.62,y,mid+.48,11.13,w,roof-mid-.48,glass('6e827e'))
        m.box(-57,y,mid+.50,.33,w,.42,STEEL)
        if m.detail:
            for j in range(11):
                m.box(-56.98,y+(j-5)*1.93,mid+.91,.22,.14,roof-mid-.91,ALUMINUM)
            m.box(-56.94,y,mid+3.58,.18,w,.16,STEEL)
            m.box(-57.02,y,roof-.4,.25,w,.40,STEEL)
    # Gate columns at both scales. The back of the suites forms a narrow bridge.
    m.box(-68.7,0,mid,2.96,18.43,.42,SOFFIT,top=EDGE)
    m.box(-68.6,0,mid+.42,2.35,18.18,4.91,glass('435966'))
    for y in (-4.68,4.68):
        m.column(-75.3,y,WALK,.49,roof-WALK,WALL,8)
    for j in range(-6,7,1 if m.detail else 2):
        if j:
            m.column(-57.65,j*8.5,WALK,.47,mid-WALK,'c0bdb3',7 if m.detail else 4)
    for y in (-4.08,4.08):
        m.column(-57.65,y,WALK,.47,mid-WALK,'c0bdb3',7 if m.detail else 4)
    for y in (-51.37,51.37):
        for x in (-57.65,-67.4):
            m.column(x,y,mid+.44,.40,roof-mid-.44,EDGE,6)
    if m.detail:
        # Keep the gate permeable to the eye, even in the entrance view.
        for z in (WALK+.13,WALK+2.9,WALK+3.27):
            m.wire((-78.48,-9,z),(-78.48,9,z),.078,STEEL)
        for k in range(-36,37):
            y=k/4
            m.wire((-78.48,y,WALK),(-78.48,y,WALK+3.27),.053 if k%6 == 0 else .018,STEEL)
        for z in (mid+1.08,mid+1.51):
            m.wire((-54.97,-55,z),(-54.97,55,z),.055,STEEL)
            m.wire((-70.03,-9,z),(-70.03,9,z),.044,STEEL)
        for j in range(-27,28):
            m.wire((-54.97,2*j,mid+.46),(-54.97,2*j,mid+1.51),.037,SILVER)
        for j in range(-13,14):
            y = 4.02*j
            m.box(-51.8,y,roof-.165,9.2,.24,.19,ALUMINUM)
            m.box(-51.8,y,roof-.185,4.2,.178,.060,PALE)
            m.box(-62.96,y,roof+.50,31.6,.116,.074,ALUMINUM)
        for x in (-78.61,-47.25):
            m.box(x,0,roof+.49,.21,111.92,.22,ALUMINUM)
        for y in (-55.68,55.68):
            m.box(-62.98,y,roof+.49,31.62,.24,.24,ALUMINUM)
            m.box(-62.98,y,roof+.02,32.04,.68,.49,EDGE)
        for y in (-42,-21,21,42):
            m.box(-72.86,y,roof+.51,3.68,6.21,.53,'8b9294',top=ALUMINUM)
            for j in (-1,1):
                m.column(-72.86,y+1.39*j,roof+1.03,.92,.13,STEEL,8)
        m.box(-78.89,0,roof-.37,.2,18.73,.7,PALE)
        m.box(-70.11,0,mid-.02,.10,18.6,.26,PALE)
        for y in (-6.51,6.51):
            m.light(-75,y,WALK+5.98,10.7,'fbd399')
        m.light(-62,0,WALK+4,9.6,'ffe3a2')


def east(m):
    """East concourse. A continuous light fascia connects the exposed rows of shade fins."""
    m.prism([(56.5,-63.81),(65.14,-63.81),(65.14,-75.22),(75.69,-75.22),
             (75.69,-44.1),(74.47,-44.1),(74.47,-4.17),(68.43,-4.17),
             (68.43,4.17),(74.47,4.17),(74.47,70.34),(55.65,70.34),
             (55.65,63.7),(56.5,63.7)], BASE, WALK, WALL, EDGE)
    # The 2017 earth surface by the eastern service side is 3 m lower than the
    # reconstructed deck. This stair is an estimate inside the open entrance bay.
    n = 17 if m.detail else 5
    for j in range(n):
        h = WALK-(n-j-1)*2.69/(n-1)
        m.box(74.47-6.04*(j+.5)/n,0,BASE,6.04/n,8.34,h-BASE,WALL,top=EDGE)
    if m.detail:
        for y in (-4,0,4):
            m.wire((74.37,y,WALK-1.81),(68.5,y,WALK+.97),.049,STEEL)
            for j in range(5):
                t = j/4
                x = 74.37-5.87*t
                z = WALK-1.81+2.78*t
                m.wire((x,y,z-1.12),(x,y,z),.041,STEEL)
    for y,w in ((-38,21.3),(-14.16,16.1),(14.1,16.1),(38.4,20.8)):
        m.box(66.13,y,WALK,8.51,w,4.29,'d2bc98',top='b8b9b3')
        if m.detail:
            for s in (-1,1):
                m.box(61.84,y+s*w*.25,WALK,.23,2.22,3.12,INK)
                m.box(61.83,y+s*w*.25,WALK+3.16,.25,2.38,.2,PALE)
            m.box(70.48,y,WALK+.69,.25,w-1.5,2.48,glass('344f5a'))
            m.light(60.7,y,WALK+3.25,8,'ffdb9c')
    for x in (56.86,73.94):
        m.box(x,6.93,WALK+4.28,.48,126.6,.47,EDGE)
        for j in range(-6,9,1 if m.detail else 2):
            if x < 70 or j:
                m.box(x,8.5*j,WALK,.40,.40,4.3,STEEL)
        if x > 70:
            for y in (-4.67,4.67):
                m.box(x,y,WALK,.40,.40,4.3,STEEL)
    m.box(56.82,6.92,WALK+4.2,.62,126.62,.14,PALE)
    m.box(65.1,6.92,WALK+4.39,.46,126.62,.37,ALUMINUM)
    # The lamp frames land on a continuous steel member. Keep both posts
    # flanking the stair on the deck, clear of the handrail and the treads.
    m.box(68.7,6.92,WALK+4.12,.62,126.62,.62,STEEL)
    for y in (-55.2,-44.5,-15.85,-5.15,4.61,15,44.05,54.75):
        m.box(68.7,y,WALK,.52,.5,4.16,STEEL)
    # An intentionally porous roof at both scales.
    for i in range(78 if m.detail else 31):
        y = -55.94+i*125.9/(77 if m.detail else 30)
        m.box(65.09,y,WALK+4.72,18.54,.74 if m.detail else 1.76,.34,ALUMINUM)
    if m.detail:
        # Rails turn back to bound the landing on each end of the trellis.
        for x1,x2,y in ((55.65,74.45,70.21),(65.34,75.38,-74.96),(56.65,65.14,-63.59)):
            for z in (WALK+.42,WALK+1.09):
                m.wire((x1,y,z),(x2,y,z),.05,STEEL)
            for j in range(8):
                x=x1+(x2-x1)*j/7
                m.wire((x,y,WALK),(x,y,WALK+1.09),.04,STEEL)
        for x in (65.31,75.51):
            m.wire((x,-74.97,WALK+1.09),(x,-56,WALK+1.09),.05,STEEL)
            for j in range(8):
                y=-74.97+j*2.71
                m.wire((x,y,WALK),(x,y,WALK+1.09),.04,STEEL)
        for i in range(11):
            y=-49.44+10.6*i
            if abs(y)>4.4:
                m.box(74.56,y,WALK-2.47,.29,.28,2.36,EDGE)
        for a,b in ((-55.9,-4.67),(4.67,69.86)):
            m.wire((74.08,a,WALK+1.05),(74.08,b,WALK+1.05),.065,STEEL)
            for i in range(17):
                y=a+(b-a)*i/16
                m.wire((74.08,y,WALK),(74.08,y,WALK+1.05),.042,STEEL)


def build(m):
    playing_surface(m)
    for sign in (-1,1):
        bank(m,sign,0,39.5,55.2 if sign < 0 else 56.5,110.6,12)
    bank(m,0,1,60.27,75.94,78,9)
    portals(m)
    south(m)
    west(m)
    east(m)
    northern_end(m)
    floodlights(m)
