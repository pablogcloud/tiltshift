"""Puente de la laguna de Fundidora · Monterrey, Nuevo León. Local study."""
from math import hypot
from art import circle, lit, metal, pavement

PLACE = {'name': 'Puente de la laguna de Fundidora',
 'at': [-100.288548057, 25.674838419],
 'angle': 0,
 'group': 'bridge',
 'view': [0, 0, 2.7, 19.25, 57, 67],
 'detail': 100,
 'roadCut': [[(-7.337, 21.46), (-3.543, 22.36), (6.137, -18.43), (2.343, -19.33)],
             [(2.703, -17.68), (5.777, -20.08), (-1.813, -29.8), (-4.887, -27.4)],
             [(10.095, -3.953), (13.525, -5.807), (5.955, -19.807), (2.525, -17.953)],
             [(-6.561, 23.506), (-4.319, 20.314), (-29.129, 2.894), (-31.371, 6.086)],
             [(-4.044, 27.936), (-0.716, 25.904), (-3.776, 20.894), (-7.104, 22.926)],
             [(20.025, 43.243), (22.095, 39.937), (-1.345, 25.267), (-3.415, 28.573)]],
 'overpassCut': [[(-7.337, 21.46), (-3.543, 22.36), (6.137, -18.43), (2.343, -19.33)],
                 [(2.703, -17.68), (5.777, -20.08), (-1.813, -29.8), (-4.887, -27.4)],
                 [(10.095, -3.953), (13.525, -5.807), (5.955, -19.807), (2.525, -17.953)],
                 [(-6.561, 23.506), (-4.319, 20.314), (-29.129, 2.894), (-31.371, 6.086)],
                 [(-4.044, 27.936), (-0.716, 25.904), (-3.776, 20.894), (-7.104, 22.926)],
                 [(20.025, 43.243), (22.095, 39.937), (-1.345, 25.267), (-3.415, 28.573)]],
 'clear': [[(-7.337, 21.46), (-3.543, 22.36), (6.137, -18.43), (2.343, -19.33)],
           [(2.703, -17.68), (5.777, -20.08), (-1.813, -29.8), (-4.887, -27.4)],
           [(10.095, -3.953), (13.525, -5.807), (5.955, -19.807), (2.525, -17.953)],
           [(-6.561, 23.506), (-4.319, 20.314), (-29.129, 2.894), (-31.371, 6.086)],
           [(-4.044, 27.936), (-0.716, 25.904), (-3.776, 20.894), (-7.104, 22.926)],
           [(20.025, 43.243), (22.095, 39.937), (-1.345, 25.267), (-3.415, 28.573)]]}


def boardwalk(m, path, half, arch, tint):
    # Mitred sections keep the paving connected through bends.
    axes = []
    for (x,y,_), (u,v,_) in zip(path,path[1:]):
        d=hypot(u-x,v-y)
        axes.append(((v-y)/d,(x-u)/d))
    def edge(i,s):
        a,b=axes[max(0,i-1)]
        c,d=axes[min(len(axes)-1,i)]
        k=s/(1+a*c+b*d)
        return (a+c)*k,(b+d)*k

    for i,((x,y,z),(u,v,h)) in enumerate(zip(path,path[1:])):
        length=hypot(u-x,v-y)
        n=max(2,round(length/(1.84 if m.detail else 5.5)))
        def point(t,s,d):
            a,b=edge(i,s)
            c,e=edge(i+1,s)
            return (x+a)*(1-t)+(u+c)*t,(y+b)*(1-t)+(v+e)*t,z*(1-t)+h*t+arch*t*(1-t)*4+d
        for j in range(n):
            a,b=j/n,(j+1)/n
            m.quad(point(a,-half,0),point(a,half,0),point(b,half,0),point(b,-half,0),pavement(tint))
            m.quad(point(a,half,-.36),point(a,-half,-.36),point(b,-half,-.36),point(b,half,-.36),"785d51")
            for s in (-half,half):
                m.quad(point(a,s,-.36),point(b,s,-.36),point(b,s,.06),point(a,s,.06),"986446")
                m.beam(point(a,s,.97),point(b,s,.97),.082,metal("4b4038"),4)
                m.beam(point(a,s,0),point(a,s,1),.065,"675346",4)
                if m.detail:
                    for level in (.32,.63):
                        m.wire(point(a,s,level),point(b,s,level),.026,"725642")
                    m.beam(point(a,s,-.25),point(b,s,-.25),.068,"d7b284",4)
        for s in (-half,half):
            m.beam(point(1,s,0),point(1,s,1),.071,"675346",4)
            if abs(h-z)<1.1 and length>12:
                m.light(*point(.5,s,.94),4.1,"ffd395",True)
                if m.detail:
                    m.beam(point(.5,s,.94),point(.5,s,1.19),.12,lit("ffe1ad"),6)


ROUTES = [[(4.24, -18.88, 4.52), (-5.44, 21.91, 4.0)],
 [(-3.35, -28.6, -0.2), (4.24, -18.88, 4.52)],
 [(4.24, -18.88, 4.52), (11.81, -4.88, -0.04)],
 [(-30.25, 4.49, 0.23), (-5.44, 21.91, 4.0)],
 [(-5.44, 21.91, 4.0), (-2.38, 26.92, 3.66), (21.06, 41.59, 0.18)]]


def build(m):
    for i,p in enumerate(ROUTES):
        boardwalk(m,p,1.73 if i==0 else 1.45,.11 if i==0 else 0,"dabb95")
    for x,y,z in ROUTES[0]:
        # Anchor the stem inland, not concentrically under the landing.
        # The eccentric head transfers back toward the surveyed deck.
        side = 1 if y > 0 else -1
        u,v = x-.68, y+1.15*side
        m.column(u,v,-1.28,.94,z-.25,"afa387",12,upper=.83)
        m.prism(circle(u,v,.83,12),z-1.53,z-.69,"bdaf90",
                roof=circle(x-.33,y+.56*side,1.61,12))
        m.column(x,y,z-.69,2.44,.71,"a58968",16,cap="ddbb8e")
        m.light(x,y,z+1.4,6,"ffd59a",True)
    for p in ROUTES[1:]:
        for (x,y,z),(u,v,h) in zip(p,p[1:]):
            if abs(h-z)<1:
                continue
            # Shallow treads sit just above the sloping steel stringers.
            if h<z:
                x,y,z,u,v,h=u,v,h,x,y,z
            n=round((h-z)/(.18 if m.detail else .42))
            dx,dy=u-x,v-y
            a,b=dy/hypot(dx,dy)*1.38,-dx/hypot(dx,dy)*1.38
            def pt(j,sign,level):
                return x+dx*j/n+sign*a,y+dy*j/n+sign*b,z+(h-z)*level/n+.046
            for j in range(n):
                m.quad(pt(j,-1,j+1),pt(j,1,j+1),pt(j+1,1,j+1),pt(j+1,-1,j+1),"dab98f")
                m.quad(pt(j,-1,j),pt(j,1,j),pt(j,1,j+1),pt(j,-1,j+1),"aa8c69")
