from camp import *
def flower(p,x,y,k,rot,red):
    g=Pen(p.im,k*p.k,*p.point(x,y),rot)
    for i in range(17):
        angle=i*2.56
        l=uniform(14,24)*(1-i*.036)
        u=l*cos(angle);v=l*sin(angle)
        a=uniform(.2,.96)
        c=mix("722437" if red else "817876","e47b66" if red else "e8dcd8",a)
        blade(g,0,0,u,v*.72,l*.54,c,tint(c,.7),mix(c,"f9e8ca",.4),uniform(-.4,.4)*l)
    for i in range(15):
        u,v=uniform(-3.5,3.5),uniform(-2.5,2.5)
        g.oval(u,v,.8,.7,choice(["b7985e","fae8b2","9d753a"]))

def elephant(p,x,y,u,v,wide,c,hi):
    a=atan2(v,u)
    length=math.hypot(u,v)
    def f(i,j):return x+u*i-v*j,y+v*i+u*j
    def pp(pts):return [f(i/100,j*wide/100) for i,j in path(pts)]
    p.taper([f(-1,.21),f(-.65,.07),(x,y)],[length*.042,2,1.4],c)
    leftcurve=pp("M0 0 C-37 -21 6 -57 50 -34 Q77 -10 100 0 Q88 1 58 25 C33 44 -37 32 0 0")
    p.poly(leftcurve,c,hi,.5)
    p.poly(pp("M0 0 Q35 -9 100 0 Q88 1 58 25 C33 44 -37 32 0 0"),tint(c,.61))
    for direction in [-1,1]:
        for j in range(15):
            b=uniform(.03,.82);w=sin(pi*(b*.83+.15))*.28*wide*direction
            end=f(b+.22*(1-b),w)
            mid=f(b+.09*(1-b),w*.43)
            start=f(b,-.035*sin(pi*b))
            p.taper([start,mid,end],[length*uniform(.013,.052),length*.016,.1],rgba(mix(c,hi,.75),integer(41,174)))
    p.taper(pp("M-16 3 Q26 -8 100 0"),[.6,1.6,1.15,.13],hi)

