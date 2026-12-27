"""Nave Ruedas · Niños CONARTE · Monterrey, Nuevo León. Local city study."""
from art import brick, glass, metal, standing_seam, warm, pavers

PLACE = {'name': 'Nave Ruedas · Niños CONARTE',
 'at': [-100.283621605, 25.677067997],
 'angle': -18.4,
 'group': 'building',
 'view': [-5, 1, 4, 19.15, 57, 128],
 'detail': 135,
 'replace': [[0, 0, 59.5, 18.7]],
 'clear': [[-1.7, 0, 64, 19.2]]}

STONE = brick("c2a286")
TRIM = "e5c8a1"
DARK = "483631"
OCHRE = metal("ecb622")


def build(m):
    m.box(0,0,-1.15,59.6,17.8,1.55,"938070",bottom=False)
    m.box(0,0,.4,59,17.25,6.98,STONE,top=False,bottom=False)
    for side in (-1,1):
        a=side*29.5
        m.tri((a,-side*8.625,7.38),(a,side*8.625,7.38),(a,0,10.37),STONE)
        # Walk outside the long face so its reveals face away from the ridge.
        wall=m.wall((a,side*8.625),(-a,side*8.625))
        for j in range(13):
            s=(j+.5)*59/13
            if j%4 in (1,2):
                wall.arch(s,.54,2.52,4.77,DARK,n=8)
                wall.arch(s,.66,2.1,4.41,warm("946343") if j%4==1 else glass("594e4c"),out=.12,n=8)
            else:
                for z in (.64,3.61):
                    wall.panel(s,z,2.66,2.18,DARK)
                    wall.panel(s,z+.15,2.3,1.9,glass("596364"),.09)
                    if m.detail:
                        wall.box(s,z-.12,2.95,.32,.18,TRIM,.09)
            if m.detail:
                wall.box(s,.58,.082,.095,4.46,DARK,.15)
                wall.box(s-2.14,.36,.39,.43,7.07,TRIM,.13)
        # Shell and continuous vented lantern.
        m.quad((-30,0,10.42),(-30,side*9.22,7.39),
               (30,side*9.22,7.39),(30,0,10.42),standing_seam("cc7d4b"))
        m.box(0,side*9.16,7.17,60,.22,.23,"8d5437")
        m.box(0,side*1.36,9.9,51,.23,.78,DARK)
        if m.detail:
            for k in range(-12,13):
                m.box(k*2,side*1.48,9.94,.09,.11,.77,TRIM)
    m.box(0,0,10.61,51.56,3.26,.31,metal("ad6337"))
    for side in (-1,1):
        m.box(-29.64,side*5.22,1.12,.24,4.42,5.18,OCHRE)
        m.box(29.6,side*5,1,.19,4.12,4.64,DARK)
        if m.detail:
            for k in range(18):
                m.box(-29.8,side*5.22,1.24+k*.275,.12,4.35,.075,"c48a19")
    m.box(-30.91,0,.36,2.98,5.4,5.82,glass("493d33"))
    for z in (.4,3.14,6.08):
        m.box(-30.91,0,z,3.12,5.7,.23,OCHRE)
    for y in (-2.73,0,2.73):
        m.box(-32.43,y,.36,.21,.18,5.91,OCHRE)
    m.box(-32.41,0,.57,.1,3.9,2.48,warm("97754b"))
    m.box(-32.5,0,.55,.15,.13,2.53,DARK)
    with m.drape():
        m.box(-32.95,0,.13,6.56,18,.17,pavers("c9bba4"),bottom=False)
    for j in range(5):
        m.light(-26+j*13,9.31,.8,4.48,"ffce85",True)
    m.light(-32.92,0,4.22,6.2,"ffcc6e")
