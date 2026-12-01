# Reel 01/12/2026 "Fondo prima casa Consap": stessa casa, una sola differenza (la garanzia). Stile Zenith, omini, sottotitoli, cambi scena ogni 1,7 s (griglia di C'est La Vie non ancora misurata).
import sys,subprocess,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
FP="/usr/share/fonts/truetype/google-fonts/"
_C={}
def P(w,s):
    k=(w,s)
    if k not in _C: _C[k]=ImageFont.truetype("/usr/share/fonts/opentype/inter/"+{"Bold":"InterDisplay-Bold.otf","Medium":"Inter-Medium.otf","Regular":"Inter-Regular.otf"}[w],s)
    return _C[k]
W,H,FPS=1080,1920,30; DUR=30.0
WH=(245,241,232); G1=(143,169,152); G2=(70,84,110); G3=(38,48,70); GOLD=(201,164,76)
def ease(x): x=max(0.0,min(1.0,x)); return x*x*(3-2*x)
def back(x): x=max(0.0,min(1.0,x)); c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def lerp(a,b,t): return a+(b-a)*t
def eur(v): return f"{int(round(v)):,}".replace(",",".")+" €"
def spaced(d,xy,t,font,fill,sp=0.12,anchor="mm"):
    ws=[d.textlength(c,font=font) for c in t]; tw=sum(ws)+sp*font.size*(len(t)-1)
    x,y=xy; x0=x-tw/2 if anchor[0]=="m" else x
    for c,w in zip(t,ws): d.text((x0,y),c,font=font,fill=fill,anchor="l"+anchor[1]); x0+=w+sp*font.size
# sfondo: griglia di punti + vignettatura
BG=Image.new("RGB",(W,H),(31,42,68)); bd=ImageDraw.Draw(BG)
for y in range(20,H,54):
    for x in range(20,W,54): bd.ellipse([x-2,y-2,x+2,y+2],fill=(48,60,88))
vig=Image.new("L",(W,H),0); vd=ImageDraw.Draw(vig); vd.ellipse([-300,200,W+300,H-200],fill=255); vig=vig.filter(ImageFilter.GaussianBlur(260))
BG=Image.composite(BG,Image.new("RGB",(W,H),(18,25,42)),vig)
def fv(r,years):
    i=(1+r)**(1/12)-1; v=0
    for k in range(int(round(years*12))): v=v*(1+i)+200
    return v
def figure(d,x,y,s=1.0,mood="idle",t=0,arm=None):
    bob=0; head_dx=0; head_dy=0; slump=0
    if mood=="idle": bob=-14*pulse(t)
    if mood=="happy": bob=-46*pulse(t)
    if mood=="sad": head_dx=18; head_dy=34; slump=24
    y=y+bob
    # ombra ellittica tratteggiata
    for k in range(0,360,20): 
        a1=math.radians(k); a2=math.radians(k+10)
        d.line([x+110*s*math.cos(a1),y+48*s+20*s*math.sin(a1),x+110*s*math.cos(a2),y+48*s+20*s*math.sin(a2)],fill=G1,width=3)
    # corpo
    top=y-120*s+slump
    d.rounded_rectangle([x-62*s,top,x+62*s,y+40*s],radius=int(48*s),fill=WH)
    # braccia
    if mood=="happy":
        for sx in (-1,1):
            d.line([x+sx*50*s,top+30*s,x+sx*110*s,top-90*s],fill=WH,width=int(28*s)); d.ellipse([x+sx*110*s-16*s,top-106*s,x+sx*110*s+16*s,top-74*s],fill=WH)
    elif mood=="sad":
        for sx in (-1,1):
            d.line([x+sx*58*s,top+30*s,x+sx*72*s,top+120*s],fill=WH,width=int(26*s))
    elif arm is not None:
        ax=x+55*s; ay=top+35*s; ex=ax+150*s; ey=ay+arm*s
        d.line([ax,ay,ex,ey],fill=WH,width=int(28*s)); d.ellipse([ex-16*s,ey-16*s,ex+16*s,ey+16*s],fill=WH)
    # testa
    hx=x+head_dx*s; hy=top-58*s+head_dy*s
    d.ellipse([hx-48*s,hy-48*s,hx+48*s,hy+48*s],fill=WH)
    return top
def cloud(d,x,y,t):
    for dx,r in [(-50,38),(0,52),(55,40)]: d.ellipse([x+dx-r,y-r,x+dx+r,y+r],fill=G2)
    for k in range(6):
        ph=(t*1.6+k/6)%1; xx=x-70+k*28; yy=y+40+ph*140
        d.line([xx,yy,xx-6,yy+26],fill=G1,width=5)
