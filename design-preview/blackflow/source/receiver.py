"""An analogue receiver and the botanist's desk in the tent."""
from atelier import *
from grove import fern, blade
from understory import flower
from folio import compass, margin_script

BLACK="080911"
LIGHT="d6b77d"
BRASS="926b43"

def ringed_knob(p,x,y,r,turn):
    q=Pen(p.im,p.k*r/60,*p.point(x,y))
    for tc,ang in [("00030a",4),("050409",1)]:
        q.oval(1,ang+3,64,63,tc)
    for i,c in enumerate(["181017","997453","432f25","c89c69","806044","1c1414","17191d","4c4434"]):
        q.oval(0,0,62-i,62-i,c)
    for i in range(84):
        t=i*tau/84
        q.line([(50*cos(t),50*sin(t)),(55*cos(t),55*sin(t))],mix("171412","9f855c",(.5-.5*sin(t))**3),1.41)
    q.oval(-1,-1,50,50,"201c1a",BRASS,1.4)
    for r,c in [(46,"896844"),(44,"604635"),(43,"171216"),(41,"423637"),(37,"171517"),(33,"252329")]:
        q.ring(-1,-2,r,c,1.68)
    for r in range(9,43,3):
        q.arc(-2,-2,r,177,290,rgba(LIGHT,integer(21,105)),.77)
        q.arc(0,1,r,16,128,"171314",1.3)
    for i in range(12):
        t=tau*i/12
        q.line([(33*cos(t),33*sin(t)),(39*cos(t),39*sin(t))],BRASS,1.2)
    a=Pen(q.im,q.k,*q.point(-1,-2),turn)
    a.poly("M-9 -43 Q0 -46 10 -43 L11 43 Q4 47 -8 42 Z","160e12",BLACK,2)
    a.poly("M-8 -42 L5 -42 4 41 -8 41 Z","423339","80674c",1.3)
    a.line("M-5 -39 L-5 40",BRASS,1)
    a.poly("M-2 -40 L2 -39 1 -12 -3 -12 Z","edd8a8")
    a.line("M0 -64 L-4 -73 5 -73 Z","e49d48",1.5)
    for i in range(49):
        t=pi*.78+i*pi*1.44/48
        outer=81 if i%4==0 else 76
        q.line([(71*cos(t),71*sin(t)),(outer*cos(t),outer*sin(t))],LIGHT if i%4==0 else BRASS,1)
    q.arc(0,0,85,136,404,BRASS,1)

def rivet(p,x,y,r):
    p.oval(x+1,y+1,r+1,r+1,BLACK)
    p.oval(x,y,r,r,"372920",BRASS,1)
    p.arc(x,y,r,190,299,LIGHT,.7)
    t=uniform(0,pi)
    p.line([(x-r*cos(t),y-r*sin(t)),(x+r*cos(t),y+r*sin(t))],"0a0608",1.6)

