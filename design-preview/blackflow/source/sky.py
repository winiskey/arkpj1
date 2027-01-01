"""Three separable plates for the frontispiece, registered to the title at runtime."""
from atelier import (Image, Pen, axes, choice, colorize, fbm, field, glaze,
                     integer, mask, np, pi, proof, random, rgba, save, seed, sin, cos,
                     tau, tone, uniform)
from folio import margin_script


def sky():
  seed(4051)
  k = 1.6
  dim = (int(k*1600),int(k*900))
  x,y = axes(dim,k)
  u,v = x-800,y-398
  noise = fbm(dim,[(6,6,.58),(18,9,.36),(49,31,.23),(121,91,.13),(419,256,.08)])
  edge = ((u/849)**2+((v-10)/530)**2)**.65
  # The river is laid down in two curved washes. Leave quiet space along the central axis.
  high = v+.192*u+112*np.sin(x*.0045+.9)
  low = v-.085*u+72*np.cos(x*.0062+.47)-145
  crest = (np.exp(-((high+38*noise)/193)**2)*.65+
           np.exp(-((low+37*noise)/125)**2)*.49)
  light = .83-.51*edge+.189*noise+.63*crest
  light *= .81+.17*np.cos(u*.007)
  light -= .25*np.exp(-((u/245)**2+((v-322)/105)**2))
  plate = colorize(light,[(0,"05080c"),(.2,"091019"),(.5,"102437"),(.76,"193e54"),
                           (.93,"24587a"),(1.14,"478e9d"),(1.3,"9cbbac"),(1.7,"e3dbbb")])
  glaze(plate,"046665",np.clip(np.exp(-((u+284)/485)**2-((v-79)/319)**2)*light*146,0,130))
  glaze(plate,"473683",np.clip((.52+noise*.24)*np.exp(-((u-445)/366)**2-((v+171)/249)**2)*210,0,143))
  # Irregular hatch marks follow the banks instead of forming a tiled noise layer.
  p = Pen(plate,k)
  for j in range(980):
    x0 = uniform(-370,1630)
    y0 = random.gauss(0,91)
    width = uniform(41,535)
    col = choice(["8fbeae","7995cb","091522","06090f","bed9c8","122c36"])
    channel = choice((1,-1))
    def line(t):
      xx = x0+t*width
      if channel>0:
        yy = 392-.192*(xx-800)-112*sin(xx*.0045+.9)
      else:
        yy = 562+.085*(xx-800)-72*cos(xx*.0062+.47)
      yy += y0 + 9*sin(xx*.032+y0*.018)+17*sin(xx*.01+y0*.026)
      return xx,yy
    p.taper([line(i/40) for i in range(41)],[.01,uniform(.47,2.6),.01],rgba(col,integer(6,34)))
  for cx,cy,r in [(154,532,396),(1497,697,525),(1453,285,198),(247,202,129)]:
    for i in range(5):
      p.arc(cx,cy,r+i*uniform(.56,2.9),-174+i*14,115-i*9,rgba("d5b369",integer(24,73)),.55)
  for x0,y0 in [(125,573),(397,190),(1133,680),(1215,94),(1353,510),(287,755)]:
    for i in range(3):
      margin_script(p,x0,y0+i*14,uniform(81,189),.93,rgba("e4c485",integer(68,134)),-.105)
  for j in range(68):
    x0,y0=uniform(0,1600),uniform(7,887)
    for _ in range(integer(8,88)):
      x1,y1=random.gauss(x0,61),random.gauss(y0,36)
      r=uniform(.16,.92)
      p.oval(x1,y1,r,r,rgba(choice(["edd3ad","acbfc8","d3ded9"]),integer(14,128)))
  for j in range(156):
    x1,y1=uniform(-16,1616),uniform(0,887)
    r=uniform(.45,1.52)
    p.oval(x1,y1,r,r,rgba("f0dcae",integer(101,224)))
    if j%8==0:
      p.star(x1,y1,r*4,rgba("ffda8a",integer(102,220)),1.6)
  grain=field(dim,*dim)*4.35+field(dim,1198,392)*1.6+np.sin(x*2.29)*.82+np.sin(y*2.72)*.73
  plate=tone(plate,grain)
  save(plate,"night.webp",89,2400)
  proof(plate,"sky",1050)


