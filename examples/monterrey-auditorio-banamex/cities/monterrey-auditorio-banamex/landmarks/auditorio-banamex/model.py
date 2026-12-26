"""Auditorio Banamex · Monterrey, Nuevo León."""
from math import asin, sin, cos, radians
from art import glass, lit, metal, standing_seam, warm


PLACE = dict(
    name='Auditorio Banamex',
    at=[-100.28078328, 25.6776508],
    angle=-170.98,
    group='building',
    view=[-6.66, 2.51, 6.57, 18.31, 68, -151],
    detail=145,
    replace=[[[16.39, -49.66], [16.39, -42.94], [22.56, -41.62], [28.82, -39.83], [34.93, -37.6],
      [40.88, -34.95], [46.62, -31.9], [52.14, -28.45], [57.41, -24.62], [62.4, -20.44],
      [67.08, -15.92], [71.43, -11.08], [75.44, -5.95], [76.71, -4.16], [77.96, -5.08],
      [78.98, -3.6], [78.09, -2.99], [88.64, 12.27], [32.6, 51.0], [22.0, 35.66],
      [21.24, 35.73], [21.24, 53.42], [-21.24, 53.42], [-21.24, 35.73], [-22.0, 35.66],
      [-32.6, 51.0], [-88.64, 12.27], [-78.09, -2.99], [-78.98, -3.6], [-77.96, -5.08],
      [-76.71, -4.16], [-75.44, -5.95], [-71.43, -11.08], [-67.08, -15.92], [-62.4, -20.44],
      [-57.41, -24.62], [-52.14, -28.45], [-46.62, -31.9], [-40.88, -34.95], [-34.93, -37.6],
      [-28.82, -39.83], [-22.56, -41.62], [-16.39, -42.94], [-16.39, -49.66]]],
    lot={'ground': [[-22.15, 37.48], [-32.37, 52.27], [-89.91, 12.5], [-79.36, -2.76],
                [-80.25, -3.37], [-78.18, -6.37], [-76.92, -5.44], [-76.17, -6.49],
                [-72.13, -11.67], [-67.74, -16.55], [-63.01, -21.12], [-57.97, -25.34],
                [-52.65, -29.2], [-47.08, -32.69], [-41.28, -35.77], [-35.27, -38.44],
                [-29.1, -40.7], [-22.78, -42.5], [-17.3, -43.68], [-17.3, -50.57],
                [17.3, -50.57], [17.3, -43.68], [22.78, -42.5], [29.1, -40.7],
                [35.27, -38.44], [41.28, -35.77], [47.08, -32.69], [52.65, -29.2],
                [57.97, -25.34], [63.01, -21.12], [67.74, -16.55], [72.13, -11.67],
                [76.17, -6.49], [76.92, -5.44], [78.18, -6.37], [80.25, -3.37],
                [79.36, -2.76], [89.91, 12.5], [32.37, 52.27], [22.15, 37.48],
                [22.15, 54.33], [-22.15, 54.33]],
     'surface': 'plaza'},
)


# The straight stage house is at the south. Point -Y towards the plaza.
FOCUS = 48.86
SWEEP = radians(55.35)
RIM = 77.52
PORCH = 93.25
BLADE = "d6d4cc"
PALE = "eeeee6"
SHADOW = "9a9d97"
METAL = metal("a5afb7")
PANEL = metal("818b95")
ROOF = standing_seam("969ea0")
LIGHT = "f1eedb"
FLANK = metal("d6d9d5")
STEEL = metal("696f74")
RIB = metal("c5c8c5")
DARK = "3a4549"
GLASS = glass("41636b")
LIT = warm("507274")


def curve(t,r,z):
    return (r*sin(t),FOCUS-r*cos(t),z)