def tube_television():
    seed(559)
    k=2
    dim=1140*k,722*k
    X,Y=axes(dim,k)
    def rounded(x,y,u,v,r):
        a,b=np.maximum(0,np.abs(X-(x+u)/2)-(u-x)/2+r),np.maximum(0,np.abs(Y-(y+v)/2)-(v-y)/2+r)
        return np.hypot(a,b)-r
    im=Image.new("RGB",dim,"#120e11")
    alpha=Image.new("L",dim)
    p=Pen(im,k)
    m=Pen(alpha,k)
    for x in [80,918]:
        m.rect(x,663,x+137,709,255,r=7)
        p.rect(x,665,x+137,709,"0a0a0b","241817",2,7)
        for i in range(6):
            p.line([(x+3,681+i*4),(x+131,681+i*4)],"372828",.75)
    m.rect(7,14,1131,690,255,r=51)
    p.rect(7,14,1131,690,"36201e","25181b",2,51)
    # Top light and banded walnut edge.
    for i,(w,c) in enumerate([(2,"895d42"),(3,"5b4130"),(8,"3d241d"),(10,"9f7953"),(11,"37211e"),(16,"251718")]):
        p.rect(7+w,14+w,1131-w,690-w,c,r=51-w)
    edge=rounded(7,14,1131,690,51)
    grain=fbm(dim,[(7,248,7),(4,572,8),(62,281,3),(441,261,2.4)])
    im=tone(im,grain+np.exp(-abs(edge+5)/4)*32*(1-Y/352))
    p=Pen(im,k)
    # Burnished double bezel, glass and station panel.
    p.rect(28,32,1101,663,"121014","b38b58",1.85,36)
    p.rect(33,38,1096,658,"3f352b","524635",2.5,31)
    p.rect(35,41,1094,655,"302620","c09764",1.1,29)
    p.rect(39,44,1090,652,"20191c","100f15",4,27)
    for offs,c in enumerate(["856143","372d2b","463b31","846845","69563e","221f1b","1a1417","0c0b10"]):
        p.rect(46+offs,52+offs,895-offs,637-offs,c,r=74-offs)
    # Concave sidewall.
    cavity=rounded(68,73,872,616,62)
    cast=np.clip((cavity+2)/20,0,1)
    interior=35+15*np.sin(cast*4.2-2)-20*(Y/640)+field(dim,234,222)*3
    interior+=np.exp(-abs(cavity-5)/2)*29
    wall=colorize(interior,[(0,"08060c"),(25,"1e1e21"),(49,"433733"),(86,"926e54")])
    im.paste(wall,(0,0),mask((cavity<14)*255))
    p=Pen(im,k)
    p.rect(68,73,872,616,"0e111b","161014",6,62)
    p.rect(70,75,870,614,"0b0f17","48342c",1.3,60)
    p.arc(128,133,61,195,276,"b59173",.76)
    p.arc(809,555,61,7,90,"795b43",.8)
    p.rect(904,52,1080,639,"1a1517","866647",1.4,16)
    p.rect(908,56,1076,635,"282123","4c372c",.7,14)
    for x,y in [(55,59),(885,62),(55,628),(883,629),(919,66),(1065,66),(919,623),(1065,623)]:
        rivet(p,x,y,4.7)
    ringed_knob(p,992,169,52,-.65)
    ringed_knob(p,992,327,45,1.34)
    p.rect(922,403,1062,438,"0a080c","866349",1,5)
    p.star(992,420,9,"e2c289")
    p.line("M935 420 L1049 420","bca074",.6)
    for x in [963,1021]:
        p.ring(x,420,4,"a88963",.7)
    for j in range(18):
        for i in range(18):
            x=927+i*7.61+3.75*(j%2)
            y=458+7.13*j
            p.oval(x,y+1.6,2.55,2.5,"675241")
            p.oval(x,y,2.65,2.6,"08080c")
    for x in [946,968,990,1012]:
        p.rect(x,600,x+16,624,"08070a","412b25",1.2,3)
        p.rect(x,602,x+15,618,"443733","9f7d54",1,2)
        p.line([(x+2,604),(x+13,604)],"d5b881",1.6)
    p.oval(1049,613,7.6,7.6,"370c12",BRASS,1.4)
    p.oval(1049,613,4.5,4.5,"d44c38")
    p.oval(1048,611,1.7,1.7,"febd7e")
    for _ in range(530):
        x=uniform(13,1111); y=uniform(26,681)
        if 62<x<878 and 75<y<617:continue
        p.line([(x,y),(x+uniform(-46,46)*(random.random()**3),y+uniform(-4,5))],rgba(choice(["bb9d78","080d0e"]),integer(17,103)),uniform(.2,1.3))
    wear=fbm(dim,[(9,12,3),(41,72,3),(164,195,2),(730,625,4),(dim[0],dim[1],5)])
    light=np.exp(-((X-234)/451)**2-((Y-80)/431)**2)
    v=1-(np.clip(cavity,-2,3)+2)/5
    im=tone(im,(wear+light*31-6)*(1-v*.74))
    glaze(im,"ffd7a3",light*(21-v*18))
    im.putalpha(alpha)
    save(im,"receiver.webp",90,1910)
    proof(im,"receiver",985)


