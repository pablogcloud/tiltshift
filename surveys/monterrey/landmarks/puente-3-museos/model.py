"""Puente de los museos · Monterrey, Nuevo León. Local city study."""
from art import clear_glass, metal, pavers, lit

PLACE = {'name': 'Puente de los museos',
 'at': [-100.306702206, 25.671156691],
 'angle': 0,
 'group': 'bridge',
 'view': [0, 0, 8.75, 20.35, 66, 109],
 'detail': 80,
 'offset': 6.25}

PORTALS = [[(-9.07, -7.66), (-4.24, -8.36)], [(4.22, 8.18), (9.09, 7.84)]]


def build(m):
    # Each end lies in its own façade plane.
    def point(u, t, z):
        a, b = PORTALS
        def axis(i):
            return (1-t)*((1-u)*a[0][i]+u*a[1][i])+t*((1-u)*b[0][i]+u*b[1][i])
        return axis(0), axis(1), z

    frame = metal("394346")
    for z, h, tint in [(.7, .29, frame), (4.22, .26, metal("5a554b"))]:
        base = [point(u, t, 0)[:2] for u,t in [(0,0),(1,0),(1,1),(0,1)]]
        m.prism(base, z, z+h, tint, bottom=True)
    for u in [0, 1]:
        v = .04 if not u else .96
        m.quad(point(v,0,.99), point(v,1,.99), point(v,1,4.22), point(v,0,4.22),
               clear_glass("8baeb3"))
        for j in range(7):
            t = j/6
            m.beam(point(u,t,.95), point(u,t,4.25), .11, frame, 4)
            if j < 6:
                z, h = (1,4.22) if j%2 else (4.22,1)
                m.beam(point(u,t,z), point(u,t+1/6,h), .106, frame, 4)
                if m.detail:
                    m.beam(point(u,t,h), point(u,t+1/6,z), .058, frame, 4)
                    m.beam(point(v,t+1/12,1), point(v,t+1/12,4.22), .04, frame, 4)
        for z in (1.15, 3.97):
            m.beam(point(u,0,z), point(u,1,z), .085, frame, 4)
    for j in range(6):
        t = (j+.5)/6
        m.beam(point(.16,t,4.13), point(.84,t,4.13), .054, lit("ffe3b6"), 4)
        if m.detail:
            m.beam(point(0,t,4.48), point(1,t,4.48), .045, frame, 4)
            m.beam(point(0,t,.77), point(1,t,.77), .1, frame, 4)
        if j%2:
            m.light(*point(.5,t,3.88), 4.2, "ffce89")

    # Foundations appear at the canal cut. Keep the openings clear.
    for a, b, back in [((-25.03,11.10),(44,6.71),6), ((-51,-5.1),(44,-11.8),-9)]:
        u,v=a
        w,h=b
        ring=[a,b,(w,h+back),(u,v+back)]
        m.prism(ring if back>0 else ring[::-1],-6.25,.03,"ae9175",cap="d5c1a4")
        m.beam((u,v,.04),(w,h,.04),.15,"eddbbf",4)
        if m.detail:
            for j in range(1,20):
                i=u+(w-u)*j/20
                k=v+(h-v)*j/20
                m.box(i,k,-6.2,.29,.29,6.17,"c4ac8d")
                if j%3==1:
                    m.light(i,k-(.3 if back>0 else -.3),-4.95,4.8,"ffcf93",True)

        if back > 0:
            # The low promenade sits under the link, between the lowered
            # museum entrance and the water. Its western end meets the dock.
            m.prism([(u,v-5.5),(w,h-4.58),(w,h),(u,v)],-6.25,-5.69,
                    "a38767",cap=pavers("d6bf9f"))
            for j in range(21):
                x=u+(w-u)*j/20
                y=v+(h-v)*j/20
                if j%4==1:
                    m.box(x,y-.12,-5.58,2.62,.29,3.39,"695948")
                    for side in (-1,1):
                        m.box(x+side*1.18,y-.32,-5.46,.092,.11,3.07,frame)
                    m.box(x,y-.43,-2.27,2.84,.88,.17,"a07855")
                    m.box(x,y-.58,-2.35,2.38,.12,.09,lit("ffd28f"))
                elif m.detail:
                    m.box(x,y-.65,-5.69,2.08,.56,.44,"816246",top="c19562")
            # Upper parapet stops on both sides of the glazed passage.
            for left,right in [(u,3.85),(9.6,w)]:
                slope=(h-v)/(w-u)
                for z in (.56,1.1):
                    m.beam((left,v+(left-u)*slope,z),(right,v+(right-u)*slope,z),
                           .06,frame,4)
                bays=round((right-left)/2.5)
                for j in range(bays+1):
                    x=left+(right-left)*j/bays
                    m.box(x,v+(x-u)*slope,.03,.1,.11,1.1,frame)
