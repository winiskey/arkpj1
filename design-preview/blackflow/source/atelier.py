"""Illustration primitives for the Jingchu forest prints. All units are at design resolution."""
from pathlib import Path
import math, random, re
from math import sin, cos, sqrt, pi, atan2, exp
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageOps
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "art"
TMP = ROOT / ".checks"
ART.mkdir(exist_ok=True)
TMP.mkdir(exist_ok=True)
uniform = random.uniform
integer = random.randint
choice = random.choice
tau = 2*pi
def seed(n):
    global rng
    random.seed(n)
    rng = np.random.default_rng(n)

seed(314)
def rgb(c):
    if isinstance(c, str): return tuple(bytes.fromhex(c.strip("#")))
    return c

def rgba(c, a): return tuple(rgb(c)[:3]) + (int(max(0,min(a,255))),)
def mix(c1,c2,s):
    s=min(max(float(s),0),1)
    return tuple(round(a+(b-a)*s) for a,b in zip(rgb(c1),rgb(c2)))

def tint(c,r):return tuple(min(255,max(0,round(i*r))) for i in rgb(c))
def mask(x):return Image.fromarray(np.clip(x,0,255).astype("uint8"))
def field(dim,cols,rows=None):
    w,h=dim
    if rows is None:rows=round(h*cols/w)
    sample=rng.standard_normal((max(2,rows),max(2,cols)),dtype=np.float32)
    return np.asarray(Image.fromarray(sample).resize(dim,Image.Resampling.BICUBIC))

def fbm(dim,layers):
    a=np.zeros((dim[1],dim[0]),np.float32)
    for nx,ny,gain in layers:a+=field(dim,nx,ny)*gain
    return a

def axes(dim,unit=1):
    return np.arange(dim[0],dtype=np.float32)[None,:]/unit,np.arange(dim[1],dtype=np.float32)[:,None]/unit

def colorize(a,palette):
    return Image.fromarray(np.stack([np.interp(a,[x[0] for x in palette],[rgb(x[1])[i] for x in palette]).astype("uint8") for i in range(3)],axis=-1))

def tone(im,n):
    return Image.merge("RGB",[mask(np.asarray(c)+n) for c in im.convert('RGB').split()])

def glaze(im,c,m):
    im.paste(rgb(c) if isinstance(c,str) else c,(0,0,*im.size),m if isinstance(m,Image.Image) else mask(m))

def bloom(im,chan,radius,color,opacity=1):
    blurred=chan.filter(ImageFilter.GaussianBlur(radius))
    if opacity!=1:blurred=blurred.point(lambda v: min(255,int(v*opacity)))
    glaze(im,color,blurred)

def path(s,n=18):
    if not isinstance(s,str):return list(s)
    p=re.findall(r'[A-Za-z]|-?(?:\d+\.?\d*|\.\d+)',s)
    a=[]
    i=0
    mode='L'
    while i<len(p):
        if p[i].isalpha():
            mode=p[i]
            i+=1
            if mode=='Z':
                a.append(a[0])
                continue
        if mode in ('M','L'):
            a.append((float(p[i]),float(p[i+1])))
            i+=2
        elif mode in ('C','Q'):
            x0,y0=a[-1]
            x1,y1,x2,y2=map(float,p[i:i+4])
            i+=4
            if mode=="C":
                x3,y3=map(float,p[i:i+2])
                i+=2
                for j in range(1,n+1):
                    v=j/n;u=1-v
                    a.append((u**3*x0+3*u*u*v*x1+3*u*v*v*x2+v**3*x3,u**3*y0+3*u*u*v*y1+3*u*v*v*y2+v**3*y3))
            else:
                for j in range(1,n+1):
                    v=j/n;u=1-v
                    a.append((u*u*x0+2*u*v*x1+v*v*x2,u*u*y0+2*u*v*y1+v*v*y2))
        else:raise ValueError(mode)
    return a

