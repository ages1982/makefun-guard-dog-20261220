"""World's Worst Guard Dog: wordless snack-heist gag, stdlib PNG 1024x1024.
A proud guard dog (cap + star badge) boosts a raccoon up to the cookie jar
on the kitchen counter, beaming, tail wagging. No text anywhere."""
import os, struct, zlib, math
W=H=1024
px=bytearray(W*H*3)
INK=(38,34,52); WALL=(255,232,196); WALL2=(250,214,164); CAB=(94,164,168); CABD=(62,122,128)
COUNTER=(146,92,58); COUNTER2=(116,70,42); FLOOR=(196,138,96)
DOG=(244,178,92); DOGD=(214,138,62); CREAM=(255,240,214); PINK=(248,150,164); RED=(216,64,72)
NAVY=(44,58,110); GOLD=(252,204,72); GREY=(128,134,148); GREYD=(84,90,106); WHITE=(255,255,255)
COOKIE=(196,128,66); CHOC=(92,54,32); GLASS=(186,226,232); GREEN=(96,176,110)
def setp(x,y,c):
    if 0<=x<W and 0<=y<H:
        i=(y*W+x)*3; px[i:i+3]=bytes(c)
def rect(x0,y0,x1,y1,c):
    for y in range(max(0,y0),min(H,y1)):
        for x in range(max(0,x0),min(W,x1)): setp(x,y,c)
def ellipse(cx,cy,rx,ry,c,rot=0.0):
    ca,sa=math.cos(rot),math.sin(rot)
    R=int(math.hypot(rx,ry))+2
    for y in range(cy-R,cy+R+1):
        for x in range(cx-R,cx+R+1):
            dx,dy=x-cx,y-cy
            u=(dx*ca+dy*sa)/rx; v=(-dx*sa+dy*ca)/ry
            if u*u+v*v<=1: setp(x,y,c)
def ell_o(cx,cy,rx,ry,c,rot=0.0,w=7):
    ellipse(cx,cy,rx+w,ry+w,INK,rot); ellipse(cx,cy,rx,ry,c,rot)