def auditorium(m):
    # The former covered sector and the enclosing outer screen have different
    # radii. The low annular roof slopes gently towards the perforated wall.
    n = 56 if m.detail else 24
    ts = [SWEEP*(2*i/n-1) for i in range(n+1)]
    arc = [curve(t,RIM,0)[:2] for t in ts]
    wall = [(-21.16,34.39)]+arc+[(21.16,34.39)]
    m.prism(wall,0,14.12,PANEL,"8a9298")
    # Shallow central deck with a higher band over the rear seating.
    for a,b in zip(ts,ts[1:]):
        for inner,outer,z,h,col in [(26,59,14.15,14.55,ROOF),
                                    (59,61,14.55,15.23,"bec4c6"),
                                    (61,77.51,15.23,15.13,ROOF)]:
            m.quad(curve(a,inner,z),curve(b,inner,z),curve(b,outer,h),
                   curve(a,outer,h),col)
        for r,u,z,h,col in [(RIM,RIM,14.11,15.68,METAL),
                            (RIM,76.86,15.68,15.68,PALE),
                            (76.86,76.86,15.68,15.01,STEEL)]:
            m.quad(curve(a,r,z),curve(b,r,z),curve(b,u,h),curve(a,u,h),col)
        if m.detail:
            m.wire(curve(a,77.61,7.81),curve(a,77.61,15.58),.037,RIB)
            m.wire(curve(a,77.66,14.86),curve(b,77.66,14.86),.076,BLADE)
    for sign in (-1,1):
        # Continuous inclined metal scrim with translucent upper edge.
        opening = asin(16.13/PORCH)
        count = 38 if m.detail else 13
        angles = [sign*(opening+(SWEEP-opening)*j/count) for j in range(count+1)]
        for j,(a,b) in enumerate(zip(angles,angles[1:])):
            tone = metal(("a3abb1","a8b0b7","aab3ba")[j%3]) if m.detail else METAL
            pieces = [(PORCH,PORCH+1.18,0,5.32,tone),
                      (PORCH+1.18,PORCH+1.56,5.32,6.95,PANEL),
                      (PORCH+1.56,RIM-.16,6.95,7.91,metal("aeb4b4"))]
            for ri,ro,z,h,paint in pieces:
                m.quad(curve(a,ri,z),curve(b,ri,z),curve(b,ro,h),curve(a,ro,h),paint)
            if m.detail:
                m.wire(curve(a,PORCH+.05,.16),curve(a,PORCH+1.64,6.96),.042,RIB)
                m.wire(curve(a,PORCH+1.61,6.99),curve(b,PORCH+1.61,6.99),.062,PALE)
                if j%2==0:
                    m.wire(curve(a,PORCH+1.59,7),curve(a,RIM,7.98),.043,STEEL)
                for h in (5.36,5.87,6.41):
                    radius = PORCH+.08+.225*h
                    m.wire(curve(a,radius,h),curve(b,radius,h),.045,RIB)
        # One blue state of the programmable architectural wash.
        for j in range(10):
            t = sign*(opening+(SWEEP-opening)*(.5+j)/10)
            m.light(*curve(t,96,2.58),10.52,"0842ff")
            m.light(*curve(t,79.54,11.02),11.82,"087fff")
        for j in range(6):
            t = sign*(opening+(SWEEP-opening)*(.5+j)/6)
            m.light(*curve(t,88.54,8.63),8.24,"0425d2")


