"""Nave Lewis · Monterrey, Nuevo León."""
from math import cos, pi, sin, tau
from art import along, glass, metal, silvered, standing_seam, warm


PLACE = dict(
    name='Nave Lewis',
    at=[-100.28478216, 25.67961735],
    angle=-17.98,
    group='building',
    view=[-10.8, -2.75, 1.12, 17.73, 56, 66],
    detail=143,
    replace=[[[-122, -17.57], [-20, -17.57], [-20, -22.1], [-1, -22.1], [-1, -17.57], [31, -17.57],
      [31, -25.75], [89, -25.75], [89, -17.57], [100, -17.57], [100, -36.55], [118, -36.55],
      [118, -17.57], [122, -17.57], [122, -3], [129, -3], [129, 10.4], [122, 10.4],
      [122, 17.57], [6, 17.57], [6, 25.5], [-3, 25.5], [-3, 30], [-5.57, 30], [-5.57, 35.44],
      [-2.48, 37.02], [-0.02, 39.48], [1.56, 42.57], [2.1, 46.0], [1.56, 49.43],
      [-0.02, 52.52], [-2.48, 54.98], [-5.57, 56.56], [-9.0, 57.1], [-12.43, 56.56],
      [-15.52, 54.98], [-17.98, 52.52], [-19.56, 49.43], [-20.1, 46.0], [-19.56, 42.57],
      [-17.98, 39.48], [-15.52, 37.02], [-12.43, 35.44], [-12.43, 30], [-15, 30],
      [-15, 25.5], [-24, 25.5], [-24, 17.57], [-94, 17.57], [-94, 38.5], [-110, 38.5],
      [-110, 17.57], [-122, 17.57], [-122, 10.4], [-130, 10.4], [-130, -3], [-122, -3]]],
    lot={'ground': [[-123.06, -18.63], [-21.06, -18.63], [-21.06, -23.16], [0.06, -23.16],
                [0.06, -18.63], [29.94, -18.63], [29.94, -26.81], [90.06, -26.81],
                [90.06, -18.63], [98.94, -18.63], [98.94, -37.61], [119.06, -37.61],
                [119.06, -18.63], [123.06, -18.63], [123.06, -4.06], [130.06, -4.06],
                [130.06, 11.46], [123.06, 11.46], [123.06, 18.63], [7.06, 18.63],
                [7.06, 26.56], [-1.94, 26.56], [-1.94, 31.06], [-4.51, 31.06],
                [-4.51, 34.79], [-1.85, 36.15], [0.85, 38.85], [2.58, 42.24], [3.17, 46.0],
                [2.58, 49.76], [0.85, 53.15], [-1.85, 55.85], [-5.24, 57.58], [-9.0, 58.17],
                [-12.76, 57.58], [-16.15, 55.85], [-18.85, 53.15], [-20.58, 49.76],
                [-21.17, 46.0], [-20.58, 42.24], [-18.85, 38.85], [-16.15, 36.15],
                [-13.49, 34.79], [-13.49, 31.06], [-16.06, 31.06], [-16.06, 26.56],
                [-25.06, 26.56], [-25.06, 18.63], [-92.94, 18.63], [-92.94, 39.56],
                [-111.06, 39.56], [-111.06, 18.63], [-123.06, 18.63], [-123.06, 11.46],
                [-131.06, 11.46], [-131.06, -4.06], [-123.06, -4.06]],
     'surface': 'plaza'},
)


# Local X follows the rolling line, with Acero to the east. The glass
# adaptation retained the high frame and rebuilt the lower north aisle.
GLAZE = silvered("25505b")
BLUE = glass("1e3946")
DARK = "242c2f"
IRON = metal("505455")
BRONZE = metal("6c5348")
CAP = metal("875037")
SOFFIT = "643e30"
SKY = "bcc9c9"
SILL = "cec8b9"
BASE = "848787"
WARM = warm("335059")
STRIP = standing_seam("d08150")
GABLE = metal("bc6340")
HALF = 17.57
RIDGE = 17.05
POST = 7.625


