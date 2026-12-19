import io
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.lib.utils import ImageReader
from matplotlib.mathtext import math_to_image
for n,f in [('s','DejaVuSans'),('b','DejaVuSans-Bold'),('r','DejaVuSerif')]:
 pdfmetrics.registerFont(TTFont(n,'/usr/share/fonts/truetype/dejavu/'+f+'.ttf'))
from reportlab.lib.colors import HexColor as col
c=Canvas('GPS.pdf',pagesize=(595,842));c.setTitle('Гипотеза прерывистой струны. Равновесный дефицит активности и гравитация')
navy='#132F43';teal='#006C6E';gray='#496274';amber='#AA491D'
def line(x,y,t,size=10,font='s',color=navy):
 c.setFillColor(col(color));c.setFont(font,size);c.drawString(x,y,t)
 assert pdfmetrics.stringWidth(t,font,size)<597-x,t
def para(t,style='r',size=11.1,lead=16.2,color=navy,gap=8):
 global y
 p=Paragraph(t,ParagraphStyle('p',fontName=style,fontSize=size,leading=lead,textColor=col(color),splitLongWords=0))
 w,h=p.wrap(489,800);y-=h;p.drawOn(c,53,y);y-=gap
def eq(t):
 global y
 buf=io.BytesIO();math_to_image('$'+t+'$',buf,format='png',dpi=300,color=navy);buf.seek(0);im=ImageReader(buf);w,h=im.getSize();k=min(.323,460/w);h*=k;w*=k;y-=h+5
 c.drawImage(im,297-w/2,y,w,h);y-=13
def pg(t,sub,num):
 global y
 line(53,798,'ГПС   /   ТЕОРЕТИЧЕСКАЯ ФИЗИКА',9,'b',teal);line(410,798,'ПРЕПРИНТ    19.12.2026',9,'s',gray)
 c.setStrokeColor(col(teal));c.line(53,786,542,786);line(53,36,'Гипотеза прерывистой струны     /     Рабочая версия 1.1',8.5,'s',gray);line(496,36,'%02d / 12'%num,9,'b',teal)
 y=762;para(sub,'b',9.4,14,amber,7);para(t,'b',20,25,navy,16)
for j,part in enumerate(open('article.txt').read().strip().split('%%%')):
 rows=part.strip().splitlines();pg(*rows[0].split('|'),j+1)
 for row in rows[1:]:
  if not row:continue
  t=row[1:]
  if row[0]=='#': y-=4;para(t,'b',12.5,17,teal,5)
  elif row[0]=='$':eq(t)
  elif row[0]=='!':para(t,'s',10.8,15.7,teal,10)
  elif row[0]=='@':para(t,'s',9.4,13.2,gray,8)
  elif row[0]=='*':
   link,tt=t.split('|');para('<link color="#006C6E" href="'+link+'">'+tt+'</link>','s',10.2,14,gray,9)
  elif row[0]=='&':
   y-=178;c.drawImage('grid.png',53,y,489,178);y-=8
  elif row[0]=='|':
   y-=22;c.setFillColor(col('#EDF4F4'));c.rect(53,y,489,21,fill=1,stroke=0)
   for x,s in zip([63,139,236,343,457],t.split('|')):line(x,y+7,s,9,'s')
  else:para(row)
 print(j+1,y);c.showPage()
c.save()
