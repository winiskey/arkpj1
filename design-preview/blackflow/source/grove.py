"""Pen and wash techniques for the tree tunnel, vines and tropical foliage."""
from atelier import *

def blade(p,x,y,dx,dy,wide,c,shade=None,shine=None,curve=None,veins=False):
    length=max(1,math.hypot(dx,dy))
    nx=-dy/length;ny=dx/length
    bend=uniform(-.64,.64)*wide if curve is None else curve
    def edge(t,k):
        dep=(sin(t*pi)**.89)*(bend+k*wide*.5*(1.08-.34*t))
        return x+t*dx+nx*dep,y+t*dy+ny*dep
    if not shade:
        p.poly([edge(t,.93) for t in [0,.28,.65,1]]+[edge(t,-1) for t in [.69,.32]],c)
        return
    ts=[i/10 for i in range(11)]
    spine=[edge(t,0) for t in ts]
    p.poly([edge(t,1) for t in ts]+[edge(t,-1) for t in reversed(ts)],c)
    p.poly([edge(t,1) for t in ts]+spine[::-1],shade)
    if shine:
        p.taper(spine,[max(1,wide*.044),1.13,.22],shine)
        p.line([edge(t,-1) for t in ts[:6]],shine,.48)
    if veins:
        for i in range(1,13):
            t=i/15
            for s in [-1,1]:
                p.taper([edge(t,0),edge(t+.024,s*.51),edge(t+.134,s*.98)],[.65,.7,.05],rgba(shine,79 if s==-1 else 49))

def tuft(p,x,y,w,h,color,sz=4,n=38):
    for _ in range(n):
        a=uniform(0,tau);k=uniform(.07,1)**.5
        r=sz*uniform(.7,1.83)
        u=x+k*w*cos(a);v=y+k*h*sin(a)
        c=tint(color,uniform(.71,1.28))
        if integer(0,7)==3:
            p.poly([(u-r,v),(u-r*.3,v-1.5*r),(u+r*.83,v-r*.57),(u+r,v+r*.7),(u+r*.36,v+r),(u-r*.65,v+r*.36)],c)
        else:
            rot=uniform(-.2,3.5)
            dx,dy=r*cos(rot),r*sin(rot)
            p.poly([(u-dx,v-dy),(u-dy*.51,v+dx*.51),(u+dx,v+dy),(u+dy*.64,v-dx*.64)],c)

def twig(p,x,y,angle,length,width,c,depth=3,sz=4):
    a1=angle+uniform(-.23,.23)
    x2=x+cos(a1)*length;y2=y+sin(a1)*length
    u=x+cos(angle)*length*.46;v=y+sin(angle)*length*.46
    p.taper([(x,y),(u,v),(x2,y2)],[width,width*.69,width*.35],c)
    if depth>0:
        twig(p,x2,y2,a1+uniform(-.46,.46),length*uniform(.64,.8),width*.63,c,depth-1,sz)
        s=choice([-1,1])
        twig(p,u,v,a1+s*uniform(.48,1.1),length*uniform(.45,.9),width*.58,c,depth-1,sz)
        if depth>=2 and integer(0,1):
            twig(p,x2,y2,a1-s*uniform(.46,1.27),length*uniform(.37,.67),width*.48,c,depth-1,sz)
    else:
        tuft(p,x2,y2,length*.72+sz*1.74,length*.31+sz*1.6,c,sz,integer(10,32))

def fern(p,x,y,dx,dy,r,c,sh,hi,n=20,curl=0):
    c=rgb(c);sh=rgb(sh);hi=rgb(hi)
    def point(t):
        return (x+dx*(1-(1-t)**1.09)+curl*sin(pi*t),y+dy*t-abs(dx)*.33*sin(pi*t))
    p.taper([point(i/32) for i in range(33)],[max(2,r*.091),1.77,.25],hi)
    for i in range(1,n):
        t=i/n
        xx,yy=point(t)
        u,v=point(t+.012)
        a=atan2(v-yy,u-xx)
        for s in [-1,1]:
            k=uniform(.87,1.18)
            length=r*(.25+.86*sin(pi*t)**.66)*(1.11-t*.56)*k
            ang=a+s*(1.15-.74*t)+uniform(-.1,.1)
            col=mix(sh,c,uniform(.3,1))
            blade(p,xx,yy,length*cos(ang),length*sin(ang),r*.30*(1-t*.49),col,sh,hi if i%4==0 else None,s*k*length*.1)
    xx,yy=point(.95);u,v=point(1)
    blade(p,xx,yy,(u-xx)*3,(v-yy)*3,r*.22,c,sh,hi)

