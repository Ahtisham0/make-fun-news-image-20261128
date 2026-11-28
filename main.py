import os,struct,zlib
W,H=1024,1024
CHARS="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 .,:-'()/&%+=!?"
FONT=bytes.fromhex("0e11111f1111111e11111e11111e0e11101010110e1e11111111111e1f10101e10101f1f10101e1010100e11101711110f1111111f1111110e04040404040e0702020202120c111214181412111010101010101f111b1515111111111915131111110e11111111110e1e11111e1010100e11111115120d1e11111e1412110f10100e01011e1f0404040404041111111111110e11111111110a041111111515150a11110a040a111111110a040404041f01020408101f0e11131519110e040c040404040e0e11010608101f1f02040201110e02060a121f02021f101e0101110e0608101e11110e1f0102040808080e11110e11110e0e11110f01020c0000000000000000000000000c0c000000000c0408000c0c000c0c000404080000000000000e000000000204080808040208040202020408010202040808100c12140815120d191a0204080b130004040e04040000000e000e0000040404040400040e110106040004")
PAPER=(247,243,234);INK=(20,32,52);NAVY=(20,36,62);GOLD=(232,184,75);WHITE=(255,255,255)
px=bytearray(W*H*3)
def fill(c):
    for i in range(0,W*H*3,3):px[i:i+3]=bytes(c)
def rect(x,y,w,h,c):
    x=max(0,x);y=max(0,y);w=min(w,W-x);h=min(h,H-y)
    for r in range(y,y+h):
        o=(r*W+x)*3
        for k in range(w):px[o+k*3:o+k*3+3]=bytes(c)
def dot(x,y,c,s=1):
    rect(x,y,s,s,c)
