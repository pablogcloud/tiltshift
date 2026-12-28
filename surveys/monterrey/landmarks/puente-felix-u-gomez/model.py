"""Puente Félix U. Gómez · Monterrey, Nuevo León. Local study."""
from art import metal, pavement, lit

PLACE = {'name': 'Puente Félix U. Gómez',
 'at': [-100.298409927, 25.672437336],
 'angle': -7.1141,
 'group': 'bridge',
 'view': [0, 14, 6, 17.65, 60, 60],
 'detail': 260,
 'roadCut': [[0, 99.3, 18.7, 429.5]],
 'overpassCut': [[0, 99.3, 18.7, 429.5]],
 'clear': [[0, 99.3, 18.7, 429.5]]}

# The Monterrey pack uses the 519 m test pool here. The south and north
# approach elevations below are adjusted to its existing two-metre grid.
SUPPORTS = [-92, -60, -26, 23, 52, 79, 109, 139, 169, 199, 229, 259, 289]


def road(y):
    grades = [(-115.5,.27), (-92,1.59), (-60,3.56),
              (-26,5.44), (23,6.78), (79,7.47), (169,8.66),
              (229,8.37), (259,6.64), (289,4.38), (314.1,2.29)]
    for (a,h),(b,k) in zip(grades,grades[1:]):
        if y <= b:
            return h+(k-h)*(y-a)/(b-a)
    return grades[-1][1]


def build(m):
    paint = pavement("777778")
    def strip(a,b,u,v,h,tint):
        m.quad((u,a,road(a)+h),(v,a,road(a)+h),(v,b,road(b)+h),(u,b,road(b)+h),tint)
    def wall(a,b,x,z,t,paint):
        m.quad((x,a,road(a)+z),(x,b,road(b)+z),(x,b,road(b)+t),(x,a,road(a)+t),paint)

    stations = [-115.5,*SUPPORTS,314.1]
    for a,b in zip(stations,stations[1:]):
        strip(a,b,-9.3,9.3,0,paint)
        strip(a,b,-1.52,1.52,.21,"bbb4a3")
        strip(a,b,9.3,-9.3,-.63,"9d978b")
        for s in (-1,1):
            wall(a,b,s*1.52,0,.21,"ded6c3")
            wall(a,b,s*9.3,-.63,.88,"c1b6a0")
            wall(a,b,s*8.99,0,.88,"a69e8e")
            strip(a,b,s*9.145-.155,s*9.145+.155,.88,"e4d3b1")
            strip(a,b,s*8.67-.065,s*8.67+.065,.04,"f0e8d7")
            strip(a,b,s*1.81-.075,s*1.81+.075,.04,"ebbc61")
            if m.detail:
                for x in (2.6,5.2,8.1):
                    wall(a,b,s*x,-1.15,-.62,"8e8172")
                    strip(a,b,s*x+.32,s*x-.32,-1.15,"837769")
                k=a+1
                while k<b-1:
                    strip(k,min(k+3,b),s*5.19-.08,s*5.19+.08,.04,"efeada")
                    k+=7
        if a == -115.5 or b == 314.1:
            for s in (-1,1):
                m.quad((s*9.2,a,-1),(s*9.2,b,-1),(s*9.2,b,road(b)-.6),(s*9.2,a,road(a)-.6),"b5a78c")
    for i,y in enumerate(SUPPORTS):
        h=road(y)
        for s in (-1,1):
            m.column(s*4.76,y,-1,1.08,h-.28,"b6aea0",10)
            if m.detail and i%2==1:
                x=s*9.12
                m.column(x,y,h+.8,.13,6.3,metal("76766e"),6,upper=.08)
                m.beam((x,y,h+7),(s*7.46,y,h+7.37),.088,"8a877a",4)
                m.box(s*7.46,y,h+7.31,1,.46,.12,lit("ffdfa9"))
                m.light(s*7.46,y,h+7.27,10,"ffdcaa",True)
        m.box(0,y,h-1.57,17.9,1.9,.9,"c2b9aa")
