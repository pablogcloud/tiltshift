"""Soissons Landing, the pair of historic ferry slips at the north tip of
Governors Island. Two red lift gantries carry hinged transfer bridges, and
timber pile racks guide the ferries in.

Local x is east, y north. Heights are above the harbor. Each slip also has its
own frame: u runs along the gantry, v out toward Manhattan.
"""
from math import atan2, cos, hypot, pi, radians, sin
from art import lit, metal, room_window

ROOF = 16.15            # surveyed 53 ft
DECK = 1.73             # surveyed platform level
SHORE = 1.95            # abutment, level with the map's shore
GIRDER = 12.35          # underside of the machine house
SILL = 13.25

RED = "8c2f34"
RIB = "7a272d"
SEAM = "9c3b3f"
ROOFING = "b9696a"
STEEL = metal("82282f")
CONCRETE = "aaa497"
PLANK = ("8a6a50", "7b5d46")
PLATE = metal("7d6558")
WALK = "c3c3a3"
GRAPHITE = metal("3d434a")
YELLOW = "e0b23a"
RAIL = metal("b9bfc0")
PILE = ("5e5148", "6d5f53", "52473f")
TOP = ("aaa08f", "c0b7a5", "8f8576")
WALE = "4b413a"
DARK = "39332f"
GREEN = "2f5b4b"

# Gantry center, turn, length and depth from the city footprints.
# Then the transfer bridge: half width, center offset at the shore and its reach inland.
SLIPS = [dict(at=(-20.45,-20.5), turn=radians(-13), long=14.68, deep=4.4, half=3.45, shore=(.05,-22.4), mast=True),
         dict(at=(-.1,-26.85), turn=radians(-36), long=15.3, deep=4.5, half=4.05, shore=(.41,-25.5), mast=False)]

# Survey edges of the pile racks: the face a ferry touches, then the back.
WEST_FACE = [(-24.6,-15.4),(-25.9,-8.5),(-26.2,-2.8),(-25.6,2.8),(-23.3,14.3),(-16.9,50.3)]
WEST_BACK = [(-28.1,-15.8),(-28.8,-8.7),(-28.7,-4.4),(-28.1,-.1),(-26.4,13.3),(-20.1,51.8)]
LOOP_OUT = [(-13.6,-19.4),(-10.6,-16),(1.7,14),(2.7,15.5),(4.2,16.8),(6.4,17.2),(8.8,16.8),(10.4,14.8),
            (11.4,12),(11.4,9.2),(10.8,7.6),(9,4.2),(-1.1,-14.8),(-2.1,-18.3)]
LOOP_IN = [(-10.6,-21),(-7.5,-14.5),(.9,4),(5.4,13.3),(6,13.5),(6.7,13.6),(7.4,13.4),(8,13),
           (8.4,12.3),(8.5,11.4),(7.9,9.9),(5.4,3),(-3.1,-14),(-5.1,-18.1)]
EAST_FACE = [(11.2,-26.7),(14.5,-24),(16.8,-21.4),(45.2,17.4)]
EAST_BACK = [(11.9,-28.3),(16.1,-26.9),(22.8,-19.1),(48.2,15.1)]

# Stray survey pavement on the water beside the eastern bridge.
STRAY = [(-23.5,-41),(-13.6,-46),(4,-32),(-3,-22),(-10,-22)]

