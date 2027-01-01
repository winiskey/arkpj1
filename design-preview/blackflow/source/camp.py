"""Stands of close trees, braided roots and hand-veined foreground foliage."""
from forest import *
night="0d1018"
trunk1="151921"
trunk2="151518"
bark="574f43"
old="65674f"
shade="141b21"
moss="404d40"
olive="8d9068"
leaf="5a6852"

def background_light(im,p):
    X,Y=axes(dim,K)
    radial=np.exp(-((X-801)/524)**2-((Y-386)/458)**2)
    glaze(im,"090d16",np.maximum(61,142-109*radial))
    fog=np.exp(-((Y-544)/33)**2-((X-826)/121)**2)
    glaze(im,"b2c3b0",np.clip(fog*(114+field(dim,18,100)*31),0,165))
    for _ in range(940):
        x=uniform(713,964);y=uniform(463,617)
        r=uniform(.13,1.04)
        p.oval(x,y,r,r,rgba(choice(["ded9c7","7caebd","edf9df"]),integer(13,98)))
    for t in range(12):
        x=uniform(706,931)
        y=uniform(562,580)
        p.taper([(x-41,y),(x,y+uniform(-1,1)),(x+27,y)],[.1,1.2,.1],rgba('a7b8bb',89))
    # Branching understory behind the tent.
    for j in range(50):
        x=uniform(0,1600)
        if 425<x<995:continue
        y=uniform(539,652)
        palm(p,x,y,uniform(22,91),'22302f','526354',.28)
    for j in range(145):
        x=uniform(0,1650);y=uniform(618,859)
        if abs(x-760)<146 or 93<x<599 and y<718:continue
        fern(p,x,y,uniform(-95,105),uniform(-119,37),uniform(10,39),'253634','121b20','394d45',12)
    for _ in range(76):
        x=uniform(34,1263);y=uniform(624,887)
        if abs(x-763)<144 or 90<x<598 and y<682:continue
        palm(p,x,y,uniform(24,74),"20292b","595e4a",.4,5)
    for x0,y0,r,d in [(303,738,106,-1),(382,754,94,1),(553,719,124,1),(560,749,119,-1),(1085,655,183,1),(1212,587,142,-1),(1142,720,112,1),(1042,681,100,-1)]:
        for j in range(6):
            t=j/5
            fern(p,x0,y0,d*r*sin(t*2),-r*cos(t*1.8),r*uniform(.11,.28),"485c4d","202b2e","858a65",20)
    p.taper("M-10 670 C46 638 151 656 183 712 C276 814 482 708 600 807 L818 1013",[95,125,87,126,246],"10151c")

def wood(p):
    for q,w in [
        ("M-78 777 C204 590 159 356 233 187 Q280 99 234 -116",[218,193,136,117,147,140]),
        ("M1613 902 C1423 764 1498 613 1442 495 C1380 360 1457 252 1378 179 Q1320 105 1334 -154",[372,297,247,217,182,219,196,229]),
        ("M1544 439 Q1485 374 1501 236 Q1582 88 1604 -111",[186,176,102,80,109]),
        ("M-23 551 Q131 209 78 -96",[155,108,153]),
    ]:trunk(p,q,w,"12151b","4a4c42",2.3)
    for q,w in [
        ("M117 410 Q216 245 373 224 C442 200 511 110 566 -41",[122,75,31,18,9]),
        ("M1467 479 Q1337 339 1195 343 Q1073 338 986 211 C931 162 1032 146 882 104",[143,99,70,45,20,12,6]),
        ("M1358 300 C1300 179 1158 199 1180 42 Q1184 0 1112 -41",[99,80,44,30,13]),
        ("M1175 338 Q1021 359 958 317 L895 273",[48,24,7,1]),
        ("M212 326 Q231 364 391 324 Q562 286 559 190",[71,37,16,5]),
        ("M155 192 Q296 123 448 -108",[130,84,48]),
        ("M1491 345 C1312 142 949 159 905 -92",[140,96,43,22]),
        ("M1572 544 Q1484 367 1680 253",[93,68,103]),
    ]:trunk(p,q,w,"13161d","4a443e",1.2)
    for q,w in [
        ("M1399 407 C1489 539 1331 641 1172 707 Q1086 761 975 724 Q884 697 807 796",[68,113,71,32,24,11,.5]),
        ("M1571 452 C1420 623 1409 714 1304 776 Q1239 819 1166 708 L1079 727",[104,100,75,41,13,0]),
        ("M1467 596 C1389 623 1462 742 1340 766 Q1293 788 1193 842",[58,87,37,14,0]),
        ("M1333 624 Q1243 652 1178 609 Q1117 582 1013 667",[51,62,30,11,.1]),
        ("M10 586 C185 592 120 790 282 889 L445 944",[87,69,28,11,2]),
        ("M46 622 Q140 758 376 744 Q532 768 702 904",[128,89,65,29,2]),
    ]:barkroot(p,q,w,"16171c","625445")
    for _ in range(12):
        k=uniform(-.5,.5)
        p.taper([(1402+k*119,458),(1389+130*k,499),(1364+75*k,619),(1310+97*k,701),(1153+59*k,755)],[0,7,10,3,.1],rgba('827359',39))
    # Moss and lichen patches.
    for j in range(65):
        x=uniform(1277,1586)
        y=uniform(108,691)
        if x<1377 and y>383 and y<557:continue
        for _ in range(integer(5,56)):
            u=x+random.gauss(0,13);v=y+random.gauss(0,21)
            p.oval(u,v,uniform(.4,1.5),uniform(.7,3.8),rgba(choice(['607060','797860','354737','7e6347']),integer(33,97)))
    for _ in range(90):
        x=uniform(1008,1439)
        y=341-93*((x-1207)/227)**2+uniform(-18,1)
        if x>1220:y+=.31*(x-1220)
        tuft(p,x,y,23,13,choice(["222d30","1b2428","1b2724"]),3,29)
        if integer(1,4)==1:vine(p,x,y,uniform(49,199),"1a2122",uniform(.8,3.4),.85)