def sheet(m, a, b, c, d, color, thickness=.19):
    # One fold of a metal roof with exposed fascia and shaded underside.
    top = [a, b, c, d]
    under = [(x, y, z-thickness) for x, y, z in top]
    m.quad(*top, color)
    m.quad(*reversed(under), SOFFIT)
    for i in range(4):
        k = (i+1)%4
        m.quad(under[i], under[k], top[k], top[i], CAP)


def canopy(m):
    # Several raised overlapping sections ventilate the old mill roof.
    # Divide the width at the high ridge and at the lower north light.
    m.box(0, -.01, 0, 244.52, 35.59, .37, BASE, top=SILL, bottom=False)
    m.box(0, -3.78, .36, 244, 27.58, 11.69, BLUE, top=False, bottom=False)
    for sign in (-1, 1):
        a = (sign*122, -HALF, 12.05)
        b = (sign*122, 0, RIDGE)
        c = (sign*122, 10.01, 13.96)
        d = (sign*122, 10.01, 12.05)
        loop = [a, d, c, b]
        m.quad(*(loop if sign>0 else list(reversed(loop))), SKY)
    m.quad((122,10.01,12.05),(-122,10.01,12.05),
           (-122,10.01,13.96),(122,10.01,13.96),BLUE)
    m.box(0,13.765,.36,244,7.61,6.29,GLAZE,top=False,bottom=False)
    for sign in (-1,1):
        cap = [(sign*122,10.01,6.65),(sign*122,HALF,6.65),(sign*122,10.01,9.28)]
        m.tri(*(cap if sign>0 else list(reversed(cap))),GLAZE)
    sheet(m, (-123,9.83,9.42), (123,9.83,9.42),
          (123,18.52,6.56), (-123,18.52,6.56), STRIP)
    for i in range(8):
        x0 = -124.4+31.1*i
        x1 = x0+31.1
        rise = .63 if i%2==0 else .06
        cover = standing_seam("cc7348" if i%2 else "db8854")
        # A continuous shadow below each raised fold.
        if i%2==0:
            overhang = .28
            x0 -= overhang
            x1 += overhang
            # Set back the unglazed vent in the shadow of the upper lip.
            m.box((x0+x1)/2,-17.45,12,x1-x0-.62,.22,.72,DARK)
            m.box((x0+x1)/2,9.9,13.84,x1-x0-.62,.22,.78,DARK)
        for south in (True,False):
            y, h = (-18.36,12.03) if south else (10.69,13.91)
            a = (x0,y,h+rise)
            b = (x1,y,h+rise)
            c = (x1,0,RIDGE+rise)
            d = (x0,0,RIDGE+rise)
            sheet(m, *([a,b,c,d] if south else [d,c,b,a]), cover)
            if i%2==0:
                for u,v in ((a,d),(b,c)):
                    m.quad((u[0],u[1],u[2]-.79),u,v,(v[0],v[1],v[2]-.79),DARK)
            if m.detail:
                for k in range(1,8):
                    t = k/8
                    start = along(a,b,t)
                    finish = along(d,c,t)
                    m.wire((*start[:2],start[2]+.043),(*finish[:2],finish[2]+.043),.042,"ad5939")
        m.box((x0+x1)/2,0,RIDGE+rise-.09,x1-x0,.37,.22,GABLE)
        if m.detail:
            for y,h in [(-18.32,11.96),(10.67,13.84)]:
                m.box((x0+x1)/2,y,h+rise-.18,x1-x0,.21,.23,SOFFIT)


