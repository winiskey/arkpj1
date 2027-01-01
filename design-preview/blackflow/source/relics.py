"""Six hand-painted navigation objects with heirloom brass fittings."""
from atelier import *

K=3
bronze="a8783f"
dark="160f1d"
ink="090c12"
bright="f6d490"
teal="469879"
navy="212b41"
violet="5b4f9a"
paper="e5c086"
ruby="a43449"

def canvas():
    im=Image.new('RGBA',(310*K,268*K))
    return im,Pen(im,K)

def finish(im,key):
    mask=im.getchannel('A')
    col=im.convert("RGB")
    data=fbm(im.size,[(13,15,5),(46,41,7),(138,142,7),(370,425,5),(710,670,9)])
    scrape=field(im.size,610,590)*13+data
    glaze(col,"fff1c8",np.clip(scrape-24,0,20)*4)
    glaze(col,"170d10",np.clip(-scrape-16,0,42)*2)
    col=tone(col,data)
    rim=ImageChops.subtract(mask,mask.filter(ImageFilter.MinFilter(5)))
    glaze(col,'ffe6a0',rim.point(lambda a:a*.83))
    col.putalpha(mask)
    box=col.getbbox()
    col=col.crop(box)
    save(col,key+'.webp',92,600)
    return col

def jewel(p,x,y,r,col):
    p.oval(x,y,r,r,"38231c",bright,1.4)
    p.oval(x,y,r*.84,r*.84,bronze,"765431",1.3)
    p.oval(x,y,r*.64,r*.64,tint(col,.47),dark,1.7)
    p.oval(x+r*.04,y-r*.14,r*.53,r*.43,col)
    p.oval(x-r*.21,y-r*.27,r*.17,r*.14,"fbebbd")
    p.arc(x,y,r*.87,100,166,"fcdfa7",.7)
    for j in range(6):
        a=j*tau/6
        p.oval(x+(r*.81)*cos(a),y+(r*.81)*sin(a),r*.061,r*.061,dark)

def television():
    im,p=canvas()
    for x,y in [(94,24),(199,44)]:
        p.line([(122,84),(x,y)],"968166",3.3)
        p.line([(121,86),(x-1,y)],bright,.94)
        p.oval(x,y,3.4,3.4,navy,bright,1.2)
    p.poly("M105 78 Q103 63 126 64 Q144 64 144 84",dark,bronze,1.5)
    for x in [52,156,220]:
        p.rect(x,202,x+22,229,dark,bronze,2,3)
    p.poly("M34 88 Q44 75 91 69 L241 61 267 69 268 190 244 214 52 213 Z","342a31",bright,1.6)
    p.poly("M35 94 L75 72 237 60 265 68 228 87 50 100","705240",bronze,2)
    p.poly("M207 83 L266 69 268 195 227 216 197 208 Z","202233",bronze,1.1)
    for j in range(12):
        x=232+2.5*j
        p.line([(x,100-j*.71),(x,171-j*.68)],'0b0e15',1.43)
    p.rect(30,80,226,220,"32252b",'e6bd77',2.8,13)
    p.rect(35,85,220,215,"40414b",bronze,1.4,9)
    for i in range(14):
        y=88+i*9
        p.line([(39,y),(216,y)],'483946',.81)
    p.rect(40,91,183,205,'191825',bright,2,17)
    p.rect(45,95,177,201,'080e1c','655842',1.43,17)
    p.rect(50,98,172,197,'271455','14141e',1.4,17)
    for j in range(53):
        r=j/54
        p.rect(50+j*.75,99+j*.72,171-j*.74,196-j*.72,mix('292559','68b9cc',r),None,0,16)
    p.poly("M85 169 L97 147 84 137 112 109 137 137 125 147 135 166 109 182 Z","332878",bright,1)
    p.star(111,145,27,'73ffff',1.21);p.star(111,145,13,'f8fff2',1.93)
    p.arc(112,146,34,1,278,'f2e4b9',1.3)
    for i in range(43):
        y=104+i*2.06
        k=abs(i-21)*.28
        p.line([(53+k,y),(170-k,y)],choice(['261454','766fa9','554381','494a85']),.35)
    p.taper("M58 137 Q54 104 86 107 L141 106",[1.7,5,1.2,0],'d6fafd')
    p.taper("M62 181 Q79 198 137 188",[.1,1.6,.6],"c9bec2")
    p.rect(185,92,214,204,"1a1720",bronze,1.1,4)
    for j in range(2):
        y=112+j*31
        jewel(p,199,y,11,"574a3b")
        p.line([(193,y+7),(205,y-8)],bright,2.6)
    for j in range(10):
        y=162+j*3
        p.line([(190,y),(208,y)],'76574c',1.2)
    jewel(p,199,198,3,'da4229')
    for j in range(7):
        p.rect(81+j*10,209,87+j*10,212,choice([bright,bronze,"8b8669"]),None,1,1)
    # Signal leads and a weathered archive cassette.
    p.line('M226 171 C301 150 305 235 230 240 Q158 251 131 219',dark,5)
    p.line('M226 170 C301 149 305 234 230 239 Q158 250 131 218',bronze,1)
    t=Pen(im,K,round(K*216),round(K*219),-.19)
    t.rect(-46,-23,46,23,'121826','d8b06e',1.6,3)
    t.rect(-40,-18,40,10,'724b52','452b29',1,2)
    for y in [-14,-11,-8]:
        t.line([(-39,y),(38,y)],paper,1.3)
    t.rect(-29,-6,29,7,'111217',bright,.74,6)
    for x in [-22,22]:
        t.oval(x,0,5,5,bright)
        t.oval(x,0,3,3,dark)
    t.line([(-12,0),(12,0)],"ad9b5f",2)
    return finish(im,"television")