def line(x0,y0,x1,y1,c,t=1):
    dx=abs(x1-x0);dy=-abs(y1-y0);sx=1 if x0<x1 else -1;sy=1 if y0<y1 else -1;e=dx+dy
    while True:
        rect(x0-t//2,y0-t//2,t,t,c)
        if x0==x1 and y0==y1:break
        e2=2*e
        if e2>=dy:e+=dy;x0+=sx
        if e2<=dx:e+=dx;y0+=sy
def circ(cx,cy,r,c):
    for y in range(-r,r+1):
        dx=int((r*r-y*y)**.5)
        rect(cx-dx,cy+y,2*dx+1,1,c)
def tri(p,q,r,c):
    vs=sorted([p,q,r],key=lambda v:v[1])
    (x0,y0),(x1,y1),(x2,y2)=vs
    def edge(xa,ya,xb,yb,y):
        return xa if ya==yb else xa+(xb-xa)*(y-ya)/(yb-ya)
    for y in range(y0,y2+1):
        a=edge(x0,y0,x2,y2,y);b=edge(x0,y0,x1,y1,y) if y<=y1 else edge(x1,y1,x2,y2,y)
        rect(int(min(a,b)),y,int(abs(a-b))+1,1,c)
def text(s,x,y,sc,c):
    s=s.upper()
    for ch in s:
        i=CHARS.find(ch)
        if i<0:i=36
        g=FONT[i*7:i*7+7]
        for r in range(7):
            b=g[r]
            for col in range(5):
                if b>>(4-col)&1:rect(x+col*sc,y+r*sc,sc,sc,c)
        x+=6*sc
    return x
def tw(s,sc):return len(s)*6*sc-sc
def wrap(s,sc,mw):
    lines=[];cur=""
    for w in s.split():
        t=(cur+" "+w).strip()
        if tw(t,sc)<=mw:cur=t
        else:
            if cur:lines.append(cur)
            cur=w
    if cur:lines.append(cur)
    return lines
def png():
    raw=b"".join(b"\0"+bytes(px[r*W*3:(r+1)*W*3]) for r in range(H))
    def chk(t,d):
        c=struct.pack(">I",len(d))+t+d
        return c+struct.pack(">I",zlib.crc32(t+d)&0xffffffff)
    ih=struct.pack(">IIBBBBB",W,H,8,2,0,0,0)
    return b"\211PNG\r\n\032\n"+chk(b"IHDR",ih)+chk(b"IDAT",zlib.compress(raw,9))+chk(b"IEND",b"")
DIRS=[(0,-1),(1,-1),(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1)]
STORIES=[
 ("AFGHANISTAN",(179,64,42),"SCHOOL BLAST KILLS 7 IN KUNAR","Blast at a depot beside a school in Asadabad kills 7 pupils and hurts nearly 100.",1),
 ("UKRAINE",(46,111,176),"RECORD DRONE NIGHT OVER RUSSIA","Moscow claims 1,246 Ukrainian drones shot down overnight. Kyiv offers a Black Sea ceasefire.",2),
 ("GULF OF OMAN",(14,124,123),"US STOPS SHIP IN IRAN BLOCKADE","US forces disable the Pacific Archer in the Gulf of Oman. A Houthi missile is downed over Riyadh.",3),
 ("AUSTRALIA",(122,90,166),"VICTORIA SWEEPS LABOR OUT","Conservatives win a landslide, ending 12 years of Labor rule. Jess Wilson to lead Victoria.",4),
 ("TAIWAN",(192,122,26),"TAIWAN VOTES AS CHINA CIRCLES","Local elections and a nuclear vote as China sends 33 warplanes and 8 warships around the island.",5),
 ("KENYA",(62,125,50),"CULT LEADER GUILTY OF 123 DEATHS","Paul Mackenzie convicted of the manslaughter of 123 followers who fasted to death in Shakahola.",6),
]
def icon(n,ox,oy,col):
    cx,cy=ox+76,oy+118
    if n==1:
        bx,by=cx,cy-45
        for dx,dy in DIRS:line(bx,by,bx+dx*26,by+dy*26,(230,120,40),3)
        circ(bx,by,8,(200,60,30))
        rect(cx-38,cy+5,76,48,(190,170,140))
        tri((cx-44,cy+5),(cx+44,cy+5),(cx,cy-22),(150,60,40))
        rect(cx-10,cy+22,20,31,(90,50,30))
    elif n==2:
        rect(cx-16,cy-8,32,16,(40,60,90))
        for sx,sy in [(-1,-1),(1,-1),(-1,1),(1,1)]:
            line(cx+sx*14,cy+sy*6,cx+sx*42,cy+sy*20,(40,60,90),3)
            circ(cx+sx*46,cy+sy*24,9,(120,140,160))
        circ(cx,cy,4,GOLD)
    elif n==3:
        line(cx-34,cy-52,cx-34,cy+10,col,4)
        tri((cx-34,cy-52),(cx-34,cy-34),(cx-8,cy-34),(200,60,30))
        rect(cx-48,cy+10,96,20,(60,90,120))
        tri((cx+48,cy+10),(cx+48,cy+30),(cx+70,cy+10),(60,90,120))
        for k in range(3):line(cx-60,cy+44+k*12,cx+70,cy+44+k*12,(90,160,200),3)
    elif n==4:
        rect(cx-16,cy-54,32,38,INK);rect(cx-14,cy-52,28,34,WHITE)
        line(cx-10,cy-42,cx+10,cy-42,(150,150,150),2)
        rect(cx-38,cy-14,76,58,col)
        line(cx-24,cy-8,cx+24,cy-8,INK,4)
        line(cx-18,cy+28,cx-6,cy+40,(46,160,80),5);line(cx-6,cy+40,cx+20,cy+8,(46,160,80),5)
    elif n==5:
        circ(cx,cy-28,20,GOLD)
        for dx,dy in DIRS:line(cx+dx*24,cy-28+dy*24,cx+dx*36,cy-28+dy*36,GOLD,3)
        rect(cx-38,cy+8,76,52,col)
        line(cx-24,cy+14,cx+24,cy+14,INK,4)
    else:
        line(cx,cy-52,cx,cy+34,(90,70,40),4)
        line(cx-40,cy-44,cx+40,cy-44,(90,70,40),4)
        line(cx-40,cy-44,cx-40,cy-18,(90,70,40),3);line(cx+40,cy-44,cx+40,cy-18,(90,70,40),3)
        tri((cx-58,cy-18),(cx-22,cy-18),(cx-40,cy+8),(150,110,60))
        tri((cx+22,cy-18),(cx+58,cy-18),(cx+40,cy+8),(150,110,60))
        line(cx-30,cy+40,cx+30,cy+40,(90,70,40),4)
def panel(i,s):
    tag,col,head,body,ic=s
    x=8+512*(i%2);y=130+282*(i//2)
    rect(x,y,496,270,WHITE)
    rect(x,y,496,34,col)
    text(tag,x+12,y+9,2,WHITE)
    icon(ic,x+8,y+34,col)
    tx=x+168;yy=y+52
    for ln in wrap(head,3,314)[:2]:
        text(ln,tx,yy,3,INK);yy+=24
    yy+=6
    for ln in wrap(body,2,314)[:5]:
        text(ln,tx,yy,2,(70,70,70));yy+=16
def main():
    fill(PAPER)
    rect(0,0,W,118,NAVY);rect(0,118,W,4,GOLD)
    t="THE WORLD TODAY";text(t,(W-tw(t,5))//2,16,5,GOLD)
    d="SATURDAY 28 NOVEMBER 2026";text(d,(W-tw(d,3))//2,72,3,WHITE)
    for i,s in enumerate(STORIES):panel(i,s)
    f="SOURCES: AP - REUTERS - RFE/RL - MSF";text(f,(W-tw(f,2))//2,984,2,INK)
    out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output");os.makedirs(out,exist_ok=True)
    open(os.path.join(out,"entry.png"),"wb").write(png())
main()