def sparkle(d,x,y,t,s=1):
    for k in range(5):
        a=t*2+k*1.256; r=120+20*math.sin(t*5+k)
        px=x+r*math.cos(a); py=y-40+r*0.6*math.sin(a)
        L=14*s*(0.6+0.4*math.sin(t*9+k))
        d.line([px-L,py,px+L,py],fill=WH,width=4); d.line([px,py-L,px,py+L],fill=WH,width=4)
def monitor(d,x,y,w,h,title,value,big):
    d.rounded_rectangle([x-w/2,y-h/2,x+w/2,y+h/2],radius=18,outline=WH,width=6,fill=(24,33,54))
    d.rectangle([x-12,y+h/2,x+12,y+h/2+40],fill=G1); d.rectangle([x-50,y+h/2+40,x+50,y+h/2+48],fill=G1)
    spaced(d,(x,y-h/2+42),title,P("Medium",24),G1,0.18)
    d.text((x,y+18),value,font=P("Bold",big),fill=WH,anchor="mm")
def bank(d,x,y,s=1.0):
    d.polygon([(x-110*s,y-150*s),(x,y-215*s),(x+110*s,y-150*s)],fill=G1)
    for k in range(4): xx=x-80*s+k*53*s; d.rectangle([xx-12*s,y-140*s,xx+12*s,y-30*s],fill=G1)
    d.rectangle([x-120*s,y-30*s,x+120*s,y-10*s],fill=G1)
    spaced(d,(x,y+25*s),"BANCA",P("Bold",int(30*s)),G1,0.2)
def laptop(d,x,y):
    d.rounded_rectangle([x-90,y-120,x+90,y-10],radius=8,outline=WH,width=5); d.rectangle([x-115,y-10,x+115,y+5],fill=WH)
    spaced(d,(x,y-65),"ETF",P("Bold",40),WH,0.15)
def tag(d,x,y,t,strong=False):
    f=P("Bold",34); w=d.textlength(t,font=f)+60
    d.rounded_rectangle([x-w/2,y-34,x+w/2,y+34],radius=34,fill=GOLD if strong else None,outline=GOLD if strong else WH,width=4)
    d.text((x,y),t,font=f,fill=(31,42,68) if strong else WH,anchor="mm")
def coin(d,x,y,r=26):
    d.ellipse([x-r,y-r,x+r,y+r],outline=WH,width=5); d.text((x,y),"€",font=P("Bold",int(r*1.2)),fill=WH,anchor="mm")
GRID=[0.85*k for k in range(0,40)]
def pulse(t):
    past=[g for g in GRID if g<=t]
    return math.exp(-(t-past[-1])*9) if past else 0.0
MX,LX,FY=300,780,1080
# ---- numeri (ricalcolati qui, ipotesi dichiarate a schermo) ----
PREZZO=200000; RISP=25000; TAN=0.035; ANNI=30
def rata(C): i=TAN/12; n=ANNI*12; return C*i/(1-(1+i)**-n)
M_L=PREZZO*0.80; M_G=PREZZO*0.90
ANT_L=PREZZO-M_L; ANT_G=PREZZO-M_G
R_L=rata(M_L); R_G=rata(M_G); DR=R_G-R_L
INT_L=R_L*ANNI*12-M_L; INT_G=R_G*ANNI*12-M_G
assert round(ANT_L)==40000 and round(ANT_G)==20000 and ANT_G<=RISP<ANT_L
assert round(R_L)==718 and round(R_G)==808 and round(DR)==90
assert round(INT_G-INT_L)==12331
NAVY=(31,42,68)
def house(d,x,y,s=1.0,col=WH):
    d.polygon([(x-120*s,y-90*s),(x,y-200*s),(x+120*s,y-90*s)],fill=col)
    d.rectangle([x-95*s,y-90*s,x+95*s,y+40*s],fill=col)
    d.rectangle([x-25*s,y-30*s,x+25*s,y+40*s],fill=NAVY)
    d.rectangle([x+40*s,y-65*s,x+75*s,y-30*s],fill=NAVY)
def shield(d,x,y,s=1.0,p=1.0):
    s=s*max(0.01,p)
    pts=[(x-90*s,y-100*s),(x,y-130*s),(x+90*s,y-100*s),(x+80*s,y+10*s),(x,y+100*s),(x-80*s,y+10*s)]
    d.polygon(pts,fill=GOLD)
    d.line([(x-40*s,y),(x-10*s,y+35*s),(x+45*s,y-40*s)],fill=NAVY,width=int(max(2,16*s)))
def key(d,x,y,t):
    a=math.sin(t*6)*8
    d.ellipse([x-30,y-30+a,x+30,y+30+a],outline=GOLD,width=10)
    d.line([x+28,y+a,x+110,y+a],fill=GOLD,width=12); d.line([x+90,y+a,x+90,y+28+a],fill=GOLD,width=10); d.line([x+70,y+a,x+70,y+22+a],fill=GOLD,width=10)