def watch():
    im,p=canvas()
    for j in range(132):
        t=j/131
        a=tau*t
        x=186+sin(3.6*a+1.65)*51+cos(a)*38
        y=118+sin(a-1.76)*99+13*cos(a*3.6)
        p.oval(x,y,6,4,dark,bronze,1.9)
        p.arc(x,y,5.8,181,305,bright,1.26,.69)
    q=Pen(im,K,140*K,135*K,.38)
    q.ring(0,-113,14,bronze,5)
    q.ring(0,-113,15,bright,1.4)
    q.rect(-11,-110,11,-96,bronze,bright,1,3)
    q.rect(-8,-95,8,-82,dark,bronze,1.5)
    for x in range(-9,10,3):q.line([(x,-107),(x,-99)],'3c251f',1.2)
    for r,c in [(97,'765134'),(95,bright),(91,'956535'),(86,bronze),(84,'33232a'),(82,'cca064'),(77,'27222a'),(74,'173337'),(65,'363239'),(61,'293d45'),(52,'111c2d'),(48,'1c2737')]:
        q.oval(0,0,r,r,c,'6f4a2e',1)
    q.arc(0,0,91,116,289,bright,2.8)
    q.arc(0,0,89,-67,118,'422f2d',4)
    q.arc(0,0,85,17,146,"e5b55e",1)
    for i in range(120):
        a=i*tau/120
        def polar(r):return r*sin(a),-r*cos(a)
        if i%2:q.line([polar(68),polar(75)],bronze,.9)
        if i%10==0:
            q.line([polar(65),polar(76)],bright,2.76)
            q.poly([polar(49),polar(59),polar(64)],bright,bright,1.2)
            q.star(*polar(58),3.2,bright,1.72)
            q.oval(*polar(87),2,2,bright,dark,.51)
        if i%3==0:q.oval(*polar(81),1,1,bright)
    q.ring(0,0,46,bronze,1)
    q.ring(0,0,35,bronze,.73)
    for j in range(8):
        a=j*tau/8
        q.line([(-42*sin(a),42*cos(a)),(42*sin(a),-42*cos(a))],'845f49',.85)
    q.star(0,0,34,'806241')
    q.taper('M16 14 L7 4 0 0 -37 -27',[1,8,5,2],bright)
    q.taper('M-11 15 L0 0 21 -39 32 -57',[2,7,4,0],bright)
    q.line([(-41,48),(26,-28)],"d94739",2)
    jewel(q,0,0,10,"b0162e")
    q.star(-71,-42,10,'fff7bd',1.37)
    q.star(-41,-72,4,'fff7bd')
    q.star(65,55,6,'fff7bd',1.8)
    return finish(im,"clock")

