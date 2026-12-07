from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, Color, white
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.graphics import renderPDF
import fitz

ROOT=Path(__file__).resolve().parent.parent
ROOT.mkdir(exist_ok=True)
# Use embedded, complete sans-serif faces for reliable viewing and printing.
from reportlab.pdfbase import _fontdata
pdfmetrics.registerFont(pdfmetrics.Font('CV','Helvetica','WinAnsiEncoding'))
pdfmetrics.registerFont(pdfmetrics.Font('CVBold','Helvetica-Bold','WinAnsiEncoding'))
pdfmetrics.registerFont(pdfmetrics.Font('CVItalic','Helvetica-Oblique','WinAnsiEncoding'))
pdfmetrics.registerFontFamily('CV',normal='CV',bold='CVBold',italic='CVItalic',boldItalic='CVBold')
W,H=595.276,841.89
INK=HexColor('#252c2e'); MUTED=HexColor('#525c60'); ACCENT=HexColor('#8a5d46')
BG=HexColor('#f1f0ed'); RULE=HexColor('#d4d7d5')
PORT='https://shaman1362.github.io/Sharmin-azami/'
PDF=ROOT/'Sharmin-Azami-CV.pdf'
c=canvas.Canvas(str(PDF),pagesize=(W,H))
c.setTitle('SHARMIN AZAMI CV');c.setAuthor('Sharmin Azami')
c.setSubject('Interior and architectural design curriculum vitae')

def text(x,y,s,size=10,font='CV',color=INK):
    c.setFillColor(color);c.setFont(font,size);c.drawString(x,y,s)
def para(s,x,y,width,size=10,leading=14,color=MUTED):
    st=ParagraphStyle('body',fontName='CV',fontSize=size,leading=leading,textColor=color)
    p=Paragraph(s,st);_,h=p.wrap(width,800);p.drawOn(c,x,y-h);return y-h
def heading(s,x,y,width):
    text(x,y,s,9,'CVBold',ACCENT)
    c.setStrokeColor(RULE);c.setLineWidth(.55);c.line(x,y-10,x+width,y-10)
    return y-28
def bullets(items,x,y,width):
    for s in items:
        text(x,y-9,'\u2022',10,color=ACCENT)
        y=para(escape(s),x+11,y,width-11,9.7,13.6)-5
    return y
def role(title,sub,items,y):
    text(222,y,title,11.7,'CVBold')
    text(222,y-18,sub,9.2,'CVItalic',MUTED)
    return bullets(items,222,y-29,339)-22

c.setFillColor(white);c.rect(0,0,W,H,fill=1,stroke=0)
c.setFillColor(BG);c.rect(0,0,198,H,fill=1,stroke=0)
c.setFillColor(ACCENT);c.rect(32,789,34,3,fill=1,stroke=0)
text(32,746,'SHARMIN',27,'CVBold')
text(32,713,'AZAMI',27,'CVBold')
text(32,689,'Interior & Architectural',9.8,color=MUTED)
text(32,675,'Designer',9.8,color=MUTED)

text(222,780,'CONTACT',9,'CVBold',ACCENT)
text(222,756,'Bursa, Turkey',10.2)
text(222,736,'+90 534 823 62 83',10.2)
c.linkURL('tel:+905348236283',(222,732,350,746),relative=0,thickness=0)
text(222,716,'sharminazami@gmail.com',10.2)
c.linkURL('mailto:sharminazami@gmail.com',(222,712,390,726),relative=0,thickness=0)
c.setStrokeColor(RULE);c.line(222,688,561,688)

y=heading('PROFILE',32,638,134)
y=para('Architectural and interior designer working across project development, facade design and implementation. Focused on modern solutions that unite aesthetics and functionality.',32,y,134,9.7,14)
y=heading('DESIGN SOFTWARE',32,y-33,134)
skills=[('AutoCAD',4),('Revit',4),('3ds Max',4),('V-Ray',4),('Corona',4),('D5',4),('Photoshop',3),('Lumion',3),('Unreal Engine',3),('MS Office',3)]
for label,level in skills:
    text(32,y,label,9.4)
    for i in range(4):
        c.setFillColor(INK if i<level else HexColor('#d0d2ce'))
        c.rect(141+i*6.3,y+1,4.5,4.5,stroke=0,fill=1)
    y-=19
y=heading('AI TOOLS',32,y-19,134)
for label,level in [('Midjourney',3),('Veras (EvolveLAB)',3),('Stable Diffusion',2),('ChatGPT / Claude',3)]:
    text(32,y,label,8.7)
    for i in range(4):
        c.setFillColor(INK if i<level else HexColor('#d0d2ce'))
        c.rect(141+i*6.3,y+1,4.5,4.5,stroke=0,fill=1)
    y-=18
y=heading('INTERESTS',32,y-18,134)
para('Architecture & travel<br/>Cinema & design trends',32,y,134,9.3,14)

y=heading('EXPERIENCE',222,652,339)
y=role('Architect','RIZVANOGLU Architecture Group / Jun 2023 – Dec 2026',[
 'Created and modified drawings in AutoCAD and Revit',
 'Compiled project documents and technical reports',
 'Graphic renderings and models using Revit and 3ds Max',
 '3D modelling and photorealistic rendering'],y)
y=role('Freelance Designer','Interior & Facade Design / Dec 2025 – Present',[
 'Architectural project development from concept to delivery',
 'Exterior facade design and implementation',
 '3D modelling and photorealistic rendering',
 'Full project management, from concept to key handover'],y)
y=role('Freelance Designer','Interior & Facade Design / Feb – Dec 2019',[
 'AutoCAD and Revit drawing production',
 'Graphic renderings and models using 3ds Max',
 'Architectural modelling and shop drawing production'],y)