def tapered(p,widths):
    pts=path(p)
    left=[];right=[]
    for i,(x,y) in enumerate(pts):
        x1,y1=pts[max(i-1,0)];x2,y2=pts[min(len(pts)-1,i+1)]
        k=(len(widths)-1)*i/max(len(pts)-1,1)
        j=min(int(k),len(widths)-2)
        rad=(widths[j]+(widths[j+1]-widths[j])*(k-j))*.5
        ang=atan2(y2-y1,x2-x1)
        dx,dy=rad*sin(ang),-rad*cos(ang)
        left.append((x+dx,y+dy));right.append((x-dx,y-dy))
    return left+right[::-1]

class Pen:
    def __init__(self,im,scale=1,x=0,y=0,angle=0):
        self.im=im
        self.d=ImageDraw.Draw(im,"RGBA" if im.mode=="RGB" else im.mode)
        self.k=scale
        self.tx=x;self.ty=y
        self.ca=cos(angle);self.sa=sin(angle)
    def point(self,x,y):
        return round((x*self.ca-y*self.sa)*self.k+self.tx),round((x*self.sa+y*self.ca)*self.k+self.ty)
    def pts(self,seq):return [self.point(x,y) for x,y in path(seq)]
    def line(self,p,c,w=1):
        self.d.line(self.pts(p),fill=rgb(c),width=max(1,round(self.k*w)),joint='curve')
    def poly(self,p,c,edge=None,w=1):
        arr=self.pts(p)
        self.d.polygon(arr,fill=rgb(c))
        if edge:self.d.line(arr+[arr[0]],fill=rgb(edge),width=max(1,round(self.k*w)),joint="curve")
    def taper(self,p,widths,c):
        self.poly(tapered(p,widths),c)
    def oval(self,x,y,r,h,c,edge=None,w=1):
        px,py=self.point(x,y);rr=round(r*self.k);hh=round(h*self.k)
        self.d.ellipse((px-rr,py-hh,px+rr,py+hh),fill=rgb(c),outline=rgb(edge),width=max(1,round(w*self.k)))
    def ring(self,x,y,r,c,w=.7):self.oval(x,y,r,r,None,c,w)
    def arc(self,x,y,r,start,end,c,w=.7,ratio=1):
        self.line([(x+r*cos(i*pi/180),y+r*ratio*sin(i*pi/180)) for i in np.linspace(start,end,max(4,round(abs(end-start)/2)))],c,w)
    def rect(self,x,y,u,v,c,edge=None,w=1,r=0):
        self.d.rounded_rectangle((*self.point(x,y),*self.point(u,v)),radius=round(r*self.k),fill=rgb(c),outline=rgb(edge),width=max(1,round(self.k*w)))
    def star(self,x,y,r,c,ratio=1):
        self.poly([(x+r*cos(i*pi/4)*(.17 if i%2 else 1),y+ratio*r*sin(i*pi/4)*(.17 if i%2 else 1)) for i in range(8)],c)
    def spiral(self,x,y,r,turns,rot,c,w=1):
        self.taper([(x+r*(1-t)*cos(rot+t*tau*turns),y+r*(1-t)*sin(rot+t*tau*turns)) for t in np.linspace(0,1,90)],[.15,w,w,.3],c)

def save(im,name,q=90,width=None):
    if width:
        im=im.resize((width,round(width*im.height/im.width)),Image.Resampling.LANCZOS)
    if name.endswith(".webp"):im.save(ART/name,quality=q,method=5)
    else:im.save(ART/name,optimize=True)
    print(name,im.size,(ART/name).stat().st_size,flush=True)

def proof(im,name,w=1050):
    p=im.copy()
    if p.mode=="RGBA":
        back=Image.new("RGB",p.size,"#112224")
        back.paste(p,mask=p.getchannel("A"))
        p=back
    p.thumbnail((w,round(w*1.25)),Image.Resampling.LANCZOS)
    p.save(TMP/(name+'.jpg'),quality=95,subsampling=0)
