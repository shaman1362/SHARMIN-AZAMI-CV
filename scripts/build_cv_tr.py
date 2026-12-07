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

ROOT=Path(__file__).resolve().parent.parent/'tr'
ROOT.mkdir(parents=True,exist_ok=True)
# Use embedded, complete sans-serif faces for reliable viewing and printing.
from reportlab.pdfbase import _fontdata
pdfmetrics.registerFont(TTFont('CV','/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'))
pdfmetrics.registerFont(TTFont('CVBold','/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'))
pdfmetrics.registerFont(TTFont('CVItalic','/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf'))
pdfmetrics.registerFontFamily('CV',normal='CV',bold='CVBold',italic='CVItalic',boldItalic='CVBold')
W,H=595.276,841.89
INK=HexColor('#252c2e'); MUTED=HexColor('#525c60'); ACCENT=HexColor('#8a5d46')
BG=HexColor('#f1f0ed'); RULE=HexColor('#d4d7d5')
PORT='https://shaman1362.github.io/Sharmin-azami/'
PDF=ROOT/'Sharmin-Azami-CV-TR.pdf'
c=canvas.Canvas(str(PDF),pagesize=(W,H))
c.setTitle('SHARMIN AZAMI — ÖZGEÇMİŞ');c.setAuthor('Sharmin Azami')
c.setSubject('Mimarlık ve iç mekân tasarımı özgeçmişi')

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
text(32,689,'Mimar ve İç Mekân',9.8,color=MUTED)
text(32,675,'Tasarımcısı',9.8,color=MUTED)

text(222,780,'İLETİŞİM',9,'CVBold',ACCENT)
text(222,756,'Bursa, Türkiye',10.2)
text(222,736,'+90 534 823 62 83',10.2)
c.linkURL('tel:+905348236283',(222,732,350,746),relative=0,thickness=0)
text(222,716,'sharminazami@gmail.com',10.2)
c.linkURL('mailto:sharminazami@gmail.com',(222,712,390,726),relative=0,thickness=0)
c.setStrokeColor(RULE);c.line(222,688,561,688)

y=heading('PROFİL',32,638,134)
y=para('Proje geliştirme, cephe tasarımı ve uygulama alanlarında çalışan mimar ve iç mekân tasarımcısı. Estetik ve işlevselliği birleştiren modern çözümlere odaklanır.',32,y,134,9.7,14)
y=heading('TASARIM YAZILIMLARI',32,y-33,134)
skills=[('AutoCAD',4),('Revit',4),('3ds Max',4),('V-Ray',4),('Corona',4),('D5',4),('Photoshop',3),('Lumion',3),('Unreal Engine',3),('MS Office',3)]
for label,level in skills:
    text(32,y,label,9.4)
    for i in range(4):
        c.setFillColor(INK if i<level else HexColor('#d0d2ce'))
        c.rect(141+i*6.3,y+1,4.5,4.5,stroke=0,fill=1)
    y-=19
y=heading('YAPAY ZEKÂ ARAÇLARI',32,y-19,134)
for label,level in [('Midjourney',3),('Veras (EvolveLAB)',3),('Stable Diffusion',2),('ChatGPT / Claude',3)]:
    text(32,y,label,8.7)
    for i in range(4):
        c.setFillColor(INK if i<level else HexColor('#d0d2ce'))
        c.rect(141+i*6.3,y+1,4.5,4.5,stroke=0,fill=1)
    y-=18
y=heading('İLGİ ALANLARI',32,y-18,134)
para('Mimarlık ve seyahat<br/>Sinema ve tasarım trendleri',32,y,134,9.3,14)

y=heading('İŞ DENEYİMİ',222,652,339)
y=role('Mimar','RIZVANOGLU Architecture Group / Haz 2023 – Ara 2026',[
 'AutoCAD ve Revit ile mimari çizimlerin hazırlanması ve revizyonu',
 'Proje dokümanlarının ve teknik raporların hazırlanması',
 'Revit ve 3ds Max ile modelleme ve görselleştirme',
 '3D modelleme ve fotogerçekçi görselleştirme'],y)
y=role('Serbest Tasarımcı','İç Mekân ve Cephe Tasarımı / Ara 2019 – Haz 2023',[
 'Konseptten teslim aşamasına kadar mimari proje geliştirme',
 'Dış cephe tasarımı ve uygulaması',
 '3D modelleme ve fotogerçekçi görselleştirme',
 'Konseptten anahtar teslimine kadar tüm proje sürecinin yönetimi'],y)
y=role('Serbest Tasarımcı','İç Mekân ve Cephe Tasarımı / Şub – Ara 2019',[
 'AutoCAD ve Revit ile çizim üretimi',
 '3ds Max ile modelleme ve görselleştirme',
 'Mimari modelleme ve uygulama çizimlerinin hazırlanması'],y)
y=heading('EĞİTİM',222,y+1,339)
text(222,y,'Mimarlık Lisansı',11.7,'CVBold')
text(222,y-18,'Soore Üniversitesi / 2012 – 2016',9.6,'CVItalic',MUTED)
y=para('Mimari tasarım, teknik çizim, taşıyıcı sistemler ve proje geliştirme.',222,y-30,339,9.7,13.6)

card_y=53;card_h=96
assert y>card_y+card_h+12,(y,'content overlaps portfolio')
c.setFillColor(BG);c.roundRect(222,card_y,339,card_h,5,stroke=0,fill=1)
text(237,card_y+74,'PORTFOLYO',9,'CVBold',ACCENT)
text(237,card_y+53,'Seçili tasarım çalışmalarını inceleyin',11,'CVBold')
text(237,card_y+33,'Portfolyoyu çevrimiçi görüntüleyin',9.8,color=ACCENT)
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
for target in ['RIZVANOGLU','Haz 2023','Ara 2026','Ara 2019','Soore Üniversitesi','D5']:assert target in txt,target
assert doc[0].get_text(clip=fitz.Rect(25,300,175,600)).splitlines().count('Revit')==1
assert 'Ibkar' not in txt and 'Molecules' not in txt and 'of Iran' not in txt
print(PDF)
print('Education ends at',y)