y=heading('EDUCATION',222,y+1,339)
text(222,y,'Bachelor of Architecture',11.7,'CVBold')
text(222,y-18,'Soore University / 2012 – 2016',9.6,'CVItalic',MUTED)
y=para('Architectural design, technical drawing, structural systems and project development.',222,y-30,339,9.7,13.6)

card_y=53;card_h=96
assert y>card_y+card_h+12,(y,'content overlaps portfolio')
c.setFillColor(BG);c.roundRect(222,card_y,339,card_h,5,stroke=0,fill=1)
text(237,card_y+74,'PORTFOLIO',9,'CVBold',ACCENT)
text(237,card_y+53,'Explore selected design work',11,'CVBold')
text(237,card_y+33,'View portfolio online',9.8,color=ACCENT)
text(237,card_y+16,'shaman1362.github.io/Sharmin-azami',8.1,color=MUTED)
c.linkURL(PORT,(234,card_y+12,468,card_y+66),relative=0,thickness=0)
qr=QrCodeWidget(PORT,barLevel='M');bx0,by0,bx1,by1=qr.getBounds();s=74
dr=Drawing(s,s,transform=[s/(bx1-bx0),0,0,s/(by1-by0),0,0]);dr.add(qr)
renderPDF.draw(dr,c,479,card_y+11)
c.linkURL(PORT,(479,card_y+11,553,card_y+85),relative=0,thickness=0)
c.showPage();c.save()
doc=fitz.open(PDF);doc[0].get_pixmap(matrix=fitz.Matrix(1.5,1.5)).save(ROOT/'preview.png')
assert len(doc)==1
txt=doc[0].get_text()
for target in ['RIZVANOGLU','Jun 2023','Dec 2026','Dec 2025','Soore University','D5']:assert target in txt,target
assert doc[0].get_text(clip=fitz.Rect(25,300,175,600)).splitlines().count('Revit')==1
assert 'Ibkar' not in txt and 'Molecules' not in txt and 'of Iran' not in txt
print(PDF)
print('Education ends at',y)

html='''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="Sharmin Azami — Interior & Architectural Designer in Bursa, Turkey. View and download the CV, and explore selected design work.">
<meta name="theme-color" content="#f1f0ed"><title>SHARMIN AZAMI CV</title>
<style>*{box-sizing:border-box}body{margin:0;background:#eeefec;color:#252c2e;font-family:Arial,Helvetica,sans-serif}header{max-width:1050px;margin:auto;padding:32px 24px 23px;display:flex;align-items:center;justify-content:space-between;gap:20px}.eyebrow{font-size:11px;letter-spacing:.18em;font-weight:700;color:#8a5d46}h1{font-size:25px;margin:7px 0}header p{margin:0;color:#525c60;font-size:14px}nav{display:flex;gap:10px;flex-wrap:wrap}a{color:inherit;text-decoration:none}.button{padding:12px 17px;border:1px solid #cbd0cb;border-radius:5px;font-size:13px;font-weight:700}.primary{background:#252c2e;color:white;border-color:#252c2e}main{max-width:920px;margin:0 auto;padding:0 24px 40px}.sheet{display:block;width:100%;height:auto;box-shadow:0 12px 45px #252c2e16;background:white}footer{text-align:center;font-size:12px;padding:0 24px 30px;color:#525c60}footer a{text-decoration:underline;text-underline-offset:3px}@media(max-width:650px){header{align-items:flex-start;flex-direction:column;padding:24px 16px}main{padding:0 10px 28px}nav{width:100%}.button{flex:1;text-align:center}h1{font-size:23px}}@media print{header,footer{display:none}body{background:white}main{padding:0;max-width:none}.sheet{box-shadow:none;width:100%}@page{size:A4;margin:0}}</style></head>
<body><header><div><div class="eyebrow">CURRICULUM VITAE</div><h1>SHARMIN AZAMI</h1><p>Interior & Architectural Designer</p></div><nav aria-label="CV actions"><a class="button" href="https://shaman1362.github.io/Sharmin-azami/" target="_blank" rel="noopener noreferrer">View portfolio ↗</a><a class="button primary" href="Sharmin-Azami-CV.pdf" download>Download CV · PDF</a></nav></header>
<main><a href="Sharmin-Azami-CV.pdf" aria-label="Open Sharmin Azami's CV as a PDF"><img class="sheet" src="preview.png" alt="Sharmin Azami CV: Interior and Architectural Designer in Bursa, Turkey. Experience at RIZVANOGLU Architecture Group and freelance interior and facade design. Bachelor of Architecture, Soore University."></a></main>
<footer>Bursa, Turkey · <a href="mailto:sharminazami@gmail.com">sharminazami@gmail.com</a> · <a href="tel:+905348236283">+90 534 823 62 83</a></footer></body></html>'''
(ROOT/'index.html').write_text(html)
(ROOT/'.nojekyll').write_text('')
(ROOT/'README.md').write_text('''# SHARMIN AZAMI CV

A public, printable curriculum vitae for Sharmin Azami, Interior & Architectural Designer.

- [Download the CV](Sharmin-Azami-CV.pdf)
- [View the portfolio](https://shaman1362.github.io/Sharmin-azami/)

## Files

- `index.html`: responsive public CV page, with a PDF download.
- `Sharmin-Azami-CV.pdf`: one-page A4 CV with clickable contact and portfolio links, and a portfolio QR code.
- `preview.png`: full-page CV preview.
- `.nojekyll`: serves the project as a plain static site on GitHub Pages.

## Publishing

In repository Settings → Pages, deploy from the `main` branch and `/ (root)` folder.

All rights reserved. Personal CV and portfolio content belong to Sharmin Azami.
''')