def long_walls(m):
    # Keep industrial clerestories dark. Event illumination is localized
    # behind a few lower bays, without random office-window patterns.
    for side in (-1,1):
        a = (-122,-HALF) if side<0 else (122,HALF)
        wall = m.wall(a,(-a[0],a[1]))
        wall.panel(122,.42,244,6.13,GLAZE)
        if side<0:
            wall.panel(122,6.57,244,3.75,SKY)
            wall.box(122,6.48,244.22,.74,.18,IRON,.28)
            wall.panel(122,10.32,244,1.66,BLUE)
        else:
            # The tall inner row is visible above the rebuilt lean-to.
            high = m.wall((122,10.01),(-122,10.01))
            high.panel(122,9.42,244,2.56,SKY,.042)
            high.panel(122,12.01,244,1.87,BLUE,.043)
            high.box(122,11.95,244,.23,.19,IRON,.14)
        for i in range(33):
            p = i*POST
            if m.detail:
                wall.box(p,.36,.28,.45,11.63 if side<0 else 6.1,BRONZE,.15)
                if side>0:
                    high.box(p,9.35,.23,.32,4.55,IRON,.11)
            else:
                wall.panel(p,.36,.32,11.63 if side<0 else 6.1,BRONZE,.14)
                if side>0:
                    high.panel(p,9.35,.32,4.55,IRON,.11)
            if m.detail:
                # Braced steel forks support the rebuilt canopy edge.
                for n in (-1,1):
                    if 0<=p+1.41*n<=244:
                        m.beam(wall.pt(p,4.73,.28),wall.pt(p+1.41*n,6.53,.24),.098,IRON,4)
                if side<0:
                    m.beam(wall.pt(p,10.18,.15),wall.pt(p,11.78,.69),.092,IRON,4)
                if i<32:
                    for k in (1,2,3):
                        x = p+k*POST/4
                        wall.panel(x,.47,.057,6.05,DARK,.076)
                        if side<0:
                            wall.panel(x,10.32,.07,1.62,DARK,.061)
                    for z in (2.18,4.3):
                        wall.panel(p+POST/2,z,POST,.057,DARK,.066)
                    if side<0:
                        wall.panel(p+POST/2,6.66,.073,3.64,IRON,.062)
                    if i%4==0:
                        wall.box(p+.24,.35,.14,.16,5.97,IRON,.24)
            if i in (2,3,10,12,13,15,16,18,19,27,28,30):
                wall.panel(p+POST/2,.58,POST-.53,2.58,WARM,.053)
        wall.box(122,.38,244,.17,.13,IRON,.09)
    for sign in (-1,1):
        wall = m.wall((122*sign,-HALF*sign),(122*sign,HALF*sign))
        wall.panel(HALF,.47,2*HALF,5.91,GLAZE,.043)
        for i in range(9):
            p = 2*HALF*i/8
            y = (p-HALF)*sign
            top = (11.93 if y<=10 else 9.13-(y-10)*.35)
            wall.box(p,.38,.21,.34,top-.48,IRON,.15)
            if y<9:
                wall.panel(p,6.55,.13,5.36,BRONZE,.071)
        if m.detail:
            for j in (2.32,4.31,6.36):
                wall.panel(HALF,j,2*HALF,.087,IRON,.076)
            for z in (7.96,9.69,11.86):
                wall.panel(HALF-3.82*sign,z,27.23,.11,IRON,.091)
            for k in range(17):
                x = HALF+sign*(-17.52+1.67*k)
                wall.panel(x,.49,.065,11.54,DARK,.082)
            for k in range(6):
                y0,y1 = -17.43+k*4.49,-17.43+(k+1)*4.49
                top = 17.02-.287*abs((y0+y1)*.5)
                u,v = HALF+sign*y0,HALF+sign*y1
                m.beam(wall.pt(u,12.03,.099),wall.pt((u+v)*.5,top,.099),.125,IRON,4)
                m.beam(wall.pt(v,12.03,.099),wall.pt((u+v)*.5,top,.099),.125,IRON,4)