def circ(cx,cy,r,c): ellipse(cx,cy,r,r,c)
def circ_o(cx,cy,r,c,w=6): ell_o(cx,cy,r,r,c,0,w)
def line(x0,y0,x1,y1,c,w=8):
    n=max(abs(x1-x0),abs(y1-y0),1)
    for i in range(n+1):
        x=int(x0+(x1-x0)*i/n); y=int(y0+(y1-y0)*i/n)
        ellipse(x,y,w//2,w//2,c)
def poly(pts,c):
    ys=[p[1] for p in pts]
    for y in range(min(ys),max(ys)+1):
        xs=[]
        for i in range(len(pts)):
            x0,y0=pts[i]; x1,y1=pts[(i+1)%len(pts)]
            if (y0<=y<y1) or (y1<=y<y0):
                xs.append(x0+(y-y0)*(x1-x0)/(y1-y0))
        xs.sort()
        for i in range(0,len(xs)-1,2):
            rect(int(xs[i]),y,int(xs[i+1])+1,y+1,c)
def poly_o(pts,c,w=7):
    poly(pts,c)
    for i in range(len(pts)):
        line(pts[i][0],pts[i][1],pts[(i+1)%len(pts)][0],pts[(i+1)%len(pts)][1],INK,w)
def arc(cx,cy,rx,ry,a0,a1,c,w=8):
    steps=60; prev=None
    for i in range(steps+1):
        a=a0+(a1-a0)*i/steps
        p=(int(cx+rx*math.cos(a)),int(cy+ry*math.sin(a)))
        if prev: line(prev[0],prev[1],p[0],p[1],c,w)
        prev=p
def star(cx,cy,r,c):
    pts=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5; rr=r if i%2==0 else r*0.45
        pts.append((int(cx+rr*math.cos(a)),int(cy+rr*math.sin(a))))
    poly_o(pts,c,4)
def heart(cx,cy,s,c):
    circ(cx-s//2,cy-s//3,s//2,c); circ(cx+s//2,cy-s//3,s//2,c)
    poly([(cx-s,cy),(cx+s,cy),(cx,cy+s)],c)
def cookie(cx,cy,r):
    circ_o(cx,cy,r,COOKIE,5)
    for dx,dy in [(-.4,-.2),(.3,-.45),(.45,.25),(-.15,.4),(0,0)]:
        circ(cx+int(dx*r),cy+int(dy*r),max(4,r//6),CHOC)

# kitchen
rect(0,0,W,H,WALL)
for x in range(0,W,128): rect(x,0,x+4,640,WALL2)
rect(0,880,W,H,FLOOR)
# window with moon (night heist)
rect(700,60,960,330,INK); rect(714,74,946,316,(36,48,96))
circ(880,140,42,(250,240,190)); circ(862,128,38,(36,48,96))
for sx,sy in [(760,120),(800,210),(740,260),(910,250)]: star(sx,sy,10,WHITE)
rect(822,74,836,316,INK); rect(714,188,946,202,INK)
# wall cabinets left
rect(40,60,430,300,CABD); rect(56,76,222,284,CAB); rect(238,76,414,284,CAB)
circ(205,180,10,GOLD); circ(255,180,10,GOLD)
# counter + cabinets below
rect(0,620,W,668,COUNTER); rect(0,668,W,690,COUNTER2)
rect(0,690,W,880,CABD)
for x in (60,330,600,830): rect(x,716,x+180,852,CAB); circ(x+150,784,9,GOLD)

# ---- raccoon on counter (right), reaching into tipped cookie jar ----
# striped tail curling up
for i,(tx,ty) in enumerate([(872,600),(916,566),(940,516),(936,462),(906,420)]):
    circ_o(tx,ty,34,GREY if i%2==0 else GREYD,5)
# body
ell_o(790,540,86,92,GREY,0.25)
ellipse(778,562,52,62,(214,218,228),0.25)
# feet on counter
ell_o(724,624,40,16,GREYD); ell_o(836,624,40,16,GREYD)
# head
circ_o(742,424,74,GREY,7)
poly_o([(688,372),(700,308),(742,356)],GREY,6)   # ears
poly_o([(762,356),(806,308),(812,374)],GREY,6)
poly([(700,352),(706,326),(728,350)],PINK); poly([(778,350),(798,326),(800,354)],PINK)
# mask
ellipse(742,420,66,34,INK)
circ(716,418,15,WHITE); circ(770,418,15,WHITE)
circ(722,414,7,INK); circ(776,414,7,INK)  # eyes glancing at cookies
# stuffed cheeks + muzzle
circ_o(700,466,30,(214,218,228),4); circ_o(786,466,30,(214,218,228),4)
ellipse(743,468,34,24,WHITE); circ(743,456,11,INK)
arc(743,468,20,14,0.15*math.pi,0.85*math.pi,INK,6)  # smug grin
# arm into jar / holding cookie
line(700,520,648,470,GREY,34)
cookie(642,462,30)
line(812,516,884,560,GREY,32)
cookie(896,566,30)

# tipped cookie jar on counter, cookies spilling toward dog
ellipse(598,452,74,92,GLASS,0.45)
cookie(586,430,28); cookie(622,478,26); cookie(572,492,24)
arc(598,452,80,98,0,2*math.pi,INK,7)
ellipse(646,398,46,30,(220,242,246),0.45); arc(646,398,50,34,0,2*math.pi,INK,6)
cookie(560,606,26); cookie(500,614,22); cookie(640,612,24)

# ---- guard dog (left), standing, boosting with raised paw ----
# wagging tail + motion arcs
arc(160,710,80,110,2.7,4.3,DOGD,44)
arc(120,640,120,150,3.4,4.6,INK,7); arc(96,640,150,180,3.4,4.6,INK,7)
# legs / feet
ell_o(300,906,86,30,DOGD); ell_o(470,906,86,30,DOGD)
rect(262,760,340,900,DOG); rect(424,760,502,900,DOG)
line(262,760,262,900,INK,6); line(502,760,502,900,INK,6)
# body
ell_o(382,680,168,196,DOG)
ellipse(382,716,104,140,CREAM)
# raised paw under raccoon's jar side (helping push jar) + other paw thumbs-up-ish wave
line(500,600,600,540,DOG,52); circ_o(612,534,40,DOG,6)
for dx in (-22,0,22): line(612+dx,502,612+dx,478,INK,6)
line(268,600,168,500,DOG,52); circ_o(156,490,42,DOG,6)
for dx in (-22,0,22): line(156+dx,458,156+dx,432,INK,6)
# collar + star badge
arc(382,512,120,60,0.1*math.pi,0.9*math.pi,RED,26)
star(382,596,34,GOLD)
# head
ell_o(382,356,158,140,DOG)
# floppy ears
ell_o(238,360,52,118,DOGD,0.25); ell_o(526,360,52,118,DOGD,-0.25)
# muzzle, nose, huge grin + tongue
ellipse(382,430,96,66,CREAM)
ell_o(382,392,42,30,INK,0,4)
arc(382,424,74,52,0.05*math.pi,0.95*math.pi,INK,9)
ell_o(382,492,34,52,PINK,0,5); line(382,452,382,520,INK,5)
# happy closed eyes (proud arcs) + raised brows
arc(306,336,36,30,math.pi*1.08,math.pi*1.92,INK,10)
arc(458,336,36,30,math.pi*1.08,math.pi*1.92,INK,10)
arc(306,292,40,20,math.pi*1.15,math.pi*1.85,DOGD,9)
arc(458,292,40,20,math.pi*1.15,math.pi*1.85,DOGD,9)
circ(286,402,22,(248,178,150)); circ(478,402,22,(248,178,150))  # blush
# guard cap
poly_o([(262,268),(382,176),(502,268)],NAVY,7)
ellipse(382,272,150,30,NAVY); arc(382,272,150,30,0,math.pi,INK,6)
star(382,232,26,GOLD)
# hearts of pride + sparkle
heart(596,300,26,RED); heart(648,368,18,RED); heart(150,300,18,RED)
star(660,240,16,GOLD); star(120,170,14,GOLD); star(560,180,12,GOLD)
# crumbs
for cx,cy in [(430,640),(500,648),(640,640),(700,648)]: circ(cx,cy,6,CHOC)

def chunk(t,data):
    c=struct.pack(">I",len(data))+t+data
    return c+struct.pack(">I",zlib.crc32(t+data)&0xffffffff)
raw=b"".join(b"\x00"+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
png=b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",W,H,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(raw,9))+chunk(b"IEND",b"")
out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(out,exist_ok=True)
with open(os.path.join(out,"entry.png"),"wb") as f: f.write(png)
print("entry.png",len(png))
