"""An imaginary lotus from a river herbarium, marginalia and bound paper."""
from atelier import *

# Each loop is constructed from pen strokes, never from a typeface or a scan.
loops = [
    "M0 0 Q7 -11 9 -5 Q12 0 7 0 Q4 0 6 -4 Q11 -2 14 -3",
    "M0 0 Q7 -4 5 -11 C2 -24 13 -15 5 -9 Q0 4 14 -3",
    "M0 0 Q6 0 7 -8 Q1 -6 3 -2 Q10 3 14 -3",
    "M0 0 Q5 1 4 -8 Q13 -16 7 -6 Q2 5 14 -3",
    "M0 0 C8 0 10 -12 4 -7 C0 -1 9 -3 10 1 Q10 8 6 5 Q6 1 14 -3",
    "M0 0 Q4 -8 3 -11 Q1 -19 6 -16 Q10 -16 9 -7 Q7 4 14 -3",
    "M0 0 Q13 -11 6 -9 Q3 -9 4 -5 Q7 2 14 -3",
    "M0 0 Q5 -8 9 -10 Q-1 -12 3 -6 Q14 -5 5 1 L14 -3",
]
def margin_script(p, x, y, width, size=1, ink="63432f", rot=0):
    pos=0
    while pos < width-11*size:
        k=uniform(.64,.95)*size
        dx=x+pos*cos(rot)
        dy=y+pos*sin(rot)+uniform(-1,1)*size
        q=Pen(p.im,p.k*k,*p.point(dx,dy),rot+uniform(-.12,.12))
        q.line(choice(loops),ink,uniform(.9,1.52))
        if random.random()<.14:q.oval(9,-13,1,1,ink)
        pos+=k*uniform(9,14)
        if random.random()<.19:pos+=9*size

def compass(p,x,y,r,ink,muted,turn=0):
    p.ring(x,y,r,muted,.55)
    p.ring(x,y,r*.927,muted,.5)
    p.ring(x,y,r*.68,muted,.7)
    for i in range(72):
        t=i*tau/72+turn
        def at(rad,offset=0):
            return x+r*rad*cos(t+offset),y+r*rad*sin(t+offset)
        p.line([at(.935),at(.99 if i%6==0 else .96)],ink,.65)
        if i%9==0:
            end=at(1 if i%18==0 else .705)
            p.poly([at(0),at(.145,.65),end],ink)
            p.line([at(0),at(.145,-.65),end],ink,.88)
        if i%18==0:p.star(*at(1.055),r*.04,ink)
    p.ring(x,y,r*.16,ink,1)
    p.oval(x,y,r*.037,r*.037,ink)

brown="523525"
gold="a36533"
vermilion="993c2b"
def twig_ink(p,pts,w,green="617558"):
    p.taper(pts,[v+1.8 for v in w],brown)
    p.taper(pts,w,green)
    p.taper([(x+1,y) for x,y in path(pts)],[v*.2 for v in w],"dcc282")

def blade(p,x,y,dx,dy,w,curve,hue="397061",rose=False):
    norm=max(1,math.hypot(dx,dy))
    def loc(t,s):
        u=(s*w+sin(t*pi)*curve)/norm
        return x+t*dx-u*dy,y+t*dy+u*dx
    def rim(t):
        return sin(t*pi)**(.7 if rose else .81)*(.94+.26*t+.075*sin(t*34))
    pts=[loc(t,rim(t)*a) for a in [-1,1] for t in (np.linspace(0,1,45) if a<0 else np.linspace(1,0,45))]
    p.poly(pts,hue,brown,1.3)
    p.poly([loc(t,-rim(t)) for t in np.linspace(.02,.98,36)]+[loc(t,0) for t in np.linspace(.98,.02,36)],tint(hue,.8))
    # Watercolour bleeds, carved edge, and the veins cut into the darker half.
    for i in range(24):
        t=uniform(.07,.96)
        z=loc(t,uniform(-.8,.8)*rim(t))
        rad=uniform(.3,1.7)
        p.oval(*z,rad,rad,rgba("161913",integer(12,75)))
    for s in (-1,1):
        for i in range(1,17):
            t=i/18
            a=t*(.74 if rose else .86)
            ink=mix(hue,"ffe0ad" if rose else "f1d176",uniform(.26,.64))
            p.taper([loc(a,.04*s),loc(.5*(a+t),s*rim(t)*.32),loc(t,.96*s*rim(t))],[.32,uniform(.65,1.24),.32],ink)
        p.taper([loc(t,.9*rim(t)*s) for t in np.linspace(.015,.99,32)],[.25,1.15,.42],mix(hue,"eed498",.51))
    p.taper([loc(t,0) for t in np.linspace(0,.99,32)],[2.5,1.9,.26],"edcc87")
    p.taper([loc(t,.05) for t in np.linspace(.06,.97,32)],[1,.77,.1],brown)

