"""Colour separations and the foliage at the edge of the celestial plate."""
from atelier import (Image, ImageFilter, Pen, axes, choice, colorize, fbm, field,
                     glaze, integer, mask, np, pi, proof, random, rgba, save, seed,
                     sin, cos, tau, tone, uniform, path)


def print_coat(pic, alpha, name, k):
  """Use the old drawing as the dark separation. Retain the gilded linework."""
  fg=pic.convert("RGB")
  scale=pic.width/(505 if name=="stag" else 832)
  x,y=axes(pic.size,scale)
  red,green,blue=(np.array(c,dtype=np.float32) for c in fg.split())
  ivory=red*.44+green*.37+blue*.19
  grit=field(pic.size,*pic.size)
  wave=fbm(pic.size,[(12,13,.95),(28,24,.66),(79,84,.37),(151,196,.26)])
  if name=="stag":
    # Reverse the light on the breast; retain blue-black hooves and fine dark outlines.
    tone_value=.57*red+.25*green+.18*blue+4*wave+4.8*grit
    tone_value+=np.clip((278-y)/37,0,1)*21
    tone_value+=np.exp(-((x-262)/94)**2-((y-386)/82)**2)*8
    palette=[(0,"070c16"),(25,"0e1627"),(42,"242443"),(63,"556789"),(80,"8da8b8"),
             (93,"b5ccc9"),(112,"dce0d1"),(148,"f5ecd6"),(190,"e5cea1")]
    out=colorize(tone_value,palette)
    gilt=np.clip((red-blue-38)/70,0,1)*np.clip((green-56)/80,0,1)
    branch=np.clip((211-y)/36,0,1)
    glaze(out,"f2dfaf",branch*np.clip((red-48)*1.85,0,167))
    glaze(out,"f5d093",gilt*174)
    # Leave a crimson trace along the vein that links the antlers to the heart.
    line=Pen(out,k)
    line.taper("M167 201 Q172 305 247 342 Q286 357 294 400",[.5,4.4,2.8,.4],rgba("922036",243))
    line.taper("M178 253 Q188 305 247 342",[.3,1.2,.4],"fa7b61")
    line.taper("M188 434 Q237 395 190 356",[.3,2,.1],rgba("983043",125))
    line.line("M169 335 Q212 331 244 296",rgba("ab1c2d",218),4)
    line.line("M164 320 Q201 319 234 285",rgba("25142a",199),3.7)
    # A heart in the same visual language as the seed.
    line.oval(233,365,15,15,"491b2b","d3a974",1)
    line.ring(233,365,21,rgba("562236",178),.76)
    line.star(233,365,10,"ffdda3",1.46)
    line.line([(233,329),(233,404)],"d39e71",.8)
    for i in range(7):
      x0,y0=233+cos(i*tau/7)*26,365+sin(i*tau/7)*26
      line.oval(x0,y0,1.74,1.74,"722334")
    for i in range(14):
      line.taper([(171+i*.6,303),(219+i*.7,305-i*.72),(245+i*.67,346-i*1.2)],
                 [.1,1,.3],rgba("172f41",uniform(61,124)))
    restore=np.exp(-((x-147)/28)**4-((y-227)/16)**4)
    out.paste(fg,mask=mask(restore*255))
    stripes=np.sin(1.37*x-.75*y+4.6*np.sin(.055*y-.012*x)+wave)
    glaze(out,"11233a",np.clip(stripes-.33,0,1)*np.clip((red-30)/111,0,1)*116)
    glaze(out,"f9f0c8",np.clip(-stripes-.34,0,1)*78)
  else:
    score=ivory*.86+blue*.22+4.1*wave+grit*3.1
    out=colorize(score,[(0,"040614"),(19,"0c0d20"),(27,"191537"),(40,"302460"),
                        (61,"43448e"),(87,"6272b6"),(128,"999ac3"),(183,"d2c6a9"),(239,"ffe6ad")])
    gilded=np.clip((red-blue+5)/35,0,1)*np.clip((green-35)/32,0,1)
    glaze(out,"f5cf8c",gilded*np.clip((red-51)*2.05,5,255))
    glaze(out,"8e283e",np.clip((red-green-35)/45,0,1)*np.clip((x-423)/58,0,1)*194)
    stripe=np.sin(.73*y+.31*x+9*np.cos(.011*x+.016*y)+wave*.31)
    glaze(out,"8c9bb4",np.clip(stripe-.46,0,1)*79)
    glaze(out,"010817",np.clip(-stripe-.27,0,1)*91)
    restore=np.exp(-((x-188)/47)**4-((y-271)/23)**4)
    out.paste(fg,mask=mask(restore*201))
    # Metalpoint edge against a dark sky.
    ins=alpha.filter(ImageFilter.MinFilter(9))
    rim=np.array(alpha,dtype=np.float32)-np.asarray(ins)
    glaze(out,"b2b4e0",rim*np.clip(.41+wave*.22,.04,.73))
  out=tone(out,grit*3.6)
  out.putalpha(alpha)
  return out