PLACE = dict(name="Soissons Landing", at=[-74.01505,40.69343], angle=0, group="attraction",
             order=40, anchor=[-10,-23,17], view=[-3,-14,5,18.75,58,28], detail=90,
             area=[(-31,-22),(-29,-42),(-11.5,-50.5),(7,-35.5),(16.5,-27.5),(49,15),(46,18.5),(10,18),(-17,51),(-21,52.5)],
             replace=[[(-27.1,-16.7),(-28.1,-21),(-13.8,-24.3),(-12.8,-20)],
                      [(-5,-20.5),(-7.6,-24.2),(4.8,-33.2),(7.4,-29.5)]],
             clear=[[(-29,-40),(-10.5,-48.5),(9,-34),(-1,-16),(-26,-15)]],
             roadCut=[STRAY], outlineCut=[STRAY],
             pierCut=[[(-32,-41),(-11.5,-51),(8,-37),(50,14),(49,19),(-17,54),(-22,54)]])


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def spread(face, back, step):
    """Matching points on both edges of a rack, about step metres apart."""
    out = []
    for i in range(len(face)-1):
        a,b,c,d = face[i],face[i+1],back[i],back[i+1]
        n = max(1,round(hypot(b[0]-a[0],b[1]-a[1])/step))
        out += [(mix(a,b,k/n),mix(c,d,k/n)) for k in range(n)]
    return out+[(face[-1],back[-1])]


def rack(m, face, back, rakers=False):
    """Close-set timber piles, tied by wales, with an open middle."""
    near = m.detail
    pairs = spread(face,back,1.25 if near else 3.9)
    for i,(p,q) in enumerate(pairs):
        if near and hypot(p[0]-q[0],p[1]-q[1])<.6:
            continue
        for j,t in enumerate((.09,.5,.91) if near else (.12,.88)):
            if j==1 and near and i%2:
                continue
            x,y = mix(p,q,t)
            h = 4.15+.16*((i*7+j*5)%5)-(.35 if j==1 and near else 0)
            m.column(x,y,-1,.27 if near else .5,h+1,PILE[(i+j)%3],5 if near else 4,
                     cap=TOP[(i*3+j)%3],phase=i)
        if rakers and p[1]>-12 and i%(2 if near else 3)==0:
            # Slanting braces on the side away from the slip.
            dx,dy = q[0]-p[0],q[1]-p[1]
            k = 1/hypot(dx,dy)
            a = mix(p,q,.95)
            m.beam((*a,3.4),(a[0]+dx*k*1.8,a[1]+dy*k*1.8,-.6),.2 if near else .32,PILE[i%3],4 if near else 3)
    # Horizontal wales on both faces. The lower one is deep enough to read as a wall.
    for edge,out in ((face,-1),(back,1)):
        for i,(a,b) in enumerate(zip(edge,edge[1:])):
            length = hypot(b[0]-a[0],b[1]-a[1])
            if length<.5 and not near:
                continue
            c = mix(a,b,.5)
            turn = atan2(b[1]-a[1],b[0]-a[0])
            m.box(*c,.3,length+.1,.22,1.5,DARK,turn,bottom=False)
            m.box(*c,2.65,length+.1,.26,.42,WALE,turn)
    if near:
        for i,(p,q) in enumerate(pairs[1::3]):
            m.beam((*mix(p,q,.02),3.2),(*mix(p,q,.98),3.2),.13,WALE,4)


def cluster(m, x, y, r):
    """Bound pile dolphin at the seaward end of a rack."""
    n = 9 if m.detail else 5
    for i in range(n):
        a = 2*pi*i/n
        m.column(x+r*cos(a),y+r*sin(a),-1,.3 if m.detail else .5,5.75+.12*(i%3),PILE[i%3],5 if m.detail else 4,cap=TOP[1])
    m.column(x,y,-1,.42,6.1,PILE[0],5,cap=TOP[1])
    m.column(x,y,3.3,r+.36,.3,WALE,10 if m.detail else 6)