def blossom(p,x,y,sz):
    q=Pen(p.im,p.k*sz,*p.point(x,y))
    for j in range(2):
        for i in [3,-3,-2,2,-1,1,0]:
            if j and not i: continue
            t=i*.38+j*.11*(1 if i>0 else -1)
            k=122-36*j-9*abs(i)
            c=choice(["933434","b8453d","af4830","b05342"]) if not j else choice(["c76642","c57b43","ca7151"])
            blade(q,0,0,k*sin(t),-k*cos(t),22-j*4,t*12,c,True)
    # A clock-like seed head.
    q.oval(0,-29,30,30,"59391e",brown,1.7)
    for i in range(26):
        t=i*tau/26
        a,b=26*cos(t),-29+26*sin(t)
        q.line([(0,-29),(a*1.23,-29+1.24*(b+29))],"d8b962",1.3)
        q.oval(a*1.23,-29+1.24*(b+29),2.6,2.5,"ecc55d",brown,.65)
    q.oval(0,-29,21,21,"d09a42","341b16",1.3)
    q.oval(0,-29,16,16,"802f29",brown,1.1)
    q.star(0,-29,16,"f7d888",1.36)
    q.oval(0,-29,4,4,"5d3025")
    for s in [-1,1]:
        blade(q,0,0,s*55,-18,9,s*1,"455e41")