def surface():
    seed(453)
    k=1.5
    dim=round(1600*k),round(900*k)
    x,y=axes(dim,k)
    curl=fbm(dim,[(3,6,9),(12,17,1.3),(24,38,.5)])
    shape=.014*x+y+curl+17*np.exp(-((x-298)/126)**2-((y-374)/67)**2)
    raw=fbm(dim,[(11,60,4),(22,160,1.4),(27,400,2.4),(133,181,1.7)])
    g=50+raw+3*np.cos(shape*2.9)+6*np.sin(shape*.38+raw*.13)+3*np.sin(shape*.9+raw*.17)+1.4*np.sin(shape*3)
    sheen=np.exp(-((x-792)/772)**2-((y-490)/514)**2)
    g+=(sheen-.83)*33
    im=colorize(g,[(0,"080b11"),(20,"121318"),(39,"211a1b"),(60,"3e2922"),(80,"4f3428"),(100,"956543")])
    p=Pen(im,k)
    for y0 in range(63,930,147):
        p.line([(-8,y0),(1610,y0-24)],"070809",6)
        p.line([(-8,y0+3),(1610,y0-21)],"452f23",1.33)
        for x0 in [103,754,1506]:
            rivet(p,x0,y0+12-x0*.016,5)
    for _ in range(800):
        X=uniform(-20,1576);Y=uniform(0,900)
        p.taper([(X,Y),(X+uniform(1,111),Y+uniform(-1,1)),(X+uniform(110,281),Y-uniform(1,6))],[.03,uniform(.35,1.55),.08],rgba(choice(["cea77e","0d0204"]),uniform(2,34)))
    # Map lying obliquely to the boards.
    def chart(u,v,angle):
        b=Pen(im,k,u*k,v*k,angle)
        for start,col in [(12,"0b0c0f"),(4,"433429"),(0,"604c35")]:
            b.poly([(start,start),(409,start),(411,590),(start,590)],col,"23181b",2)
        b.line("M15 14 L395 14 395 572 15 572 Z","39281f",2.4)
        b.line("M20 20 L389 20 389 566 20 566 Z","b49b69",1)
        compass(b,222,266,155,"332112","876042",.4)
        for i in range(10):
            b.ring(integer(43,370),integer(92,523),uniform(6,23),"443127",.7)
            b.star(integer(43,370),integer(92,523),uniform(1,9),"c3985e")
        for a,b0,w,n in [(44,53,136,9),(234,517,130,3),(47,466,125,6)]:
            for i in range(n):
                xx,yy=b.point(a,b0+i*13)
                margin_script(p,xx/k,yy/k,w*uniform(.68,1.08),.86,"402d20",angle)
    chart(-199,242,-.32)
    chart(1274,274,.37)
    for cx,cy,r in [(1433,167,84),(82,703,112)]:
        for i in range(4):
            p.ring(cx,cy,r+i*2,"604530",1.36)
            p.ring(cx,cy,r+7+i*2,"151015",1.48)
        compass(p,cx,cy,r*.96,"a88d63","604834",uniform(-.6,.6))
        p.ring(cx,cy,r*.38,"473325",2)
    for edge in [-1,1]:
        def face(x):return 800+edge*(800-x)
        for xx,y0 in [(5,927),(241,1023),(32,64),(2,334)]:
            for i in range(10):
                length=uniform(119,413)
                incline=uniform(-.19,1.52)
                dx,dy=length*cos(incline),length*sin(incline)*(-1 if y0>250 else 1)
                c=choice(["253930","243934","2b4034","485039","404739"])
                if xx>200:dy*=.71
                if i%2:
                    blade(p,face(xx),y0,-dx*edge,dy,length*uniform(.15,.43),c,tint(c,.49),"78785c",uniform(-51,48),True)
                else:
                    fern(p,face(xx),y0,-dx*edge,dy,length*uniform(.1,.26),c,tint(c,.37),"867a56",integer(14,32),uniform(-33,17))
        for _ in range(37):
            x0=face(uniform(-26,335));y0=uniform(712,951)
            p.taper([(face(12),941),(x0,y0+33),(x0,y0)],[1.3,.86,.27],"635d41")
            flower(p,x0,y0,uniform(.25,1.1),uniform(-1,1),random.random()<.78)
    for _ in range(170):
        x0=uniform(13,1588);y0=uniform(100,897)
        p.oval(x0,y0,uniform(.5,2.42),uniform(.5,2.42),rgba("cfaf76",uniform(33,173)))
    # Copper moonlight on the chart and warm light falling on the center.
    proximity=np.exp(-((x-797)/875)**2-((y-477)/478)**2)
    glaze(im,"010818",np.clip(1.05-proximity,0,1)*132)
    glaze(im,"080b11",np.broadcast_to(np.exp(-y/91)*214,proximity.shape))
    im=tone(im,fbm(dim,[(230,247,1.56),(850,835,1.9),(dim[0],dim[1],3.71)]))
    save(im,"desk.webp",88)
    proof(im,"desk",1040)

if __name__=="__main__":
    tube_television()
    surface()