def foyer(m):
    # Public entry through a deep stepped opening under an outward-leaning head.
    w = m.wall((0,-45.23),(1,-45.23))
    m.box(0,-44.48,0,31.51,10.24,.265,SHADOW)
    m.box(0,-38.43,0,31.5,13.51,9.16,SHADOW,top=STEEL)
    w.panel(0,.247,30.91,5.76,GLASS)
    for s in (-1,1):
        x = s*16.39
        ring = [(x,-49.66),(x,-27.6),(x-s*1.04,-27.6),(x-s*1.04,-49.66)]
        upper = [(x,-55.47),(x,-27.6),(x-s*1.04,-27.6),(x-s*1.04,-55.47)]
        m.prism(ring,0,14.22,BLADE,PALE,upper)
        m.quad((x,-49.728,.18),(x-s*1.04,-49.728,.18),
               (x-s*1.04,-55.55,14.22),(x,-55.55,14.22),PANEL)
        if m.detail:
            for j in range(1,39):
                z = .363*j
                y = -49.79-z*.409
                m.wire((x,y,z),(x-s*1.04,y,z),.043,RIB)
            for a in (0,1.04):
                m.beam((x-s*a,-49.81,.18),(x-s*a,-55.63,14.26),.065,PALE,5)
        m.light(s*16.62,-50.51,1.25,7.52,"497dff")
    # Recessed tray between the portal and the upper silver drum.
    m.box(0,-43.04,6.01,30.71,7.35,3.03,PALE,top=METAL)
    m.box(0,-34.62,7.46,30.76,12.42,1.62,DARK,top="5e6970")
    count = 14 if m.detail else 6
    def edge(t,z):
        return (15.37*t, -49.54-.409*z-.72*(1-t*t),z)
    for j in range(count):
        a,b = j*2/count-1,(j+1)*2/count-1
        m.quad(edge(a,8.32),edge(b,8.32),edge(b,14.23),edge(a,14.23),BLADE)
        for z,y,paint in ((8.32,-46.54,PALE),(14.23,-51.86,PALE)):
            m.quad(edge(a,z),edge(b,z),(b*15.37,y,z),(a*15.37,y,z),paint)
        if m.detail:
            m.wire(edge(a,8.3),edge(a,14.22),.022,SHADOW)
            for h in (10.29,12.26):
                m.wire(edge(a,h),edge(b,h),.022,SHADOW)
    m.box(0,-51.69,8.31,30.78,.42,5.92,BLADE)
    for j in range(13):
        s = (j-6)*2.368
        if j in (1,4,8,11):
            w.panel(s,2.26,2.21,1.78,LIT,.076)
        if j in (2,6,10):
            w.panel(s,4.21,2.21,1.66,LIT,.076)
        if m.detail:
            w.panel(s,.181,2.27,2.01,glass("426c6b"),.112)
            w.box(s,.18,.074,.085,2.03,RIB,.18)
            for offset in (-.093,.093):
                w.box(s+offset,.94,.047,.079,.57,STEEL,.22)
        w.box(s-1.184,.17,.104,.131,5.83,PALE,.157)
    for z in (.17,2.19,4.09,5.89):
        w.box(0,z,30.87,.18,.117,PALE,.164)
    for x in (-12.2,-6.1,0,6.1,12.2):
        m.light(x,-46.73,2.28,9.51,"ffce76")
        m.light(x,-50.15,1.17,7.53,"ffbe5c")
        m.light(x,-49.28,6.83,8.92,"ffcf86")
        if m.detail:
            m.box(x,-49.28,8.236,.238,.24,.087,lit(LIGHT))
    for x in (-11.1,-3.7,3.7,11.1):
        m.light(x,-56.84,10.35,10.65,"dae1e2")


def wing(m,sign):
    # Distance along a ray from the stage, then distance across the return.
    def at(s,d,z):
        return (sign*(s*sin(SWEEP)+d*cos(SWEEP)),
                FOCUS-s*cos(SWEEP)+d*sin(SWEEP),z)
    def facet(a,b,u,v,z,h,color):
        m.quad(at(a,u,z),at(b,u,z),at(b,v,h),at(a,v,h),color)
    def blade(start,end,d,w,h,lean):
        def profile(radius):
            return [at(start,d,0)[:2],at(radius,d,0)[:2],
                    at(radius,d+w,0)[:2],at(start,d+w,0)[:2]]
        m.prism(profile(end),0,h,BLADE,PALE,profile(end+lean))
        m.quad(at(end+.07,d,0),at(end+.07,d+w,0),
               at(end+lean+.07,d+w,h),at(end+lean+.07,d,h),PANEL)
        if m.detail:
            for j in range(1,47):
                z = h*j/47
                r = end+lean*j/47+.146
                m.wire(at(r,d,z),at(r,d+w,z),.046,RIB)
            for u in (d,d+w):
                m.beam(at(end+.17,u,.14),at(end+lean+.17,u,h),.102,PALE,6)
        for offset in (.18,.52,.84):
            m.light(*at(end+lean*offset+.61,d+w/2,h*offset),5.12,"c7d6fa")
    blade(25.47,94.76,.06,1.67,17.47,6.23)
    blade(25.67,77.54,-1.47,1.4,17.96,5.18)

    # Swept rain canopy. The outside lip rolls almost to the ground. The glass
    # doors are set several metres in from the upper tips of the blade walls.
    segments = 20 if m.detail else 9
    def spring(t):
        return 13.78-13.33*t*t
    for i in range(segments):
        t,f = i/segments,(i+1)/segments
        u,v = 1.72+18.55*t,1.72+18.55*f
        z,h = spring(t),spring(f)
        # Narrow the unsupported lip where the canopy meets its footing.
        za = 95.12-.71*t*t
        ha = 95.12-.71*f*f
        m.quad(at(25.65,u,z),at(za,u,z),at(ha,v,h),at(25.65,v,h),FLANK)
        m.quad(at(93.64,u,z-.18),at(za,u,z-.18),at(ha,v,h-.18),at(93.64,v,h-.18),SHADOW)
        for r in (25.65,93.64):
            m.quad(at(r,u,0),at(r,v,0),at(r,v,h),at(r,u,z),METAL)
        m.quad(at(za,u,z),at(ha,v,h),at(ha,v,h-.23),
               at(za,u,z-.23),PALE)
        if m.detail:
            for j in range(19):
                s = 26.37+3.78*j
                m.wire(at(s,u,z+.036),at(s,v,h+.036),.043,RIB)
            m.wire(at(za+.08,u,z),at(ha+.08,v,h),.069,PALE)
    facet(25.65,93.72,20.27,20.27,0,.46,SHADOW)
    # The side lobby is divided into four pairs of doors under a transom.
    def panel(x,z,w,h,paint,r=93.75):
        m.quad(at(r,x-w/2,z),at(r,x+w/2,z),
               at(r,x+w/2,z+h),at(r,x-w/2,z+h),paint)
    panel(6.22,.125,8.88,4.13,GLASS)
    for i in range(4):
        u = 2.92+i*2.21
        if i in (0,2):
            panel(u,2.82,2.11,1.31,LIT,93.815)
        if m.detail:
            panel(u,.125,.079,2.61,STEEL,93.84)
            for d in (-.1,.1):
                panel(u+d,.98,.039,.78,PALE,93.89)
        panel(u+1.105,.12,.113,4.17,PALE,93.84)
    for z in (.124,2.73,4.16):
        panel(6.22,z,8.92,.118,PALE,93.91)
    if m.detail:
        for j in range(1,45):
            z = j*.302
            hi = 1.72+18.55*((13.78-z)/13.33)**.5
            lo = 10.71 if z<4.37 else 1.76
            m.wire(at(93.686,lo,z),at(93.686,hi,z),.022,RIB)
    for u in (3.4,6.33,9.26):
        m.light(*at(94.54,u,2.14),7.55,"ffcd71")
    for i in range(4):
        f = .16+.211*i
        m.light(*at(95.51,1.72+18.55*f,spring(f)-.42),6.79,"529dff")
    m.light(*at(80.81,-2.33,12.22),9.86,"3877ff")
    m.light(*at(89.15,-1.12,9.86),11.76,"265de5")