def canopy(p):
    for i in range(65):
        x=uniform(0,1640)
        if abs(x-800)<132:continue
        y=uniform(-120,24)
        s=uniform(.58,1.28)
        c=choice(["12151c","10141a","0c1015","0f1419","161e21"])
        twig(p,x,y,uniform(.66,2.51),uniform(76,133)*s,uniform(6,25),c,3,uniform(4,11))
    for _ in range(89):
        x=uniform(-100,1688)
        y=uniform(-10,130)
        if 716<x<878:y-=69
        tuft(p,x,y,uniform(35,118),uniform(29,76),choice(["0c0e15","0b1016","12161b"]),uniform(6,12),122)
    for q,w,c in [
        ('M340 -9 C386 182 480 161 612 -15',4.4,"101319"),
        ('M150 0 C258 282 531 258 711 -46',2.2,"171b20"),
        ('M660 -40 C669 314 657 209 918 -17',1.7,"182025"),
        ('M989 -12 Q1168 430 1302 -70',4.8,"0d1219"),
        ('M1645 -43 Q1481 317 1237 -182',17,"0c1018"),
        ('M1296 122 C1199 537 1381 362 1486 -20',1.95,'12171a'),
    ]:
        a=path(q,94)
        p.line(a,c,w)
        for i in range(36):
            u,v=choice(a)
            blade(p,u,v,uniform(-22,22),uniform(13,31),uniform(6,18),tint(c,uniform(.75,1.44)))
    for i in range(102):
        x=uniform(0,1598)
        if 696<x<957:continue
        y=uniform(-32,32)
        length=uniform(172,517) if x<680 or x>922 else uniform(84,187)
        if 320<x<540:length*=.56
        vine(p,x,y,length,choice(["101217","11161f","171b1d","101319"]),uniform(.5,8),choice([0,.3,.91,1.43]),uniform(-31,28))
    for x,y,k,c in [(18,5,150,"22291f"),(79,-8,171,"1b231e"),(362,-22,115,"242b24"),(548,-75,174,"202920"),(932,-61,173,"151c1b"),(1341,-64,174,"151c1b"),(1627,117,204,"15191c")]:
        for j in range(14):
            a=uniform(.04,3.1)
            blade(p,x,y,k*cos(a),k*sin(a),k*.24,tint(c,uniform(.61,1.1)),tint(c,.53),tint(c,1.48),k*uniform(-.15,.18),True)

if __name__=="__main__":
    seed(100)
    im=Image.open(TMP/'deep.png').convert('RGB')
    p=Pen(im,K)
    background_light(im,p)
    wood(p)
    canopy(p)
    im.save(TMP/'trees.png')
    proof(im,'trees',1280)
