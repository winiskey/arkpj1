"""Light and dark washes, roots and the seed used by the entry animation."""
from atelier import *
from folio import margin_script, blossom, twig_ink

def threshold():
    seed(1238)
    dim=(1840,1035)
    X,Y=axes(dim,1.15)
    puffs=fbm(dim,[(5,4,1),(14,7,.6),(33,29,.28),(80,48,.21),(166,84,.2),(463,387,.13)])
    spread=np.exp(-((X-799)/569)**2-((Y-436)/361)**2)
    pulp=field(dim,*dim)*3.79
    score=167-17*spread+10*np.sin((Y-31)/800*pi)+puffs*5.4+pulp
    score-=(np.exp(-((X-854)/205)**2-((Y-445)/167)**2)*(24+9*puffs))
    sheet=colorize(score,[(49,"9a5d55"),(89,"c18e75"),(125,"d7ba9f"),(150,"d6c6b5"),(170,"daddd2"),(181,"eae5d7"),(211,"faf4e5")])
    p=Pen(sheet,1.15)
    # A thin copper meridian, specks and half-legible circles.
    for s in [-1,1]:
        x=800+620*s
        p.ring(x,365,254,rgba("806044",72),1)
        p.ring(x,365,259,rgba("806044",117),.6)
        for i in range(23):
            angle=uniform(0,tau)
            xx,yy=x+272*cos(angle),365+272*sin(angle)
            margin_script(p,xx,yy,uniform(21,48),.98,rgba("60412a",integer(41,148)),angle+pi/2)
        for a,b,w in [(0,13,440),(1,11,490),(2,6,475)]:
            p.arc(800,450,w+a*2,213+b*9,242+b*9,rgba("876242",87),1.3)
            p.arc(800,450,w+a*2,39+b*9,64+b*9,rgba("876242",104),.9)
        for i in range(3):
            margin_script(p,x-135,375+i*17,uniform(154,275),1,rgba("53321a",integer(55,145)))
    for i in range(378):
        x,y=uniform(0,1600),uniform(0,900)
        k=uniform(.2,2.4)
        p.oval(x,y,k,k*uniform(.4,1.11),rgba("73432d",integer(22,116)))
    save(sheet,"wash.webp",80,1512)
    # Night sky is deliberately free of a central motif. It is composed in canvas.
    score=11+50*spread+21*np.exp(-((Y-706)/185)**2-((X-777)/828)**2)+puffs*4.8+pulp
    midnight=colorize(score,[(1,"06080f"),(18,"0a1018"),(36,"0a1720"),(52,"0a252a"),(72,"153b40"),(98,"416066")])
    p=Pen(midnight,1.15)
    for i in range(1199):
        x,y=uniform(0,1600),uniform(0,900)
        k=(random.random()**4)*1.32
        p.oval(x,y,k,k,rgba(choice(["dffef7","d4ad6d","e1dac6"]),integer(17,154)))
    for s in [-1,1]:
        x=800+s*693
        y=407+s*383
        for r in [114,133,143,190,405,412,425]:
            p.ring(x,y,r,rgba("d6a461",integer(21,111)),.81)
        for i in range(10):
            ang=uniform(0,tau)
            u,v=x+196*cos(ang),y+196*sin(ang)
            margin_script(p,u,v,uniform(21,104),1.2,rgba("d7a965",integer(34,124)),ang+pi/2)
    save(midnight,"depths.webp",85,1728)
    k=2.8
    layer=Image.new("RGBA",(round(640*k),round(534*k)))
    p=Pen(layer,k)
    for s in [-1,1]:
        def flip(pts):return [(320+s*(x-320),y) for x,y in path(pts)]
        for t in [
            "M320 304 C301 370 428 349 450 303 C506 169 522 271 613 164",
            "M320 304 Q322 379 375 415 Q465 462 510 392 Q537 354 604 422",
            "M320 304 Q299 373 358 379 Q433 384 440 401 Q446 424 419 407",
            "M320 304 Q415 353 437 237 Q439 178 481 157 Q524 139 514 103",
            "M426 284 Q460 232 427 184 Q403 143 452 119",
            "M437 222 Q478 145 462 108 Q445 75 486 62",
            "M464 283 Q493 261 525 285 Q553 307 581 288",
            "M374 414 Q404 444 409 476 Q412 497 438 494",
            "M327 353 C326 451 344 428 386 479 Q397 497 351 520",
            "M320 316 C311 372 238 373 290 443 Q332 483 293 488",
        ]:
            pat=flip(t)
            p.taper(pat,[uniform(2,7),uniform(4,8),.54],"652627")
            p.taper(pat,[1,uniform(1.7,3),.15],choice(["be3d40","c64539","a13038","a45a3b"]))
            p.taper(pat,[.7,.58,.04],"e4a95c")
        for a,b,c in [(473,167,1),(451,118,2),(445,396,-1),(526,285,1),(584,408,-1),(404,458,2)]:
            p.star(320+s*(a-320),b,uniform(4,7),"d7ac69",2)
    twig_ink(p,"M322 362 Q312 306 322 237",[8,13,3],"932f2d")
    blossom(p,320,286,1.86)
    p.star(320,232,41,"fff2cb",1.94)
    p.star(320,232,18,"ecbc62",1.57)
    p.star(320,232,13,"fffdf2",1.68)
    tint_layer=layer.convert("RGB")
    tint_layer=tone(tint_layer,fbm(layer.size,[(123,174,4),(753,691,5),(*layer.size,6)]))
    tint_layer.putalpha(layer.getchannel("A"))
    save(tint_layer,"seed.webp",92,1040)
    proof(tint_layer,"seed",612)

if __name__=="__main__":
    threshold()