def stage(m):
    # Taller retained stage house, corrugated cladding and exposed truss line.
    m.box(0,39.66,0,42.43,27.41,19.92,"c9cac4",top=STEEL,bottom=False)
    m.box(0,39.66,19.92,42.62,27.62,.27,PALE)
    m.box(0,39.66,20.19,41.14,26.25,.97,DARK)
    m.box(0,39.66,21.17,42.83,27.99,.32,PALE,top=ROOF)
    sides = [((-21.23,25.96),(21.23,25.96),18),
             ((21.23,25.96),(21.23,53.36),12),
             ((21.23,53.36),(-21.23,53.36),18),
             ((-21.23,53.36),(-21.23,25.96),12)]
    for j,(a,b,n) in enumerate(sides):
        w = m.wall(a,b)
        step = w.length/n
        w.box(w.length/2,16.33,w.length,.18,.35,PALE,.088)
        if m.detail:
            for i in range(n):
                t = step*i
                for da,dz,db,h in [(0,20.18,.5,21.22),(.5,21.22,1,20.18)]:
                    m.beam(w.pt(t+step*da,dz,-.15),w.pt(t+step*db,h,-.15),
                           .067,RIB,4)
                for k in range(4):
                    s = t+step*(k+.5)/4
                    m.wire(w.pt(s,16.72,.027),w.pt(s,19.89,.027),.047,RIB)
        if j!=2:
            continue
        for k in range(8):
            w.box(2.93+5.22*k,0,.31,.37,16.28,METAL,.15)
        # Service structures abut this elevation. Keep the party wall flush.
        for k in range(7):
            x = 5.54+5.22*k
            w.panel(x,.073,4.81,4.36,PANEL,.059)
            if m.detail:
                for q in range(1,14):
                    w.panel(x,.322*q,4.8,.041,STEEL,.087)
        if m.detail:
            for x in range(1,42):
                w.panel(x,4.53,.04,11.61,PALE,.042)
    if m.detail:
        for x in (-18.21,18.21):
            m.box(x,39.69,21.49,.25,27.67,.133,PALE)
        for j in range(10):
            x = -16.93+3.76*j
            m.wire((x,25.78,21.51),(x,53.54,21.51),.067,RIB)


def build(m):
    auditorium(m)
    for sign in (-1,1):
        wing(m,sign)
    foyer(m)
    stage(m)