def herbarium(p):
    for x,y,w,n in [(82,145,195,5),(456,148,169,6),(78,536,114,4),(514,539,126,5),(164,675,71,3),(493,688,126,3)]:
        for i in range(n):
            margin_script(p,x,y+i*13,w*uniform(.68,1.1),.87,rgba("653821",integer(122,225)),uniform(-.02,.024))
    for i in range(3):
        p.ring(369,390,202+i*6,rgba(gold,148 if i==0 else 76),.6)
    for x,y,r in [(125,297,33),(594,276,40),(567,464,23),(120,635,28),(567,640,18)]:
        compass(p,x,y,r,vermilion,rgba(brown,148),uniform(-.7,.7))
        p.line([(x-r*1.58,y),(x+r*1.62,y)],rgba(brown,150),.6)
    # Threadlike roots turn into a submerged second canopy.
    for i in range(28):
        t=uniform(-1,1)
        yy=uniform(682,750)-48*abs(t)
        xx=370+t*uniform(172,252)
        pathX=f"M{370+uniform(-10,10)} 548 Q{370+t*25} {605+uniform(-21,32)} {370+t*98} {uniform(608,667)} Q{xx} {yy-18} {xx+uniform(-36,36)} {yy}"
        p.taper(pathX,[uniform(1,4),2,.5],choice([brown,"724533",gold,"794631"]))
    for s in [1,-1]:
        def mirror(t):return [(368+s*u,v) for u,v in path(t)]
        for t in ["M0 538 Q-2 602 64 606 C139 615 77 704 170 679 Q205 664 222 689",
                  "M1 525 Q28 585 19 653 Q12 703 64 694 Q94 690 83 735",
                  "M0 555 C-9 649 94 599 152 644 Q183 664 215 647"]:
            twig_ink(p,mirror(t),[13,10,5,1],"a34a32")
        p.spiral(368+s*159,662,28,2.24,2.67*s,brown,2)
    twig_ink(p,"M370 584 C368 501 400 471 367 397 Q337 331 365 233",[24,13,9,7],"617052")
    for s in [-1,1]:
        def b(a):return [(368+s*i,j) for i,j in path(a)]
        twig_ink(p,b("M6 532 Q87 469 115 371 Q136 314 119 290"),[11,7,3],"5d764f")
        twig_ink(p,b("M-4 463 Q-7 400 54 329 Q87 292 57 253"),[7,4,2])
        twig_ink(p,b("M2 543 Q85 533 139 482 Q171 439 210 414"),[8,5,2])
        for x,y,dx,dy,r,c in [
            (47,491,103,23,20,-7),(74,444,128,-70,27,9),(79,436,-9,-90,15,12),
            (98,395,118,-66,18,-12),(116,351,-20,-78,13,-5),(127,334,72,-51,12,-4),
            (41,520,87,52,22,6),(18,524,32,58,11,-2),(14,389,14,-94,15,6),
            (26,366,56,-47,9,-3),(35,333,-19,-74,12,8),(121,494,94,-8,14,-9),
            (155,467,74,-19,9,3),(163,454,57,-60,12,-3),
        ]:
            blade(p,368+s*x,y,s*dx*uniform(.88,1.1),dy+uniform(-5,5),r,s*c,choice(["386958","3c7168","58785b","506f47","41787a"]))
        blossom(p,368+s*116,293,.58)
        blossom(p,368+s*218,410,.49)
        blossom(p,368+s*57,258,.38)
    blossom(p,365,235,1.11)
    for y in [295,472,559]:
        for i in range(4):p.oval(369+(9 if y==472 else -8 if y==295 else 1),y+3*i,11,2,"c29954",brown,.8)
    for x,y,w in [(88,454,59),(197,704,104),(491,605,82),(86,249,75),(536,733,59)]:
        margin_script(p,x,y,w,.84,vermilion,-.16)
    # The specimen name is movable text between the rules, not painted on the plate.
    for x1,x2,tip in [(87,236,236),(493,633,493)]:
        p.line([(x1,770),(x2,770)],rgba(gold,164),.8)
        p.star(tip,770,6,vermilion,1.5)
    for x in [107,533]:margin_script(p,x,766,78,.83,brown)

def sheet_pattern(dim,book=True):
    w,h=dim
    X,Y=axes(dim,1)
    x=X/w
    y=Y/h
    ragged=fbm(dim,[(13,9,.29),(41,28,.32),(110,50,.17),(340,330,.18)])
    tooth=fbm(dim,[(85,71,2.1),(430,481,4),(w,h,6),(int(w/2),int(h/4),3)])
    edge=np.clip(np.minimum(np.minimum(x,1-x)*1.6,np.minimum(y,1-y)),0,.5)
    stained=np.exp(-edge*18)*(1+.4*ragged)
    f=195+10*np.sin((.12+x)*pi)+11*np.cos((y-.4)*pi)+ragged*12+tooth-stained*73
    if book:
        f+=6*np.sin(x*pi*8)
        f-=np.exp(-abs(x-.5)*53)*78+np.exp(-abs(x-.5)*193)*58
        f+=np.exp(-((abs(x-.5)-.055)*28)**2)*14
        f-=np.exp(-((x-.1)*6.35)**2)*13
    im=colorize(f,[(11,"2c1213"),(42,"522918"),(90,"966038"),(131,"b38550"),(175,"cea76a"),(204,"dcbe8c"),(224,"e6d1a5"),(245,"efdfbb"),(269,"fcf0cc")])
    pencil=Pen(im,w/1380)
    for _ in range(4300):
        x=integer(0,1380)
        y=uniform(0,1380*h/w)
        r=uniform(.12,1.3)*(random.random()**3*2+.45)
        pencil.oval(x,y,r*.92,r,rgba("672a1a",uniform(10,109)))
        if _%3==0:pencil.line([(x,y),(x+uniform(-9,6),y+uniform(-4,3))],rgba("fff6cd",integer(9,45)),.49)
    return im

