"""A moonlit base camp, a black stream and an apparition in the clearing."""
from grove import *
from animals import runner
K=1.75
W,H=1600,900
dim=(int(K*W),int(K*H))
def trees(p,level,n,color,distance):
    for j in range(n):
        x=uniform(-180,1783)
        if abs(x-806)<distance:continue
        y=level+uniform(-26,35)
        r=uniform(8,29)*(level/550)**4
        lean=uniform(-190,190)
        pp=[(x,y),(x+lean*.23,y-144),(x+lean*.34+uniform(-46,46),y-298),(x+lean*.8,y-486),(x+lean,-95)]
        p.taper(pp,[r*2,r*1.3,r*.87,r,3],color)
        for i in range(4):
            a=integer(1,3)
            twig(p,*pp[a],uniform(-2.83,-.31),uniform(48,148),uniform(3,r*.58),color,3,uniform(1.2,3.5))
        tuft(p,x,y-20,uniform(35,115),uniform(41,75),color,6,175)
        for _ in range(5):
            twig(p,x+uniform(-145,145),y,uniform(-2.5,-.76),uniform(17,66),4,color,2,3)

def tent(im,p):
    def tie(q,c,w):
        p.line(q,c,w)
        p.line([(x,y+1.2) for x,y in path(q)],'080d16',w*.3)
    tentcolors=['3d3d42','3b3c40','2e3238','32383c','252832']
    for q in ["M216 512 Q211 534 90 711","M484 458 Q500 540 664 719","M537 515 L724 699"]:
        tie(q,'7d6b53',1.07)
    p.poly("M53 697 L138 551 Q168 488 229 476 L463 453 593 548 641 704 370 743 Z","151924")
    p.poly("M79 688 Q105 625 146 529 Q184 491 219 482 L477 443 345 611 302 706 Z",'292c34')
    p.poly("M130 512 Q151 480 209 470 L475 446 514 469 347 583 312 593 249 608 103 596 Z",'282e34')
    p.poly("M317 583 L473 451 Q582 541 608 602 L619 698 314 710 Z",'242630')
    p.poly("M395 559 Q447 492 480 468 L549 566 546 700 378 716 Z",'13141d')
    p.poly("M459 532 L493 522 522 578 515 679 390 685 Z",'614f40')
    p.rect(447,558,502,622,'927761','292328',5)
    p.rect(458,561,476,611,'c9ac75')
    p.rect(480,560,495,611,'f3ce88')
    for u in [578,603]:p.line([(451,u),(503,u+1)],'332e2d',3)
    for j in range(36):
        t=j/36
        a,b=(475-250*t,448+25*t)
        x,y=350-236*t,579-8*sin(t*pi)-25*t
        r=uniform(0,9)
        p.taper([(a,b),(a+(x-a)*.54+r,b+(y-b)*.52+r*.43),(x,y)],[1,uniform(2,14),.4],rgba(choice(['5d5752','495356','1e2029','111923']),integer(43,159)))
    p.taper("M97 579 Q240 574 340 582 L480 447 Q553 544 607 582",[6,10,6,12,7], "3e3f40")
    for a in (0,222):
        p.poly([(424+a*.1,502),(447+a*.07,486),(472+a*.09,532),(401+a*.53,696),(348+a*.73,704),(382+a*.5,561)],'252932')
    p.poly("M407 534 L473 452 Q453 543 423 615 L414 695 348 697 Z","282b32")
    p.poly("M473 449 L562 547 593 691 528 693 Q519 568 476 528 Z","37363a")
    for i in range(28):
        x=uniform(534,593)
        if i%2:x=uniform(345,417)
        u=uniform(466,482);a=(x-u)*.66+uniform(-9,9)
        p.taper([(u,459),(u+a,543),(x,691)],[0,uniform(1,11),1.2],rgba(choice(["8e8471","141822","485058"]),integer(41,98)))
    for q,c,w in [
        ("M99 581 Q178 569 343 586 Q423 497 477 446 Q563 548 604 570","7f7868",1.7),
        ("M468 449 L414 693","787973",1),
        ("M479 453 L523 611 530 695","b5a380",1.2),
        ("M344 586 L306 700","666558",1.6),
        ("M603 570 L631 691","6e6059",2),
        ("M479 450 L475 428","a88662",3.6),
    ]:tie(q,c,w)
    p.rect(545,595,585,634,'27272c','6b6259',1.5)
    p.rect(551,600,578,626,'b39d77')
    for l in (558,567,575):p.line([(l,600),(l,626)],'3b3c3b',1.8)
    p.line([(550,610),(578,610)],'514237',2)
    p.poly([(578,664),(572,647),(597,647),(599,664)],'1a1d22')
    # The gold of the tent is reflected faintly in the surrounding grass.
    X,Y=axes(im.size,K)
    glow=np.exp(-((X-488)/54)**2-((Y-591)/77)**2)+np.exp(-((X-562)/20)**2-((Y-615)/27)**2)
    glaze(im,'f9bc65',glow*97)
    glaze(im,'fbd996',np.exp(-((X-477)/130)**2-((Y-613)/130)**2)*23)