def eclipse():
  seed(724)
  k=2.5
  dim=(int(720*k),)*2
  x,y = axes(dim,k)
  u,v=x-360,y-360
  dist=np.hypot(u,v)
  a=np.arctan2(v,u)
  r=232
  d=dist-r
  cloud=fbm(dim,[(7,9,.47),(19,18,.31),(45,40,.17),(101,108,.11),(451,349,.081)])
  paper=field(dim,*dim)
  hair=field((8192,2),4096,2)[0]
  rays=hair[np.floor((a+pi)*1250).astype(int)]
  flare=(.38+.53*np.cos(a+2.15)**8+.15*np.sin(a*7+1.5))*(1+cloud*.27)
  fog=np.exp(-abs(d)/37)*(1+.48*cloud)*flare
  corona=np.exp(-abs(d)/7.8)*(.48+.36*rays)*flare + .17*fog
  score=.16+.09*cloud+.015*paper+.13*(dist/r)**3+.45*corona+.26*fog
  plate=colorize(score,[(0,"04070b"),(.2,"06090e"),(.29,"0d131d"),(.4,"111b26"),(.58,"344554"),
                         (.75,"91876c"),(1.04,"efbf78"),(1.54,"ffeed0")])
  glaze(plate,"fff4cf",np.exp(-abs(d+.5*cloud)/1.9)*flare*(300+44*paper))
  alpha=mask(np.where(d<1,255, np.clip(49*fog+275*np.exp(-d.clip(0)/20)*flare,0,253)))
  plate.putalpha(alpha)
  # Etch the umbra on an opaque plate; draw the luminous strokes on a separate layer.
  ink=Image.new("RGBA",dim)
  p=Pen(ink,k,360*k,360*k)
  for i in range(2040):
    angle=uniform(0,tau)
    strength=.24+.65*cos(angle+2.15)**6+.13*sin(angle*7+1.5)
    length=uniform(1,68)*strength*uniform(.33,1.18)
    t0=r+uniform(-6.5,3.5)
    x0,y0=cos(angle),sin(angle)
    p.taper([(t0*x0,t0*y0),((r+length*.24)*x0,(r+length*.24)*y0),
             ((r+length)*x0,(r+length)*y0)],[0,uniform(.37,1.54),0],
            rgba(choice(["ffde94","fff7dc","cf7e47","c39e63"]),uniform(22,175)*strength))
  for i in range(81):
    a0=uniform(-178,186)
    p.arc(0,0,r+uniform(-1.9,2.5),a0,a0+uniform(2,18),rgba("fff0bd",integer(66,226)),uniform(.3,1.3))
  for radius,opacity in [(207,66),(211,79),(224,56),(236,151),(249,112),(287,88)]:
    p.ring(0,0,radius,rgba("edc589",opacity),.61)
  for i in range(240):
    a0=i*tau/240
    size=14 if i%20==0 else 8 if i%5==0 else 3.2
    p.line([((248+q)*cos(a0),(248+q)*sin(a0)) for q in [0,size]],rgba("e2ba7f",171 if i%5==0 else 106),.69)
  for j in range(12):
    ang=j*tau/12
    x0,y0=287*cos(ang),287*sin(ang)
    p.ring(x0,y0,4.7,rgba("f3cd8e",188),.67)
    p.oval(x0,y0,1.58,1.58,rgba("f5d697",217))
    p.arc(0,0,283,j*30+4,j*30+20,rgba("f3ce88",73),.51)
  # Uneven stars, scratches and drypoint lines inside the black disc.
  for i in range(670):
    ang=uniform(-pi,pi)
    l=r*uniform(.44,.988)**.5
    q=uniform(.27,.82)
    p.oval(l*cos(ang),l*sin(ang),q,q,rgba("ffdeb1",integer(24,137)))
  for i in range(9):
    rad=uniform(170,214)
    ang=uniform(0,tau)
    p.star(rad*cos(ang),rad*sin(ang),uniform(2.1,4.3),rgba("ffe9c2",179),1.41)
  for i in range(116):
    l=uniform(-205,205)
    w=(221**2-l**2)**.5
    p.line([(l,-w),(l+.8,w)],rgba("a8c3c7",integer(1,9)),uniform(.41,.8))
  plate.alpha_composite(ink)
  save(plate,"eclipse.webp",95,1440)
  proof(plate,"eclipse",700)


if __name__=="__main__":
  sky()
  eclipse()
