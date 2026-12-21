# Genera un PDF "regalo" in stile Zenith da un file di testo semplice:
# riga 1 titolo, riga 2 sottotitolo, poi blocchi separati da riga vuota; "## " = intestazione, "- " = punto elenco.
import sys, re
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
F="/usr/share/fonts/truetype/google-fonts/"
pdfmetrics.registerFont(TTFont("B",F+"Poppins-Bold.ttf")); pdfmetrics.registerFont(TTFont("R",F+"Poppins-Regular.ttf")); pdfmetrics.registerFont(TTFont("M",F+"Poppins-Medium.ttf"))
NAVY=(31/255,42/255,68/255); CREAM=(245/255,241/255,232/255); GOLD=(201/255,164/255,76/255); SAGE=(143/255,169/255,152/255)
src,out=sys.argv[1],sys.argv[2]; L=open(src,encoding="utf-8").read().split("\n")
W,H=A4; c=canvas.Canvas(out,pagesize=A4); M=56
def page_bg():
    c.setFillColorRGB(*CREAM); c.rect(0,0,W,H,fill=1,stroke=0); c.setFillColorRGB(*GOLD); c.rect(0,H-10,W,10,fill=1,stroke=0)
    c.setFillColorRGB(*NAVY); c.setFont("M",9); c.drawString(M,30,"Budget Zen · @zeni_thdigital · Materiale didattico, non è consulenza finanziaria.")
page_bg()
c.setFillColorRGB(*NAVY); c.rect(0,H-210,W,200,fill=1,stroke=0)
c.setFillColorRGB(*GOLD); c.setFont("M",11); c.drawString(M,H-70,"REGALO PER TE")
c.setFillColorRGB(*CREAM); c.setFont("B",26)
y=H-110
for l in simpleSplit(L[0],"B",26,W-2*M): c.drawString(M,y,l); y-=32
c.setFont("R",12); c.setFillColorRGB(0.8,0.83,0.88)
for l in simpleSplit(L[1],"R",12,W-2*M): c.drawString(M,y-4,l); y-=16
y=H-250; prev=None
for raw in L[2:]:
    if not raw.strip(): y-=8; prev=None; continue
    if y<80: c.showPage(); page_bg(); y=H-70
    if raw.startswith("## "):
        prev=None; k=L.index(raw,2)+1; nr=0
        while k<len(L) and L[k].startswith("|"): nr+=1; k+=1
        if y<140 or y-36-24*nr<52: c.showPage(); page_bg(); y=H-70  # titolo e tabella insieme  # niente titoli orfani a fondo pagina (proposta Redattore 29/11, approvata dallo Stratega)
        y-=10; c.setFillColorRGB(*GOLD); c.rect(M,y-4,4,20,fill=1,stroke=0); c.setFillColorRGB(*NAVY); c.setFont("B",15); c.drawString(M+14,y,raw[3:]); y-=26; continue
    if raw.startswith("|"):  # tabella da compilare: "| a | b | c |"; la prima riga di ogni tabella e' l'intestazione (Regista 21/12)
        cells=[x.strip() for x in raw.strip().strip("|").split("|")]; n=len(cells); rh=24
        fr=[0.5]+[0.5/(n-1)]*(n-1) if n>1 else [1.0]; xs=[M+(W-2*M)*sum(fr[:i]) for i in range(n)]  # prima colonna larga
        head=not (prev or "").startswith("|")
        if head:  # la tabella non si spezza tra due pagine
            k=L.index(raw,2); nr=0
            while k<len(L) and L[k].startswith("|"): nr+=1; k+=1
            if y-rh*nr<52: c.showPage(); page_bg(); y=H-70
        elif y-rh<52: c.showPage(); page_bg(); y=H-70
        if head: c.setFillColorRGB(*NAVY); c.rect(M,y-rh+16,W-2*M,rh,fill=1,stroke=0)
        c.setStrokeColorRGB(*SAGE); c.setLineWidth(0.8); c.rect(M,y-rh+16,W-2*M,rh,fill=0,stroke=1)
        for i,txt in enumerate(cells):
            if i: c.line(xs[i],y-rh+16,xs[i],y+16)
            c.setFillColorRGB(*(CREAM if head else NAVY)); c.setFont("B" if head else "R",10.5); c.drawString(xs[i]+8,y-1,txt)
        y-=rh; prev=raw; continue
    prev=raw
    bullet=raw.startswith("- "); t=raw[2:] if bullet else raw
    m=re.search(r"https?://\S+",t)
    if m:  # riga con link (es. "Video: https://..."): testo + link cliccabile spezzato a misura (REGOLE_ZENITH, Formazione nei Reel, 15/12/2026)
        url=m.group(0).rstrip(".,;)"); pre=t[:m.start()].strip(); x0=M+(18 if bullet else 0); wmax=W-M-x0
        if bullet: c.setFillColorRGB(*GOLD); c.circle(M+4,y+4,2.6,fill=1,stroke=0)
        if pre:
            c.setFillColorRGB(*NAVY); c.setFont("M",11.5)
            for l in simpleSplit(pre,"M",11.5,wmax): c.drawString(x0,y,l); y-=15
        c.setFont("R",8.5); c.setFillColorRGB(0.12,0.33,0.62); chunk=""
        chunks=[]
        for ch in url:
            if pdfmetrics.stringWidth(chunk+ch,"R",8.5)>wmax: chunks.append(chunk); chunk=""
            chunk+=ch
        chunks.append(chunk)
        for ck in chunks:
            if y<60: c.showPage(); page_bg(); y=H-70; c.setFont("R",8.5); c.setFillColorRGB(0.12,0.33,0.62)
            c.drawString(x0,y,ck); c.linkURL(url,(x0,y-3,x0+pdfmetrics.stringWidth(ck,"R",8.5),y+10),relative=0); y-=12
        y-=4; continue
    c.setFillColorRGB(*NAVY); c.setFont("R",11.5)
    lines=simpleSplit(t,"R",11.5,W-2*M-(18 if bullet else 0))
    if y-16.5*(len(lines)-1)<52: c.showPage(); page_bg(); y=H-70; c.setFillColorRGB(*NAVY); c.setFont("R",11.5)  # niente righe sopra il piè di pagina (Regista 20/12)
    for i,l in enumerate(lines):
        if bullet and i==0: c.setFillColorRGB(*GOLD); c.circle(M+4,y+4,2.6,fill=1,stroke=0); c.setFillColorRGB(*NAVY)
        c.drawString(M+(18 if bullet else 0),y,l); y-=16.5
c.save()