def deer_spirit(im,p):
    # A white stag is visible between the trees at the end of the path.
    silhouette=Image.new("L",im.size)
    o=Pen(silhouette,K,*p.point(809,573))
    for q in [
        'M-29 -64 Q-43 -95 -25 -98 L-16 -126 -14 -155 -33 -172 -14 -166 L-9 -182 6 -182 12 -166 31 -173 13 -156 24 -110 C60 -104 81 -99 91 -72 L104 -76 93 -63 81 -40 94 -4 88 -4 76 -27 69 -54 46 -60 13 -51 -1 -47 -15 -67 Z',
        'M-20 -72 L-14 -45 -23 -7 -26 -7 -26 -39 -34 -65 Z',
        'M-12 -73 L-4 -38 6 -5 2 -2 -10 -27 -20 -63 Z',
        'M71 -77 L57 -45 54 -10 44 -8 49 -19 44 -42 49 -56 Z',
    ]:o.poly(q,247)
    for flip in [-1,1]:
        def horn(s,w):o.taper([(flip*u,v) for u,v in path(s)],w,255)
        horn('M7 -173 Q43 -204 68 -191 Q118 -175 147 -260',[6,6,3,0])
        horn('M29 -188 Q52 -204 52 -241 Q55 -266 78 -273',[6,4,2,0])
        horn('M38 -199 Q39 -248 10 -230',[3.5,2,0])
        horn('M54 -251 Q61 -230 93 -243',[3.5,2,0])
        horn('M81 -189 Q119 -216 113 -239',[4,2.4,0])
        horn('M112 -203 Q139 -209 163 -189',[3,1.8,0])
        horn('M110 -202 Q128 -228 156 -227',[3,1.8,0])
        horn('M29 -187 Q55 -180 42 -159',[2.8,2.3,0])
        horn('M56 -192 Q84 -207 88 -214',[3,2.5,0])
        o.oval(flip*5,-162,1.6,1.9,80)
    bloom(im,silhouette,24*K,'a7d3d0',.5)
    bloom(im,silhouette,4*K,'f3edd4',.36)
    glaze(im,'fef3d6',silhouette.point(lambda f:f*.74))
    T=Pen(im,K,*p.point(809,573))
    T.taper("M-10 -152 Q4 -136 -7 -114 L-7 -98 4 -83",[8,11,24,1],"bbc9bc")
    T.taper("M79 -85 Q61 -84 58 -71 L60 -64",[2,12,4],"95aca6")
    for s in [-1,1]:
        T.taper([(s*11,-166),(s*6,-162),(s*3,-163)],[0,3,.3],"697675")
    T.star(0,-174,6,'ffffe9',2.4)
    for _ in range(45):
        T.oval(uniform(-115,110),uniform(-266,-56),uniform(.4,1.5),uniform(.45,1.85),rgba('ffffec',integer(28,209)))
    for i in range(5):
        f=1-i*.17
        T.oval(27,-2,117*f,4*f,None,rgba('caddd2',55),.82)

def stream(im,p):
    land=path("M-10 600 Q529 490 771 549 L900 550 Q1012 534 1193 575 L1609 551 1620 914 -23 912 Z")
    p.poly(land,"20262b")
    p.poly("M660 543 L1022 545 Q830 569 928 603 Q982 633 1068 640 Q1164 690 891 719 Q625 745 915 905 L419 921 Q245 791 708 716 Q978 658 774 618 Q620 600 714 578 Z","3f4a51")
    for j in range(850):
        t=uniform(0,1)
        y=543+368*t
        q=820+sin(9*t-1.1)*164*t**.53
        x=random.gauss(q,36+151*t)
        b=uniform(.3,1.65)*(1.7*t+1)
        l=uniform(6,81)*t+uniform(1,12)
        c=mix("80999a","25303a",t*.89)
        p.taper([(x-l,y),(x-3,y+uniform(-1,.3)),(x+l*.65,y)],[0,b,.1],rgba(choice([c,c,'c5c9b6','19242b']),integer(28,118)))
    for _ in range(1800):
        t=uniform(0,1)
        y=541+380*t
        center=822+sin(9*t-1.1)*160*t**.48
        x=center+choice([-1,1])*uniform(90+124*t,672)
        r=uniform(4,46)*(.28+t)
        h=uniform(.23,.62)*r
        c=mix('213134','0d111b',t)
        p.poly([(x-r,y),(x-.54*r,y-h),(x+r*.25,y-h*.89),(x+r,y),(x+.56*r,y+h*.46)],tint(c,uniform(.64,1.42)))
        p.taper([(x-r,y),(x-.54*r,y-h),(x+r*.25,y-h*.89)],[.8,r*.18,.4],rgba('95ada5',integer(14,87)))

