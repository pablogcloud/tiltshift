"""Whitney at Gansevoort Street. Local X follows the gallery axis east."""
from art import glass, metal, room_window, warm

PLACE = dict(name="Whitney Museum of American Art", at=[-74.0089, 40.73959],
             angle=-4, group="attraction", view=[-3, 3, 24, 18.32, 47, -49],
             detail=86, replace=[[-6, 0, 67, 21]])

skin = metal("c6ced3")
edge = metal("e4e8e6")
steel = metal("71818e")
shadow = metal("465563")
blue = glass("537588")
deck = "c7bbaa"


def build(m):
    def block(a, b, c, d, z, top, color, cap=None):
        m.box((a+b)/2, (c+d)/2, z, b-a, d-c, top-z, color, top=cap)

    def glazing(a, b, z, h, n, offices=False):
        wall = m.wall(a, b)
        step = wall.length/n
        if not offices:
            wall.panel(wall.length/2, z, wall.length, h, blue)
        for i in range(n):
            s = (i+.5)*step
            tint = room_window("486779", *wall.pt(s, z))
            if offices or tint.kind != blue.kind:
                wall.panel(s, z, step*(.69 if offices else .91), h, tint, .085)
            if m.detail and not offices:
                wall.panel(i*step, z, .105, h, shadow, .13)
        if m.detail and not offices:
            wall.panel(wall.length/2, z+h*.77, wall.length, .11, steel, .14)

    # Recessed lobby and the two offsets of the suspended street front.
    block(-44, 21, -9, 6, -.9, 6.3, steel)
    glazing((-44,-9), (21,-9), .3, 5.8, 31)
    glazing((21,-9), (21,6), .3, 5.8, 7)
    glazing((-44,6), (-44,-9), .3, 5.8, 7)
    block(-45, 32, -12, 6, 6.3, 16, skin)
    block(-45, -13, -15.5, -12, 6.3, 16, skin)
    block(-47, 39, -16, 6, 16, 24.8, skin, deck)
    block(-47.1, 39.1, -16.1, 6.1, 15.84, 16.12, steel)
    glazing((-45,-2), (-45,-13), 8.6, 6.3, 10)
    glazing((-47,5.6), (-47,-15.6), 16.5, 7.8, 13)
    glazing((39,-16), (39,6), 16.4, 7.9, 12)
    glazing((-12,-12), (31,-12), 8, 1.45, 22, True)
    glazing((-12,-12), (31,-12), 13, 1.45, 22, True)
    for x in (25, 35):
        m.column(x, -13, -.8, .45, 16.7, steel, 8)
    for x in (-40,-32,-24,-16,-8,0,8,16):
        for dx in (-2.7, 2.7):
            m.beam((x,-10,-.5), (x+dx,-11,6.3), .24, edge, 5)
        if m.detail:
            m.box(x,-9.8,6.12,1.9,.28,.14,warm("ffdcab"))

    # Gallery ends and the folded south elevation. Each successive plane
    # steps back from both the street and the High Line.
    tiers = [(39,28,24.8,32.1,-16,-13), (28,17,32.1,38.7,-13,-11.6),
             (17,6,38.7,44.7,-11.6,-10)]
    for outer, end, low, high, south, inset in tiers:
        m.prism([(-37,south),(end,south),(end,5.5),(-37,5.5)], low, high,
                skin, roof=[(-37,inset),(end,inset),(end,5.5),(-37,5.5)])
        glazing((end,inset), (end,5.3), low+.16, high-low-.43, 9)
        if m.detail:
            for x in range(-36,end,2):
                m.quad((x,south-.05,low),(x+.065,south-.05,low),
                       (x+.065,inset-.05,high),(x,inset-.05,high),steel)
        block(end, outer, south+.25, 5.5, low, low+.13, deck)
        if m.detail:
            for j in range(1,11):
                m.box(end+j,(south+6)/2,low+.13,.045,5.2-south,.02,"a89e92")
        for a,b in [((end,south+.4),(outer,south+.4)),((outer,south+.4),(outer,5.5))]:
            m.beam((*a,low+1.28),(*b,low+1.28),.09,steel,4)
            if m.detail:
                for i in range(10):
                    x,y = [p+(q-p)*i/10 for p,q in zip(a,b)]
                    m.column(x,y,low,.045,1.3,steel,4)

    # Northern service spine, faceted river corner and high plant enclosure.
    core = [(-37,5.5),(10.8,5.5),(10.8,25),(-24,25),(-37,11)]
    m.prism(core,-.8,49.7,skin,cap=steel)
    block(-37.12,-23,5.44,11.5,0,50.2,edge)
    block(-36.7,-34,11.5,12,1,49.8,steel)
    for z in (2,9,15,22,29,36,43):
        glazing((-37.12,11.5),(-37.12,5.5),z,4.2,4,True)
        glazing((-25,23.923),(-36,12.077),z,3.9,9,True)
    if m.detail:
        for x in range(-23,11,2):
            m.box(x,25.04,1,.06,.09,48.7,steel)
    for z in (12,18,24,30,36,42):
        glazing((5,25),(-18,25),z,1.3,14,True)
    if m.detail:
        for x in (-23,-22,8):
            m.column(x,25.33,1,.33,50,steel,7)
    for y in (6.3, 7.3):
        m.column(-37.25,y,1,.29,49.8,steel,7)
    block(-24,7,5.6,12,49.7,52.8,skin,steel)
    for i in range(6):
        x = -19.5+3.9*i
        block(x-1.8,x+1.8,6.7,11,52.8,55.2,steel)
        m.column(x,8.9,55.2,1.65,1.1,edge,12 if m.detail else 6,cap=shadow)
        if m.detail:
            m.column(x,8.9,56.3,.37,.13,steel,8)
            for j in range(4):
                m.box(x,8.9,56.36,3.1,.07,.05,steel,j*.7854)
    for j in range(4):
        block(-22+5*j,-18+5*j,14,18,49.7,50.1,shadow)
    for x,y,w,d in [(-29,10,4,5), (7,19,5,8), (-10,23,20,2)]:
        m.box(x,y,49.7,w,d,1.55,edge)

    # North-facing clerestories over the top gallery.
    for i in range(5):
        y = -8.8+i*2.6
        a,b = -34+max(0,i-2)*2, 4
        m.quad((a,y,44.72),(b,y,44.72),(b,y+2.56,47),(a,y+2.56,47),edge)
        m.quad((b,y+2.56,44.7),(a,y+2.56,44.7),(a,y+2.56,47),(b,y+2.56,47),blue)
        for x in (a,b):
            m.tri((x,y,44.7),(x,y+2.56,44.7),(x,y+2.56,47),skin)

    # Exterior flights rise westward from the three cantilevered landings.
    for i,(outer,end,low,high,_,_) in enumerate(tiers):
        x = outer-3
        block(end,x+2,5.5,8.1,low-1,low,steel)
        block(x,x+2,8.1,10.7,low-.42,low,steel)
        for y in (5.8, 10.6):
            m.beam((x+2,y,low+.99),(x,y,low+.99),.09,steel,4)
        m.beam((x+2,5.8,low+1),(x+2,10.6,low+1),.09,steel,4)
        for y in (5.8,8,10.6):
            m.column(x+2,y,low,.08,1,steel,4)
        if i == 2:
            block(end-3,end,5.5,10.7,high-.42,high,steel)
        for y in (8.2,10.55):
            m.beam((x,y,low-.32),(end-3,y,high-.32),.32,shadow,4)
            m.beam((x,y,low+1.2),(end-3,y,high+1.2),.09,steel,4)
            if m.detail:
                for j in range(12):
                    z = low+(high-low)*j/12
                    m.column(x-11*j/12,y,z-.3,.05,1.53,steel,4)
        if m.detail:
            for j in range(36):
                m.box(x-11*(j+.5)/36,9.37,low+(high-low)*j/36,.32,2.4,.14,edge)
        else:
            m.quad((x,8.2,low),(x,10.55,low),(end-3,10.55,high),(end-3,8.2,high),steel)
        m.beam((x-6,5.6,low-4),(x,7.9,low-.5),.24,steel,4)
    if m.detail:
        for x in range(-46,39,2):
            m.box(x,-16.04,16.14,.065,.09,8.62,steel)
        for x in range(-44,-13,2):
            m.box(x,-15.54,6.35,.065,.09,9.45,steel)
        block(-38,0,-16.65,-16,24.3,24.56,steel)
        for x in range(-38,1,2):
            m.column(x,-16.6,24.55,.04,1,steel,4)
        m.beam((-38,-16.6,25.55),(0,-16.6,25.55),.055,steel,4)