def leaves(p,x,y,length,angle,slant,color,lit,alpha):
  """Curved sepals and fernlets with a scraped midrib."""
  l=length
  w=l*uniform(.09,.184)
  curve=slant*l*uniform(.11,.24)
  d=Pen(p.im,p.k,*p.point(x,y),angle)
  def ribs(t,side):
    x=t*l
    y=curve*sin(pi*t)*(.52+.59*t)
    return x, y+side*w*max(0,sin(t*pi))**.72*(1.1-.6*t+.062*sin(27*t))
  steps=np.linspace(0,1,31)
  d.poly([ribs(t,1) for t in steps]+[ribs(t,-1) for t in reversed(steps)],color)
  d.taper([ribs(t,uniform(-.04,.04)) for t in steps],[.7,1.16,0],rgba(lit,alpha))
  d.taper([ribs(t,1) for t in steps],[.3,1.4,.15],rgba(lit,alpha*.58))
  for i in range(1,17):
    t=i/18
    s=choice([-1,1])
    d.taper([ribs(t,0),ribs(t+.05,.57*s),ribs(min(t+.094,1),s)],[0,.94,0],rgba(lit,alpha*.59))


def frond(p,s,sz,light):
  pts=path(s,72)
  color=choice(["080b14","080f19","050a0f","0c121f"])
  p.taper(pts,[sz*.067,sz*.042,.35],color)
  p.taper(pts,[.5,1.1,.16],rgba("60756d",light))
  for i in range(6,len(pts)-3,5):
    x,y=pts[i]
    t=i/len(pts)
    base=np.arctan2(pts[i+1][1]-y,pts[i+1][0]-x)
    for sign in (1,-1):
      a=base+sign*uniform(.43,1.39)
      l=sz*(1-.71*t)*uniform(.78,1.26)
      leaves(p,x,y,l,a,sign,color,choice(["7aa49a","99a79c","6f7695"]),light*uniform(.56,1.26))
  leaves(p,*pts[-2],sz*.44,base,.4,color,"aaa47b",light)


def bough():
  seed(846)
  k=2
  im=Image.new("RGBA",(int(720*k),int(540*k)))
  p=Pen(im,k)
  for s,size,lit in [
    ("M-29 558 C68 352 101 212 11 99",105,90),
    ("M-61 553 C47 288 202 390 279 211",114,100),
    ("M-18 549 C161 498 277 514 440 369",98,118),
    ("M174 588 C305 445 458 559 615 477",75,109),
    ("M24 546 C131 379 226 517 297 395",74,112)]:
    frond(p,s,size,lit)
  for s in ["M-49 543 C94 366 -7 250 210 221 C298 210 224 115 175 177",
            "M129 612 C428 488 271 330 451 352 Q552 374 566 247",
            "M-49 553 C182 488 154 330 300 307 Q396 291 380 230"]:
    p.taper(s,[12,4,1.3,0],"080c13")
    p.taper(s,[1,1.7,.3,0],rgba("dcb678",140))
  for i in range(58):
    t=uniform(.05,1.6)
    x=uniform(7,376)*cos(t)
    y=550-uniform(67,312)*sin(t)
    p.oval(x,y,uniform(1,2),uniform(1.7,4),rgba("d0a46b",integer(40,187)))
  # Leave a solid silhouette under the engraved leaves.
  for s,size in [("M-44 573 C71 437 5 413 84 275",147),
                 ("M-31 579 C163 421 202 580 327 468",111),
                 ("M-26 468 C1 299 64 240 9 87",78)]:
    frond(p,s,size,61)
  a=im.getchannel("A")
  new_alpha=a.filter(ImageFilter.MaxFilter(5))
  pigment=Image.new("RGBA",im.size,"#050a12")
  pigment.alpha_composite(im)
  pigment.putalpha(new_alpha)
  im=pigment
  save(im,"bough.webp",91,1270)
  proof(im,"bough",530)


if __name__=="__main__":
  bough()