def lantern():
    im,p=canvas()
    q=Pen(im,K,153*K,146*K,.12)
    q.ring(0,-111,14,bronze,6)
    q.ring(0,-111,16,bright,1.4)
    for s in [-1,1]:
        a=[(s*x,y) for x,y in path("M0 -102 Q64 -102 77 -54 C94 21 59 4 57 35 Q56 70 96 82 Q116 76 110 61")]
        q.line(a,dark,11);q.line(a,bronze,5.4);q.line(a,bright,1)
        q.spiral(s*102,67,11,1.34,-1.13,bronze,3)
        q.line([(0,-100),(78*s,-9),(0,82)],bronze,2.3)
        q.oval(77*s,-12,6,6,navy,bronze,1.4)
    q.poly('M-60 -52 L57 -52 43 61 -39 61 Z',"451e1d",bright,2)
    for j in range(44):
        r=j/43
        q.poly([(-54+j,-49+j),(54-j,-49+j),(39-j*.73,59-j),(-38+j*.73,60-j)],mix('7d3130','ffcc66',.98*sin(r*1.74)))
    q.poly('M-51 -45 L-24 -48 -19 52 -38 51 Z','88322c')
    q.poly('M53 -45 L31 -45 24 57 37 55 Z','b5512d')
    q.poly('M-16 31 Q-23 8 -3 -9 Q1 -31 -6 -44 Q31 -26 12 -9 Q14 4 17 -3 Q23 28 5 34 Z',"ffdf7a")
    q.poly("M-9 33 Q-13 19 -4 11 L1 -4 Q17 31 5 33Z","fffee2")
    for j in range(17):
        q.oval(uniform(-22,20),uniform(-39,43),1.13,1.76,'ffdf8a')
    for x in [-55,-27,29,55]:
        a=[(x,-49),(x*.73,56)]
        q.line(a,dark,6)
        q.line(a,bronze,3.8)
        q.line(a,bright,1.3)
    for s in [-1,1]:
        for y in [-48,45]:
            a=[(x*s,Y*(1 if y<0 else -1)) for x,Y in path("M-24 -46 Q-26 -17 -6 -36 L0 -44")]
            q.line(a,dark,4);q.line(a,bright,1.6)
    q.poly("M-68 -50 Q-35 -69 -23 -87 L-22 -99 22 -99 23 -87 Q43 -61 68 -50 L51 -40 -53 -40 Z","203547",bronze,4)
    for a in (-1,1):
        q.taper([(a*9,-87),(a*24,-61),(a*45,-50)],[2,6,1],bronze)
    for y in [-95,-91,-87,-82]:q.line([(-21,y),(21,y)],bronze,1.4)
    q.line('M-62 -49 Q0 -56 62 -49',bright,2)
    q.line('M-50 -44 L50 -44',bronze,3)
    jewel(q,0,-64,12,ruby)
    q.poly("M-58 88 L-48 69 -47 54 47 54 46 68 60 90 66 98 -66 98 Z","262934",bronze,3)
    for y,w in [(56,49),(62,50),(70,46),(91,62),(97,62)]:
        q.line([(-w,y),(w,y)],bright,1.6)
    for i in range(-4,5):
        q.poly([(i*10-4,84),(i*10,74),(i*10+3,84)],bronze,bright,.94)
    jewel(q,0,77,7,teal)
    q.star(0,0,24,'fffce0',1.24)
    return finish(im,"lantern")