def palm(p,x,y,k,col,light,wide=.5,n=8):
    for j in range(n):
        theta=-pi*j/(n-1)+uniform(-.08,.08)
        length=uniform(.75,1.30)*k
        u=length*cos(theta);v=length*sin(theta)
        shade=tint(col,uniform(.41,.79))
        c=mix(col,light,uniform(.02,.31))
        blade(p,x,y,u,v,wide*length*uniform(.57,1.04),c,shade,mix(c,light,.61),uniform(-.22,.19)*length,length>59)
        if length>46:
            p.line([(x,y),(x+u*.19,y+v*.19)],shade,1.5)

def vine(p,x0,y0,length,c,w,leaf=1,lean=0):
    phase=uniform(0,6)
    def pt(t):
        return x0+sin(t*6+phase)*length*.012+3*cos(t*14)+lean*t,y0+length*t
    p.taper([pt(i/36) for i in range(37)],[w,w*.78,w*.27,.13],c)
    for j in range(int(length/3.2)):
        t=uniform(.03,1)
        u,v=pt(t)
        if sin(t*21+phase)>.3 or not leaf:continue
        k=leaf*uniform(.2,1.11)*(.96-t*.5)
        d=choice([-1,1])
        blade(p,u,v,uniform(3,12)*k*d,uniform(8,19)*k,uniform(4,11)*k,tint(c,uniform(.77,1.3)))
        if integer(1,16)==1:p.line([(u,v),(u+d*2,v+uniform(11,41))],c,.5)

def trunk(p,points,wd,base,light,details=1):
    q=path(points,55)
    main=tapered(q,wd)
    p.poly(main,base)
    n=len(q)
    def sample(i,f):
        x1,y1=main[i];x2,y2=main[-1-i]
        return x1+f*(x2-x1),y1+f*(y2-y1)
    for j in range(int(details*64)):
        start=integer(0,n-5)
        end=min(n-2,start+integer(3,39))
        f=uniform(.02,.98)
        phase=uniform(.01,tau)
        points=[sample(i,f+.016*sin(i*.21+phase)+uniform(-.007,.007)) for i in range(start,end+1)]
        col=mix(base,light,uniform(0,.56)*(.45+.62*abs(2*f-1)))
        if integer(0,3)==0:col=tint(base,uniform(.45,.89))
        width=uniform(1,wd[0]*.1)
        p.taper(points,[.15,width*.54,width,.07],col)
        if integer(0,3)==1:
            p.line(points,mix(col,light,uniform(.15,.41)),uniform(.39,.89))
    for i in range(int(75*details)):
        x,y=sample(integer(0,n-3),uniform(0,1))
        for j in range(integer(2,10)):
            xx=x+uniform(-12,12);yy=y+uniform(-10,12)
            p.line([(xx,yy),(xx+uniform(-2,1),yy+uniform(-.25,8))],rgba(mix(base,light,uniform(.25,.73)),integer(35,175)),uniform(.3,1.34))
    for side in [.994,.02]:
        p.taper([sample(i,side) for i in range(n)],[.25,2,.55],rgba(light,87))

def barkroot(p,a,w,c,l):
    q=path(a,36)
    p.taper(q,w,c)
    for k in range(12):
        rec=tapered(q,[i*uniform(.28,.97) for i in w])
        f=uniform(-.38,.42)
        p.taper([(x+(rec[i][0]-x)*f*2,y+(rec[i][1]-y)*f*2) for i,(x,y) in enumerate(q)],[0,uniform(1,4),.1],mix(c,l,uniform(-.51,.59)))
    p.line(tapered(q,w)[:len(q)],l,.74)