def binding():
    seed(933)
    k=2
    dim=1440*k,900*k
    back=Image.new("RGBA",dim)
    p=Pen(back,k)
    p.rect(14,32,1425,861,"401820","361415",3,24)
    p.rect(21,40,1419,855,"421d1c","af8253",1.3,17)
    p.rect(25,42,1415,852,"281518","7d4a2d",7,14)
    # Red ribbon sewn into the inner spine.
    p.poly("M742 803 L794 806 810 889 774 868 749 896 Z","84212c","481820",2)
    p.line("M747 804 L754 885 773 859 804 881 789 804","d19456",1.3)
    p.star(774,845,11,"eac987",1.2)
    for i in range(22):
        for s in [-1,1]:
            x=35+i*.64+uniform(-4,4)
            y=830-i*.9+uniform(-3.2,3.2)
            v=61-i*.49+uniform(-3.4,3.3)
            def flip(q):return [(720+s*(720-x),y) for x,y in path(q)]
            sheet=flip(f"M{x} {v} Q288 {v-20} 634 {v-6} L720 78 720 857 Q618 {y-34} {x} {y} Q{x+9} 579 {x} {v}")
            p.poly(sheet,tint("ab7e52",uniform(.6,1.09)),choice(["735637","6c4530","a67541","886043","59331a"]),.78)
    layer=Image.new("L",dim)
    maskpen=Pen(layer,k)
    # The paper rises towards the binding.
    for s in [-1,1]:
        outer=path("M51 53 Q255 34 473 33 Q656 31 720 65 L720 831 Q637 797 467 802 Q197 808 51 811 Q54 669 46 542 Q45 327 51 53")
        maskpen.poly([(720+s*(720-x)+uniform(-1.35,1.35),y+uniform(-1.32,1.32)) for x,y in outer],255)
    front=sheet_pattern((1356*k,803*k))
    full=Image.new("RGB",dim)
    full.paste(front,(42*k,30*k))
    q=Pen(full,k)
    herbarium(q)
    # Right-hand leaf reserves its centre for readable, responsive HTML.
    q=Pen(full,k)
    for x,y,w in [(796,112,113),(1132,742,158),(831,753,86)]:
        margin_script(q,x,y,w,.98,rgba("613222",150),-.035)
    for i in [0,5]:
        q.line(f"M{788-i} {142-i} Q1083 {132-i} {1311+i} {140-i} L{1310+i} {709+i} Q996 {697+i} {787-i} {716+i} Z",rgba("894822",128 if i==0 else 76),.73)
    for x,y in [(785,140),(1314,138),(786,716),(1314,710)]:
        q.ring(x,y,8,gold,1.2)
        q.star(x,y,15,vermilion)
    compass(q,1049,756,28,"87342c","9e673d")
    # Fold-over silk tab.
    q.poly("M1229 38 L1290 43 1289 172 1259 148 1226 174 Z",rgba("321910",116))
    q.poly("M1225 39 L1283 42 1281 158 1253 134 1224 160 Z","7a1b29","562021",2)
    q.poly("M1229 39 L1279 40 1278 150 1253 128 1229 151 Z","95272c","e0aa68",1)
    for i in range(37):
        x=uniform(1229,1278)
        q.line([(x,43),(x-2,136)],rgba("eb9850",uniform(4,29)),.45)
    q.oval(1254,94,15,24,None,"edc984",1)
    q.star(1254,94,15,"ffda91",2.4)
    q.line([(1233,94),(1276,94)],"edbd68",1)
    # Stains and dry ink across the illustrated leaf.
    grain=fbm(dim,[(121,120,1.72),(530,510,2.7),(1641,1157,3.7),(dim[0],dim[1],5.1)])
    full=tone(full,grain)
    full.putalpha(layer.filter(ImageFilter.GaussianBlur(.67)))
    back.alpha_composite(full)
    save(back,"folio.webp",91,2240)
    proof(back,"folio",1130)
    loose=sheet_pattern((704,856),False)
    pen=Pen(loose,1.06)
    herbarium(pen)
    save(loose,"botany.webp",88)
    # Small translucent tile for type, wood and optical grain.
    tile=Image.new("RGB",(242,242))
    tile=tone(tile,128+field(tile.size,242,242)*41)
    save(tile,"grain.webp",69)

if __name__=="__main__":
    binding()