GX,LX2,FY=300,780,1080
SC=[0,3.4,6.8,10.2,13.6,20.4,23.8,27.2]
CHECK=["Under 36, ISEE fino a 40.000 €","Mutuo al massimo 250.000 €","Domanda in banca, non a Consap","Consap risponde entro 20 giorni","Domande fino al 31/12/2027"]
def frame(t):
    im=BG.copy(); d=ImageDraw.Draw(im)
    if t<SC[1]:
        a=back(t/0.6)
        spaced(d,(W/2,300),"STESSA CASA",P("Medium",34),G1,0.25)
        d.text((W/2,400),"200.000 €",font=P("Bold",max(10,int(110*min(1,a)))),fill=WH,anchor="mm")
        house(d,W/2,720,1.1)
        figure(d,GX,FY+40,mood="idle",t=t); figure(d,LX2,FY+40,mood="idle",t=t+0.4)
        spaced(d,(GX,FY+170),"GIULIA",P("Bold",34),WH,0.2); spaced(d,(LX2,FY+170),"LUCA",P("Bold",34),WH,0.2)
        if t>1.7: tag(d,W/2,FY-300,"32 ANNI · 25.000 € DA PARTE")
        return im
    if t<SC[2]:
        tt=t-SC[1]
        bank(d,W/2,800,s=1.0)
        spaced(d,(W/2,300),"MUTUO NORMALE",P("Medium",34),G1,0.25)
        d.text((W/2,390),"FINO ALL'80%",font=P("Bold",84),fill=WH,anchor="mm")
        if tt>1.7: tag(d,W/2,495,"ANTICIPO: "+eur(ANT_L),True)
        figure(d,LX2,FY+60,mood="sad" if tt>1.7 else "idle",t=t)
        if tt>1.7: cloud(d,LX2,FY-250,t)
        figure(d,GX,FY+60,mood="idle",t=t+0.4)
        return im
    if t<SC[3]:
        tt=t-SC[2]
        spaced(d,(W/2,300),"GIULIA CHIEDE IN BANCA",P("Medium",34),G1,0.2)
        d.text((W/2,390),"FONDO PRIMA CASA",font=P("Bold",76),fill=WH,anchor="mm")
        bank(d,W/2,700,s=1.1)
        shield(d,W/2,520+260,1.1,back(tt/0.6) if tt>0.3 else 0.01)
        if tt>1.7: tag(d,W/2,960,"LO STATO GARANTISCE L'80%",True)
        figure(d,GX,FY+140,mood="idle",t=t,arm=-60)
        return im
    if t<SC[4]:
        tt=t-SC[3]
        spaced(d,(W/2,280),"ANTICIPO NECESSARIO",P("Medium",34),G1,0.2)
        monitor(d,GX,560,420,230,"GIULIA · MUTUO 90%",eur(ANT_G),66); monitor(d,LX2,560,420,230,"LUCA · MUTUO 80%",eur(ANT_L),66)
        figure(d,GX,FY+40,mood="happy",t=t); sparkle(d,GX,FY-110,t); key(d,GX+130,FY-330,t)
        figure(d,LX2,FY+40,mood="sad",t=t); cloud(d,LX2,FY-280,t)
        return im
    if t<SC[5]:
        tt=t-SC[4]
        spaced(d,(W/2,250),"COSA C'È DA SAPERE",P("Medium",36),G1,0.2)
        n=min(5,1+int(tt/1.36))
        for k in range(n):
            y=380+k*150; p=back((tt-k*1.36)/0.4)
            x0=110+(1-min(1,p))*-200
            d.ellipse([x0,y-30,x0+60,y+30],fill=GOLD); d.line([(x0+16,y),(x0+27,y+12),(x0+46,y-12)],fill=NAVY,width=8)
            d.text((x0+90,y),CHECK[k],font=P("Bold",46),fill=WH,anchor="lm")
        figure(d,W/2,FY+110,s=0.8,mood="idle",t=t)
        return im
    if t<SC[6]:
        tt=t-SC[5]
        spaced(d,(W/2,280),"ATTENZIONE",P("Medium",36),GOLD,0.3)
        d.text((W/2,380),"La garanzia protegge",font=P("Bold",66),fill=WH,anchor="mm")
        d.text((W/2,465),"la banca, non te.",font=P("Bold",66),fill=WH,anchor="mm")
        bank(d,LX2,800,s=1.0); shield(d,LX2,650,0.6,1)
        figure(d,GX,FY,mood="sad" if tt>1.7 else "idle",t=t)
        if tt>1.7: tag(d,GX+40,760,"LA BANCA PUÒ DIRE NO")
        return im
    if t<SC[7]:
        tt=t-SC[6]; p=ease(tt/1.6)
        spaced(d,(W/2,280),"PIÙ MUTUO = PIÙ RATA",P("Medium",34),G1,0.2)
        monitor(d,GX,540,420,230,"RATA GIULIA",eur(lerp(R_L,R_G,p)),66); monitor(d,LX2,540,420,230,"RATA CON 80%",eur(R_L),66)
        d.text((W/2,780),"+"+eur(DR*p)+" al mese",font=P("Bold",80),fill=GOLD,anchor="mm")
        d.text((W/2,870),"+"+eur((INT_G-INT_L)*p)+" di interessi in 30 anni",font=P("Medium",40),fill=G1,anchor="mm")
        figure(d,W/2,FY+80,s=0.85,mood="idle",t=t)
        return im
    tt=t-SC[7]; p=back(tt/0.5); sc=max(0.05,min(1.05,p))
    d.text((W/2,520),"Commenta ZEN",font=P("Bold",int(88*sc)),fill=WH,anchor="mm")
    d.text((W/2,630),"per il regalo",font=P("Bold",int(88*sc)),fill=GOLD,anchor="mm")
    d.rounded_rectangle([150,780,930,900],radius=60,outline=GOLD,width=5)
    d.text((W/2,840),"Salva e segui @zeni_thdigital",font=P("Medium",42),fill=WH,anchor="mm")
    figure(d,W/2,FY+120,s=0.9,mood="happy",t=t)
    return im