def foreground(im,p):
    # Bank, twigs and the vegetation that receives the lantern's light.
    p.poly("M-19 740 C266 696 303 750 425 742 C586 728 636 790 744 812 L816 900 -40 918","0c1219")
    p.poly("M907 903 C990 798 1086 793 1164 725 Q1219 696 1580 641 L1693 910","101319")
    for i in range(105):
        x=uniform(-30,1625)
        y=873-135*abs(x-811)/810+uniform(-47,94)
        if 705<x<998:y+=68
        tuft(p,x,y,uniform(22,84),uniform(8,22),choice(["161e1d","192123","242b28","111519"]),uniform(4,10),integer(35,148))
        for j in range(5):
            u=x+uniform(-53,54);v=y+uniform(-12,11)
            p.taper([(u,v),(u+uniform(-11,11),v-3),(u+uniform(-49,49),v+uniform(-26,-4))],[2,1.2,0],rgba("938163",integer(46,134)))
    for _ in range(57):
        x=choice([uniform(10,659),uniform(1121,1684)])
        y=uniform(725,956)
        d=uniform(-141,142)
        k=uniform(62,135)
        fern(p,x,y,d,-k,k*uniform(.08,.31),"3c5141","1a2425","737a54",19,uniform(-13,18))
    for x,y,k in [(32,819,163),(80,759,93),(170,824,88),(320,809,76),(411,831,78),(588,882,98),(677,873,64),(1141,836,108),(1211,736,97),(1412,760,132),(1523,762,106),(1572,770,139),(1253,917,161)]:
        palm(p,x,y,k,'263930','737c58',.37)
    for x,y,k in [(245,710,.72),(352,815,.48),(63,705,1.09),(1263,825,.83),(1398,715,.6)]:
        for _ in range(6):
            theta=uniform(-pi,.18)
            l=uniform(66,173)*k
            u,v=l*cos(theta),l*sin(theta)
            xx,yy=x+u*.58,y+v*.66
            p.taper([(x,y),(xx,yy),(xx+u*.08,yy+v*.07)],[2,1,.25],"433a37")
            c=choice(["513947","423541","654044","574346"])
            blade(p,xx,yy,u*.57,v*.45,k*uniform(14,29),c,tint(c,.5),"aa8169",uniform(-24,24),True)
    for q,w,t in [
        ("M-20 1025 Q230 872 421 862 C682 841 790 970 974 885",[173,135,49,6],.7),
        ("M1690 726 C1451 796 1546 969 1080 886 Q974 867 909 913",[76,115,53,21,0],.81),
        ("M1455 951 Q1371 755 1207 784 Q1090 839 1001 794",[87,73,24,7,1],.45),
        ("M255 926 Q296 774 494 794 L633 857",[123,73,17,3],.57),
    ]:barkroot(p,q,w,"101319",tint("483c2f",t))
    for x,y,k,s in [(1438,607,174,1),(1535,528,152,1),(51,778,114,-1),(132,835,123,-1),(1189,838,82,1),(310,829,69,-1)]:
        for i in range(6):
            dx=s*uniform(-1.19,1.24)*k;dy=-uniform(.04,1.2)*k
            c=choice(["404939","4c5143","323833","253631"])
            hi=tint(choice(["b7ba89","969c75","929974"]),max(.62,(y-k*.75)/634))
            elephant(p,x+.34*dx,y+.26*dy,dx*.66,dy*.74,uniform(.4,.89),c,hi)
    for x,y,k in [(21,773,116),(82,822,133),(218,781,89),(471,892,104),(669,935,132),(974,914,115),(1277,927,126),(1474,777,143),(1582,634,177)]:
        for j in range(9):
            t=j/8*pi
            dy=-uniform(.7,1.4)*k*sin(t)
            dx=uniform(.82,1.1)*k*cos(t)
            col=choice(["505d47","3a5946","33463b","474739"])
            fern(p,x,y,dx,dy,k*uniform(.17,.31),col,tint(col,.39),choice(['938960','707854','a7a075']),integer(15,26),uniform(-27,23))
    for x,y,k in [(74,798,.83),(127,735,.71),(281,856,.4),(410,811,.4),(315,797,.89),(554,780,.48),(1090,811,.6),(1464,698,.82),(1521,724,.43),(1318,751,.62),(1238,864,.71),(1590,611,.86)]:
        for j in range(integer(2,7)):
            xx=x+uniform(-44,45);yy=y+uniform(-25,26)
            p.taper([(x,y+50),(xx,yy+14),(xx,yy)],[1.76,1,.4],"697357")
            flower(p,xx,yy,k*uniform(.37,1.32),uniform(-2,2),x>1000 or x<89)
    X,Y=axes(im.size,K)
    for x,y,s in [(486,628,82),(1412,480,142),(98,702,94),(1240,672,98),(751,555,103)]:
        light=np.exp(-((X-x)/s)**2-((Y-y)/s)**2)
        light*=np.clip(.84+.26*field(dim,76,108)+.04*field(dim,411,390),.25,1)
        if x==486:
            glaze(im,"fbb76b",light*63)
        elif x!=751:
            base=im.copy()
            glaze(im,Image.merge("RGB",[c.point(lambda v:v*1.59) for c in base.split()]),light*211)
    for i in range(1120):
        x=random.gauss(808,419);y=random.gauss(480,225);k=uniform(.09,1.15)
        p.oval(x,y,k,k,rgba(choice(['d8e2cc','a5dac8','ffdca4']),integer(12,96)))
    for i in range(136):
        x=uniform(15,1595);y=uniform(150,890)
        r=uniform(.64,2.47)
        c=choice(['e2eda5','b0f7d2','e5af6d'])
        for f in range(7,1,-1):
            p.oval(x,y,r*f,r*f,rgba(c,14/f))
        p.oval(x,y,r*.86,r,rgba(c,uniform(64,254)))
    raw=fbm(dim,[(17,23,2.1),(52,64,1.89),(130,176,1.43),(323,380,1.28),(765,302,.94),(1500,780,1.55),(dim[0],dim[1],3.73)])
    im=tone(im,raw)
    return im
def camp():
    seed(505)
    im=Image.open(TMP/'trees.png').convert("RGB")
    p=Pen(im,K)
    im=foreground(im,p)
    save(im,'forest.webp',91,2560)
    proof(im,'forest',1456)
if __name__=="__main__":camp()