class Slip:
    def __init__(self, m, info):
        self.m = m
        self.__dict__.update(info)

    def xy(self, u, v):
        c,s = cos(self.turn),sin(self.turn)
        return self.at[0]+u*c-v*s, self.at[1]+u*s+v*c

    def pt(self, u, v, z):
        return (*self.xy(u,v),z)

    def box(self, u, v, z, w, d, h, tint, **kw):
        self.m.box(*self.xy(u,v),z,w,d,h,tint,self.turn,**kw)

    def beam(self, a, b, r, tint, n=4):
        self.m.beam(self.pt(*a),self.pt(*b),r,tint,n)

    def tower(self, side):
        m = self.m
        outer,inner = self.long/2-.2,self.long/2-2.55
        flare = 1.35
        low,high = DECK+.35,GIRDER+.05
        d = self.deep/2-.25
        def leg(k, v, t):
            u = inner if k==0 else outer+flare*(1-t)
            return side*u,v,low+(high-low)*t
        # Concrete base, running out past the machine house above.
        c = side*(inner+outer+flare)/2
        self.box(c,0,-1,outer+flare-inner+1.1,self.deep+1,DECK+1,CONCRETE,bottom=False)
        bays = 6 if m.detail else 3
        thin = 3
        for k in (0,1):
            for v in (-d,d):
                self.beam(leg(k,v,0),leg(k,v,1),.17,STEEL,4)
                if m.detail:
                    self.box(leg(k,v,0)[0],v,DECK,.7,.7,.4,CONCRETE,bottom=False)
        r = .075 if m.detail else .1
        for i in range(bays):
            p,q = i/bays,(i+1)/bays
            faces = [((0,-d),(1,-d)),((0,d),(1,d)),((0,-d),(0,d)),((1,-d),(1,d))]
            for n,(a,b) in enumerate(faces):
                self.beam(leg(*a,q),leg(*b,q),r,STEEL,thin)
                self.beam(leg(*a,p),leg(*b,q),r,STEEL,thin)
                if m.detail or n<2:
                    self.beam(leg(*b,p),leg(*a,q),r,STEEL,thin)
        # Counterweight inside the frame.
        self.box(side*(inner+1.15),0,5.1,1.1,1.9,1.9,RIB)
        if m.detail:
            for v in (-.6,.6):
                m.wire(self.pt(side*(inner+1.15),v,7),self.pt(side*(inner+1.15),v,GIRDER),.035,"33373a")
            # Rail along the edge of the base.
            far = side*(outer+flare+.4)
            for z in (.55,1.05):
                self.beam((far,-d-.6,DECK+z),(far,d+.6,DECK+z),.035,STEEL,3)
                self.beam((side*(inner+.2),-d-.6,DECK+z),(far,-d-.6,DECK+z),.035,STEEL,3)
            for t in (-1,-.33,.33,1):
                self.beam((far,t*(d+.6),DECK),(far,t*(d+.6),DECK+1.05),.035,STEEL,3)
        if side<0:
            # Corrugated control shed at the foot of the western tower.
            self.box(side*(inner+1.75),-.2,DECK,2.1,3.1,2.75,RED,top=ROOFING,bottom=False)

    def house(self):
        m = self.m
        w,d = self.long,self.deep
        self.box(0,0,GIRDER,w-.2,d-.2,SILL-GIRDER,RIB,top=False)
        # The roof falls gently toward the island.
        tall,short = ROOF,ROOF-.4
        ring = [(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]
        z = (short,short,tall,tall)
        for i in range(4):
            j = (i+1)%4
            m.quad(self.pt(*ring[i],SILL),self.pt(*ring[j],SILL),self.pt(*ring[j],z[j]-.12),self.pt(*ring[i],z[i]-.12),RED)
        m.quad(*[self.pt(*ring[i],SILL) for i in (3,2,1,0)],RIB)
        eave = [(u*(1+.3/w),v*(1+.4/d)) for u,v in ring]
        for i in range(4):
            j = (i+1)%4
            m.quad(self.pt(*eave[i],z[i]-.16),self.pt(*eave[j],z[j]-.16),self.pt(*eave[j],z[j]),self.pt(*eave[i],z[i]),RIB)
        m.quad(*[self.pt(*eave[i],z[i]) for i in range(4)],ROOFING)
        for face in (-1,1):
            v = face*d/2
            top = (short if face<0 else tall)-.16
            if m.detail:
                # Broad corrugations, kept shallow so they stay quiet at a distance.
                n = 22
                for i in range(n):
                    u = (i+.5)*w/n-w/2
                    out = v+face*.05
                    a,b = u-.09,u+.09
                    if face>0:
                        a,b = b,a
                    m.quad(self.pt(a,out,SILL),self.pt(b,out,SILL),self.pt(b,out,top),self.pt(a,out,top),SEAM)
            for f in (-.385,-.13,.15,.4):
                u = f*w
                a,b = (u-.55,u+.55) if face<0 else (u+.55,u-.55)
                if m.detail:
                    self.box(u,v+face*.05,14.4,1.36,.14,1.02,RIB)
                paint = room_window("6d7f86",*self.pt(u,v,14.5))
                out = v+face*(.15 if m.detail else .06)
                m.quad(self.pt(a,out,14.52),self.pt(b,out,14.52),self.pt(b,out,15.3),self.pt(a,out,15.3),paint)
                if m.detail:
                    self.box(u,v+face*.16,14.5,.06,.05,.82,RIB)
                    self.box(u,v+face*.16,14.88,1.1,.05,.06,RIB)
        if m.detail:
            for i in range(9):
                u = (i+.5)*w/9-w/2
                self.beam((u,-d/2,short+.03),(u,d/2,tall+.03),.05,"a65a5c",3)
            # Brackets hanging below the girder.
            for u in (-1.9,1.9):
                self.box(u,-.6,GIRDER-.55,.35,1.7,.55,RIB)
        if self.mast:
            self.beam((.2,.2,ROOF-.3),(.2,.2,ROOF+1.4),.11,metal("d6d8d5"))
            self.beam((.2,.2,ROOF+1.4),(.2,.2,ROOF+9.5),.05,metal("e4e6e3"),3)
        else:
            self.beam((w/2-.4,0,ROOF-.3),(w/2+1.5,0,ROOF+4.2),.045,metal("d6d8d5"),3)

    def bridge(self):
        """Fixed approach, then the hinged span that rides the tide."""
        m = self.m
        w = self.half
        off,start = self.shore
        hinge = start+7.2
        end = self.deep/2+.35
        def shift(v):
            return off*max(0,min(1,(v+2)/(start+2)))
        def level(v):
            if v<=hinge:
                return SHORE+(DECK+.42-SHORE)*(v-start)/(hinge-start)
            return DECK+.42-.55*(v-hinge)/(end-hinge)
        def strip(u0, u1, v0, v1, tint, up=0):
            m.quad(self.pt(u0+shift(v0),v0,level(v0)+up),self.pt(u1+shift(v0),v0,level(v0)+up),
                   self.pt(u1+shift(v1),v1,level(v1)+up),self.pt(u0+shift(v1),v1,level(v1)+up),tint)
        road = w-1.5
        for v0,v1 in ((start,hinge-.06),(hinge+.06,end)):
            # Solid sides and underside.
            for s in (-1,1):
                a,b = self.pt(s*w+shift(v0),v0,level(v0)),self.pt(s*w+shift(v1),v1,level(v1))
                if s<0:
                    a,b = b,a
                m.quad((*a[:2],a[2]-.75),(*b[:2],b[2]-.75),b,a,GRAPHITE)
                u0,u1 = (-w,-road) if s<0 else (road,w)
                strip(u0,u1,v0,v1,WALK)
            m.quad(self.pt(-w+shift(v1),v1,level(v1)-.75),self.pt(w+shift(v1),v1,level(v1)-.75),
                   self.pt(w+shift(v0),v0,level(v0)-.75),self.pt(-w+shift(v0),v0,level(v0)-.75),DARK)
            n = max(1,round((v1-v0)/1.15)) if m.detail else 1
            for i in range(n):
                strip(-road,road,v0+(v1-v0)*i/n,v0+(v1-v0)*(i+1)/n,PLANK[i%2])
            for s in (-1,1):
                strip(s*1.05-.34,s*1.05+.34,v0,v1,PLATE,.05)
        a,b = self.pt(w,end,level(end)),self.pt(-w,end,level(end))
        m.quad((*a[:2],a[2]-.75),(*b[:2],b[2]-.75),b,a,GRAPHITE)
        # Steel lip toward the ferry, and concrete below the shore end.
        self.box(0,end+.22,level(end)-.3,2*road,.5,.32,YELLOW)
        self.box(off,start+.55,-1,2*w+.6,1.5,SHORE+.62,CONCRETE,bottom=False)
        self.box(shift(hinge),hinge,-1,2*w+.3,1.1,level(hinge)+.2,CONCRETE,bottom=False)
        for s in (-1,1):
            # Low girders between road and footways, with rounded yellow noses.
            u = s*(road+.02)
            v0,v1 = hinge+.6,end-.5
            for lo,hi,z0,z1,tint in ((v0,v1,0,.85,GRAPHITE),):
                for sx in (-1,1):
                    p,q = (u+sx*.2+shift(lo),lo),(u+sx*.2+shift(hi),hi)
                    if sx<0:
                        p,q = q,p
                    m.quad(self.pt(*p,level(p[1])+z0),self.pt(*q,level(q[1])+z0),
                           self.pt(*q,level(q[1])+z1),self.pt(*p,level(p[1])+z1),tint)
                strip(u-.2,u+.2,lo,hi,metal("58616a"),z1)
            for v in (v0,v1):
                self.box(u+shift(v),v,level(v)-.02,.46,.55,.9,YELLOW,bottom=False)
            self.box(u+shift(start+3.4),start+3.4,level(start+3.4)-.1,.3,5.4,.45,CONCRETE,bottom=False)
            # Footway rail.
            e = s*(w-.08)
            stops = (start+.3,hinge,end-self.deep-.4)
            for z in ((.4,.75,1.1) if m.detail else (1.05,)):
                for p,q in zip(stops,stops[1:]):
                    self.beam((e+shift(p),p,level(p)+z),(e+shift(q),q,level(q)+z),.04 if m.detail else .07,RAIL,3)
            n = 10 if m.detail else 3
            for i in range(n):
                v = stops[0]+(stops[-1]-stops[0])*i/(n-1)
                self.beam((e+shift(v),v,level(v)),(e+shift(v),v,level(v)+1.1),.045,RAIL,3)
            # Lifting gear: cable from the house, turnbuckle and green hanger.
            u,v = s*(w+.32),-1.2
            z = level(v)
            self.box(s*w,v,z-.55,1.1,.5,.4,GRAPHITE)
            self.beam((u,v,z-.2),(u,v,z+3),.13,GREEN,4)
            self.beam((u,v,z+3),(u,v,z+3.9),.17,"a8332f",4)
            for du in ((-.12,.12) if m.detail else (0,)):
                m.wire(self.pt(u+du,v,z+3.9),self.pt(u+du,v,GIRDER),.035,"2c3032")
            self.box(u,v,GIRDER-.45,.35,.8,.45,GRAPHITE)
            # Work light under the house, just inside each tower.
            q = (s*(w-.6),-self.deep/2+.5)
            self.box(*q,GIRDER-.2,.55,.3,.16,lit("ffdfae"))
            m.light(*self.pt(*q,GIRDER-.3),10,"ffc987")

    def build(self):
        self.tower(-1)
        self.tower(1)
        self.house()
        self.bridge()


def build(m):
    for info in SLIPS:
        Slip(m,info).build()
    rack(m,WEST_FACE,WEST_BACK,True)
    rack(m,LOOP_OUT,LOOP_IN)
    rack(m,EAST_FACE,EAST_BACK,True)
    cluster(m,-17.6,52.2,1.15)
    cluster(m,46.6,17.4,1.1)
    # Small work platform between the two legs of the middle rack.
    m.box(1.4,-1.5,2.7,4.1,2.6,.28,WALE,radians(-28),top=TOP[2])