def vestibule(m, x0, y0, x1, y1, front, count):
    # Each glazed airlock has a belt of triangulated weathering steel.
    a,b = (x0,y0),(x1,y0)
    c,d = (x1,y1),(x0,y1)
    ring = [a,b,c,d]
    m.prism(ring,0,.25,BASE,cap=SILL)
    m.prism(ring,.24,7.6,GLAZE,cap=False)
    m.box((x0+x1)/2,(y0+y1)/2,7.52,x1-x0+.23,y1-y0+.23,3.49,
          metal("735547"),top=metal("796c63"))
    for i,wall in enumerate(m.walls(ring)):
        if (i-front)%4==2:
            continue
        w = wall.length
        n = count if i==front else max(2,round(w/2.8))
        pitch = w/n
        for j in range(n):
            p = (j+.5)*pitch
            if front==2 and i==front and 3<=j<=6:
                continue
            if i==front:
                wall.panel(p,.26,pitch-.35,3.08,BLUE,.06)
                wall.panel(p,.38,pitch-.61,2.85,WARM,.075)
                if m.detail:
                    wall.box(p,.28,.12,.15,3.08,IRON,.105)
                    for k in (-.22,.22):
                        wall.box(p+k,1.27,.058,.085,.86,SILL,.21)
            if m.detail:
                wall.panel(p,3.54,pitch,.067,BLUE,.078)
                wall.panel(p,5.47,pitch,.067,BLUE,.078)
                for k in (-1,1):
                    m.beam(wall.pt(p+k*pitch*.49,7.67,.27),
                           wall.pt(p,10.86,.27),.11,DARK,4)
            else:
                for k in (-1,1):
                    m.wire(wall.pt(p+k*pitch*.49,7.65,.26),
                           wall.pt(p,10.9,.26),.095,DARK)
        for j in range(n+1):
            if m.detail or j%2==0:
                wall.box(j*pitch,.15,.15,.22,10.84,IRON,.124)
        for z in (7.54,10.85):
            wall.box(w/2,z,w+.25,.22,.16,DARK,.21)
        if i==front:
            wall.box(w/2,.04,w+.65,.95,.24,BASE,.31,top=SILL)
            wall.box(w/2,3.37,w,.27,.17,IRON,.18)
            for p in ((.18,.82) if front==2 else (.18,.5,.82)):
                m.light(*wall.pt(w*p,3.64,.53),5.88,"ffc589")


def workshop(m,x0,x1,y0,y1,rise,ridge):
    # Enclosed transverse motor / service ranges. A continuous gable
    # turns along the eastern shed instead of repeating the mill bays.
    mid = (x0+x1)*.5
    width = x1-x0
    m.box(mid,(y0+y1)/2,0,width+.36,y1-y0+.32,.47,BASE,top=SILL,bottom=False)
    m.box(mid,(y0+y1)/2,.43,width,y1-y0,rise-.43,SKY,top=False,bottom=False)
    for sign in (-1,1):
        y = y0 if sign<0 else y1
        a,b,c = (x0,y,rise),(x1,y,rise),(mid,y,ridge)
        m.tri(*([a,b,c] if sign<0 else [b,a,c]), SKY)
    lower = rise+.14
    for a,b,h,k in [(x0-.48,mid,lower,ridge+.21),(mid,x1+.48,ridge+.21,lower)]:
        sheet(m,(a,y0-.46,h),(b,y0-.46,k),(b,y1+.46,k),(a,y1+.46,h),STRIP)
    front = y0 if y0<0 else y1
    wall = m.wall((x0,front),(x1,front)) if front<0 else m.wall((x1,front),(x0,front))
    wall.panel(width/2,.48,width-.52,rise-1,IRON)
    for i in range(5):
        wall.panel(width*(i+.5)/5,rise*.65,width*.16,rise*.26,BLUE,.08)
        wall.panel(width*(i+.5)/5,.51,width*.16,rise*.46,GLAZE,.08)
        if m.detail:
            wall.box(width*(i+.5)/5,rise*.75,width*.16,.14,.086,BASE,.14)
    for sign in (-1,1):
        a,b = ((x1,y0),(x1,y1)) if sign>0 else ((x0,y1),(x0,y0))
        wall = m.wall(a,b)
        n = 5
        pitch = wall.length/n
        for j in range(n):
            p = (j+.5)*pitch
            wall.panel(p,.58,pitch-.24,rise*.43,GLAZE)
            wall.panel(p,rise*.73,pitch-.32,rise*.22,BLUE)
            if m.detail:
                wall.box(p-pitch/2,.43,.18,.19,rise-.44,BRONZE,.11)