SUBS=[(0,3.4,"Giulia e Luca, 32 anni. Stessa casa, stessi risparmi."),
(3.4,6.8,"Di solito la banca presta fino all'80%: servono 40.000 € di anticipo."),
(6.8,10.2,"Una sola differenza: Giulia chiede la garanzia del Fondo prima casa Consap."),
(10.2,13.6,"Mutuo al 90%: a Giulia bastano 20.000 €. Luca deve aspettare."),
(13.6,20.4,"Le regole in breve: le trovi tutte nel regalo."),
(20.4,23.8,"Se non paghi, il Fondo paga la banca e poi chiede i soldi a te."),
(23.8,27.2,"E un mutuo più grande costa di più: fai sempre il conto della rata.")]
def subs(d,t):
    for a,b,txt in SUBS:
        if a<=t<b:
            f=P("Bold",48); words=txt.replace(" €","\u00a0€").split(" "); lines=[];c=""
            for w in words:
                x=(c+" "+w).strip()
                if d.textlength(x,font=f)<=900: c=x
                else: lines.append(c); c=w
            lines.append(c)
            y=1400
            for l in lines:
                tw=d.textlength(l,font=f); d.rounded_rectangle([W/2-tw/2-24,y-38,W/2+tw/2+24,y+38],radius=18,fill=(245,241,232))
                d.text((W/2,y),l,font=f,fill=NAVY,anchor="mm"); y+=84
def post(im,t):
    glow=im.filter(ImageFilter.GaussianBlur(14))
    out=ImageChops.add(im,ImageChops.multiply(glow,Image.new("RGB",(W,H),(90,80,60))))
    d=ImageDraw.Draw(out); subs(d,t)
    d.text((W/2,1640),"Esempio ipotetico: TAN 3,5% fisso, 30 anni. Regole Consap aggiornate al 23/10/2026.",font=P("Regular",25),fill=(150,160,180),anchor="mm")
    d.text((W/2,1675),"La banca valuta sempre la richiesta. Non è consulenza finanziaria.",font=P("Regular",25),fill=(150,160,180),anchor="mm")
    if pulse(t)>0.6: out=Image.blend(out,Image.new("RGB",(W,H),GOLD),0.05*pulse(t))
    for c in SC[1:]:
        if 0<=t-c<0.12: out=Image.blend(out,Image.new("RGB",(W,H),GOLD),0.25*(1-(t-c)/0.12))
    return out
if __name__=="__main__":
    out=sys.argv[1]
    if out=="--snap":
        for ts in [1.0,5.5,9.0,12.0,19.5,22.5,26.0,29.0]: post(frame(ts),ts).resize((540,960)).save(f"{sys.argv[2]}/snap_{ts}.png")
        sys.exit()
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-shortest","-c:v","libx264","-vf","setsar=1","-c:a","aac","-b:a","128k","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","-movflags","+faststart",out],stdin=subprocess.PIPE)
    for k in range(int(DUR*FPS)):
        t=k/FPS; p.stdin.write(post(frame(t),t).tobytes())
    p.stdin.close(); p.wait()