def background():
    seed(209)
    X,Y=axes(dim,K)
    a=np.exp(-((X-800)/406)**2-((Y-313)/469)**2)
    a+=.19*np.exp(-((X-960)/350)**2-((Y-330)/336)**2)
    a+=fbm(dim,[(6,7,.052),(16,15,.027),(40,66,.011)])
    im=colorize(a,[(0,'1a2030'),(.59,'687780'),(.92,'97a6a6'),(1.17,'b0c0bb'),(1.34,'e0dfc8')])
    del a
    p=Pen(im,K)
    for i,(z,n,c,r) in enumerate([(511,47,'596874',95),(535,36,'3c4d59',145),(570,17,'293442',164)]):
        trees(p,z,n,c,r)
        if i<2:im=im.filter(ImageFilter.GaussianBlur((2-i)*1.6*K));p=Pen(im,K)
        glaze(im,"b5ccca",(82-i*20)*np.exp(-((Y-426)/331)**2-((X-790)/593)**2))
    stream(im,p)
    # Reflected light from the sky.
    glow=np.exp(-((X-815)/221)**2-((Y-448)/231)**2)
    glaze(im,"c0d5d4",22*glow)
    for x0,dir0,y,h,depth in [(623,1,520,2.1,3),(687,1,566,1.3,2),(982,-1,558,1.4,3),(1067,-1,539,1.8,3),(560,1,550,2.6,3),(631,1,552,1.7,4)]:
        for j in range(6):
            twig(p,x0+uniform(-59,69),y,uniform(-2,-1.2)+dir0*.32,uniform(23,96)*h*.5,uniform(2,10),choice(['24343a','34424a','263840']),depth,uniform(2,6))
    deer_spirit(im,p)
    for _ in range(48):
        s=choice([-1,1]);x=811+s*uniform(113,354);y=uniform(530,624)
        palm(p,x,y,uniform(17,54),'253438','79847c',.37)
    # Upper branches framing the central break in the foliage.
    for x,y,s,r,w,c in [(552,20,1,127,29,'21282e'),(1147,-22,-1,157,36,'1b222d'),(1193,254,-1,109,21,'19232d'),(466,288,1,76,11,'1b232b'),(1130,349,-1,67,17,'273039')]:
        for j in range(5):
            twig(p,x,y,uniform(-.4,.75) if s==1 else uniform(2.29,3.78),r*uniform(.76,1.1),w,c,3,uniform(3,6))
    for i in range(35):
        x=uniform(6,1594)
        r=1-abs(x-817)/817
        vine(p,x,uniform(-53,10),uniform(45,550)*(1.23-r*.71),'1d2630',uniform(1.4,4.5),uniform(.42,1.05))
    for i in range(13):
        x=uniform(560,1050)
        if 708<x<935:continue
        vine(p,x,-52,uniform(260,620),choice(['1e252e','263136']),uniform(1.4,4.6),uniform(.05,.96))
    im=im.filter(ImageFilter.GaussianBlur(1.07*K))
    p=Pen(im,K)
    # Slanting crepuscular rays through the opening.
    shafts=np.maximum(field((dim[0],2),55,2)[0],0)
    idx=np.clip((X+.44*Y-83)*K,0,dim[0]-1).astype(np.int32)
    blaze=shafts[idx]
    glow=np.exp(-((X+.44*Y-918)/308)**2-((Y-275)/487)**2)
    glaze(im,'b0c2be',glow*(32+17*blaze))
    fog=np.exp(-((Y-513)/162)**2-((X-863)/570)**2)*(1+.17*field(dim,18,58))
    glaze(im,'afc5c9',fog*33)
    tent(im,p)
    return im

if __name__=='__main__':
    im=background()
    im.save(TMP/'deep.png')
    proof(im,'deep',1280)