def service(m):
    workshop(m,-110,-94,17.16,38.5,6.15,8.47)
    workshop(m,100,118,-36.55,-16.95,9.44,12.24)
    # South plant wing between the lobby and the southeast transverse bay.
    m.box(60,-21.53,0,58.4,8.68,.58,BASE,top=SILL,bottom=False)
    m.box(60,-21.44,.55,58,8.62,7.64,IRON,top=False,bottom=False)
    sheet(m,(30.47,-26.12,8.31),(89.53,-26.12,8.31),
          (89.53,-17.02,11.29),(30.47,-17.02,11.29),standing_seam("9a5743"))
    for sign in (-1,1):
        x = 60+29*sign
        tri = [(x,-25.75,8.19),(x,-17.22,8.19),(x,-17.22,11.17)]
        m.tri(*(tri if sign>0 else list(reversed(tri))),IRON)
    wall = m.wall((31,-25.75),(89,-25.75))
    for i in range(10):
        p = 2.9+5.8*i
        wall.panel(p,.59,5.26,5.01,BLUE)
        wall.panel(p,5.92,5.26,1.81,SKY)
        if m.detail:
            for j in range(4):
                wall.panel(p,6.02+.51*j,5.15,.13,IRON,.081)
            wall.box(p-2.86,.51,.19,.26,7.54,BRONZE,.15)


def auditorium(m):
    # Twin enclosed metal passages. The upper one has a half-round roof.
    m.box(-9,27.53,0,12,4.94,5.55,GLAZE,top=False,bottom=False)
    sheet(m,(-15.27,25.28,8.87),(-2.73,25.28,8.87),
          (-2.73,30.35,5.57),(-15.27,30.35,5.57),STRIP)
    for x in (-15,-3):
        p = [(x,25.47,5.54),(x,30,5.54),(x,25.47,8.51)]
        m.tri(*(p if x==-3 else list(reversed(p))),BRONZE)
    if m.detail:
        for x in (-15,-3):
            for i in range(3):
                m.box(x,25.59+i*2.14,.04,.19,.18,5.79,IRON)
            m.box(x,27.88,3.81,.12,4.23,.092,IRON)
    for j in range(2):
        dx = -10.42 if j else -7.58
        w = 3.48 if j else 3.04
        z = 4.42 if j else .04
        wall = metal("9faeb6")
        m.box(dx,32,z,w,13.4,2.17,wall,top=False,bottom=True)
        n = 10 if m.detail else 5
        for k in range(n):
            a,b = k*pi/n,(k+1)*pi/n
            def point(a,y):
                return dx+cos(a)*w*.5,y,z+2.15+sin(a)*w*.5
            m.quad(point(a,25.3),point(a,38.7),point(b,38.7),point(b,25.3),wall)
        for sign in (-1,1):
            for k in range(6):
                m.box(dx+sign*w*.5,29.86+1.21*k,z+1.35,.088,1.06,.79,BLUE)
        if m.detail:
            for y in (30.48,32.85,35.26):
                for k in range(n):
                    m.beam(point(k*pi/n,y),point((k+1)*pi/n,y),.052,IRON,4)
    # Staggered steel panels on a shallow, sunken spherical auditorium.
    # Keep facets in the distant mesh, with a coarser angular sampling.
    materials = [silvered(t) for t in ("919693","b1b7b4","777f83","9cacb0","87898b")]
    n = 28 if m.detail else 14
    rows = 9 if m.detail else 5
    last = []
    for j in range(rows):
        t = -.22+(pi/2+.22)*j/rows
        h = max(0,2.438+11.17*sin(t))
        ring = [(-9+11.17*cos(t)*cos(tau*(i+.5*j)/n),
                 46+11.17*cos(t)*sin(tau*(i+.5*j)/n),h) for i in range(n)]
        if j:
            for i in range(n):
                k = (i+1)%n
                m.tri(last[i],last[k],ring[i],materials[(i*3+j*7+i*j)%5])
                m.tri(ring[i],last[k],ring[k],materials[(i+4*j+3*i*j)%5])
        last = ring
    for i in range(n):
        m.tri(last[i],last[(i+1)%n],(-9,46,13.608),materials[i%5])
    for angle in (0,pi*.6,pi):
        m.light(-9+11.39*cos(angle),46+11.39*sin(angle),.78,6.65,"9cb3c7")


def build(m):
    canopy(m)
    long_walls(m)
    vestibule(m,-20,-22.1,-1,-17.2,0,6)
    vestibule(m,121.83,-3,129,10.4,1,5)
    vestibule(m,-130,-3,-121.83,10.4,3,5)
    vestibule(m,-24,10.24,6,25.5,2,10)
    service(m)
    auditorium(m)