def sheet(figs):
    out=Image.new("RGB",(1080,360*((len(figs)+2)//3)),"#141c25")
    for i,f in enumerate(figs):
        f.thumbnail((306,316),Image.Resampling.LANCZOS)
        out.paste(f,(i%3*360+180-f.width//2,i//3*360+177-f.height//2),f)
    out.save(TMP/'relics.jpg',quality=95,subsampling=0)

def grimoire():
    im,p=canvas()
    q=Pen(im,K,154*K,144*K,-.12)
    q.poly("M-117 -63 L-136 63 -25 79 1 89 30 82 139 73 126 -64 3 -48 Z","633032",bright,2)
    q.poly("M-108 -69 L-127 56 -15 75 7 80 32 73 131 64 120 -59 3 -44 Z","341423",bronze,2)
    for s in [-1,1]:
        def mirror(a):return [(s*x,y) for x,y in path(a)]
        for i in range(14):
            v=i/14
            sh=-9*v
            off=9*(1-v)
            pts=[(s*x*(1-v*.085),y-16*v) for x,y in path("M0 -36 Q63 -52 115 -59 L126 54 Q45 48 0 74 Z")]
            q.poly(pts,mix('765336','c79f60',v*.75+uniform(-.15,.25)),'8d6c45',.5)
        q.poly(mirror("M0 -48 Q21 -84 98 -86 L118 36 Q55 26 0 54 Z"),"e2c284",'634325',1.6)
        q.poly(mirror("M0 -47 Q8 -64 30 -73 L24 34 0 54 Z"),'bc884c')
        q.line(mirror("M6 -49 Q21 -78 94 -81 L111 29 Q53 23 7 45 Z"),'9d6739',1.34)
        q.line(mirror("M9 -48 Q25 -75 91 -77 L107 24 Q57 21 10 40 Z"),'755035',.64)
        for a,b in [(92,-75),(102,22),(14,-45),(15,34)]:
            q.star(a*s,b,3.5,'8e4829')
    for i in range(22):
        x=uniform(15,22);y=uniform(-59,27)
        q.taper([(-x,y),(-x-4,y-2),(-x-21,y-5),(-uniform(69,91),y-11)],[1,uniform(1.2,2.72),1,1],"74442d")
    for i in range(13):
        t=uniform(-61,27)
        q.oval(-uniform(22,95),t,uniform(.6,1.67),uniform(.63,2),"9c6937")
    q.poly("M30 -23 L56 -54 86 -31 57 8 Z","d1aa68",'68392b',1.35)
    q.ring(57,-23,26,'5c3a26',.84)
    q.ring(57,-23,18,'945023',1.3)
    q.star(57,-23,20,'6a3941',1.6)
    q.star(57,-23,11,'321c24',1.6)
    jewel(q,57,-23,5,'a52e39')
    for j in range(3):
        q.taper([(27,16+j*4),(59,12+j*4),(94,12+j*3)],[.5,1.4,.1],'68392d')
    q.poly("M-8 48 L-35 95 -15 89 -10 104 5 56Z","a22832",bronze,.88)
    # Quill.
    q.taper("M-59 21 Q-106 -30 -76 -129", [1,4,3.4,.1],"532523")
    q.poly("M-76 -121 C-80 -84 -51 -76 -72 -50 L-89 -34 Q-101 -82 -76 -121","22534a",dark,1.5)
    for i in range(24):
        k=i/24
        x=-90+13*k*k;y=-32-k*83
        for s in [-1,1]:
            q.taper([(x,y),(x+s*15*sin(pi*k),y-13),(x+s*(6+10*sin(pi*k)),y-21)],[2,4,.1],choice(['3a7163','495e68','21263e','733239','3a395f']))
    q.taper("M-56 24 Q-109 -37 -74 -125",[.2,2.6,1.1,.1],bright)
    q.star(-60,17,9,"fff5b7",1.2)
    return finish(im,"book")

def trunkcase():
    im,p=canvas()
    # Reels inside a weathered field case.
    q=Pen(im,K,139*K,142*K,.084)
    q.poly("M-102 -94 Q-111 -94 -113 -85 L-119 10 -93 17 102 -9 101 -105 Z",'482637',bright,2)
    q.poly("M-109 -93 Q-107 -98 -94 -97 L99 -110 107 -18 -105 7 Z",'261d29',bronze,5)
    q.poly("M-97 -85 L91 -96 95 -31 -92 -10 Z",'5c3042','927751',3)
    q.poly("M-92 -78 L84 -90 88 -37 -87 -17 Z",'24131e',bronze,1)
    q.line("M102 -107 L100 -17 137 26 123 79 -67 105 -108 62 -112 -13",bright,3.1)
    q.poly("M-111 1 L105 -17 138 24 -80 60 Z",'6d5138',bronze,2.1)
    q.poly("M-107 3 L95 -10 125 19 -80 53 Z",'080b17',bright,1.4)
    for x,y,k in [(-55,-35,35),(26,-47,35),(53,4,34)]:
        q.oval(x,y,k,k,'3c3447',bright,2.3)
        q.oval(x,y,k*.84,k*.84,'8c6442',dark,1.2)
        q.oval(x,y,k*.74,k*.74,'9f865d',bright,2)
        jewel(q,x,y,7,"453c4a")
        for i in range(6):
            a=i*tau/6
            q.oval(x+17*cos(a),y+17*sin(a),6,6,'17151d',bright,1.1)
    for j in range(3):
        it=Pen(im,K,*q.point(-53+j*10,2+j*11),-.2+j*.18)
        it.rect(-37,-26,37,16,paper,bright,.95)
        it.rect(-32,-21,32,10,choice(['1a3d45','452237','151a27']))
        it.star(0,-8,9,'a98c61')
        it.line("M-15 -1 L14 -12",bright,.5)
    q.poly("M-85 38 L136 12 131 77 -79 105 Z",'492234',bright,2.2)
    q.poly("M-115 -5 L-85 38 -79 105 -111 67 Z",'311b26',bronze,2)
    q.poly("M-81 43 L130 18 126 70 -76 98 Z",'4f2934',bronze,1.2)
    for j in range(15):
        q.line([(-76,44+j*3.4),(129,19+j*3.3)],choice(['422237','7e3f39','2f2025']),.84)
    for x in [-59,104]:
        y=32-.12*x
        q.poly([(x-6,y-5),(x+7,y-7),(x+7,y+60),(x-6,y+62)],"38202c",bronze,2)
        for i in [0,11,42,56]:q.oval(x,y+i,2.8,2.8,bronze,bright,.78)
    q.line("M-32 62 Q-27 103 61 74 L66 51",dark,10)
    q.line("M-32 60 Q-27 99 61 75 L66 48",bronze,4)
    q.line("M-32 58 Q-27 98 61 72 L66 47",bright,1.8)
    jewel(q,17,42,15,'ab3c37')
    q.star(17,43,7,bright)
    q.line("M115 -39 Q171 7 125 79 Q82 135 57 91 Q51 78 102 63",'1a1b27',11)
    q.line("M115 -39 Q171 7 125 79 Q82 135 57 91 Q51 78 102 63",bronze,1.1)
    return finish(im,"chest")

def masks():
    # Leave space for the outer ears, then crop to the painted silhouette.
    im=Image.new("RGBA",(380*K,290*K))
    def mask_at(cx,cy,k,angle,c1,c2,c3,eyecolor,stag):
        q=Pen(im,K*k,K*cx,K*cy,angle)
        for s in [1,-1]:
            def mirror(t):return [(x*s,y) for x,y in path(t)]
            if stag:
                for t,w in [("M41 -39 Q78 -64 68 -110 Q66 -133 84 -154",12),
                            ("M61 -82 Q87 -105 114 -90",7),
                            ("M65 -107 Q45 -119 39 -140",6),
                            ("M62 -85 Q44 -87 43 -104",5),
                            ("M76 -92 Q88 -85 106 -57",4),
                            ("M61 -56 Q91 -83 108 -65",5)]:
                    q.taper(mirror(t),[w+2.3,w*.6+1,.35],bright)
                    q.taper(mirror(t),[w,w*.47,.14],c1)
            else:
                q.poly(mirror("M48 -24 Q91 -96 90 -132 Q50 -128 28 -52 Z"),c1,bright,2)
                q.poly(mirror("M56 -55 Q73 -105 85 -121 Q64 -112 49 -68 Z"),ruby)
            q.poly(mirror("M0 -59 C18 -64 51 -46 93 -69 Q89 -42 57 -30 Q63 3 37 30 L8 85 0 85 Z"),c1,bright,2.3)
            q.poly(mirror("M0 -52 L29 -40 85 -59 55 -29 40 -28 2 -3 Z"),c2,bronze,1.3)
            q.poly(mirror("M0 1 L45 -30 56 -41 45 -12 40 17 11 63 Z"),c2)
            q.poly(mirror("M0 9 L16 29 32 12 12 48 13 70 3 84 Z"),c3)
            q.poly(mirror("M9 5 Q18 -20 48 -17 Q42 1 9 5"),dark,bronze,1.6)
            q.poly(mirror("M19 0 Q23 -10 39 -12 Q30 -4 19 0"),eyecolor)
            q.taper(mirror("M15 17 Q46 5 55 -4 Q47 14 33 31"),[.3,3,1.4,.1],bright)
            q.line(mirror("M3 34 L17 47 4 68"),bronze,1.9)
            q.line(mirror("M2 -43 L5 -22 27 -40 63 -47"),c3,3)
            q.line(mirror("M30 21 L49 51 49 74"),bright,1.6)
            q.oval(49*s,75,4,6,ruby,bright,1)
            for i in range(6):
                q.taper([(49*s,76),(s*(48+i-1),88),(s*(41+i*4),106)],[1.7,4,.1],choice([ruby,"91132d","ce4a34"]))
        q.poly('M-12 67 L0 64 13 67 0 83 Z',dark,bronze,2)
        q.poly('M0 -61 L14 -30 0 -3 -14 -30 Z',c3,bright,1)
        jewel(q,0,-31,8,eyecolor)
    mask_at(134,160,.84,-.36,'24263a','172332','43636a','8dd6c0',False)
    mask_at(214,169,.88,.16,'aa8261','d9c5a1','b7573d','ec6041',True)
    return finish(im,"masks")

if __name__=="__main__":
    seed(150)
    sheet([television(),watch(),lantern(),grimoire(),trunkcase(),masks()])
