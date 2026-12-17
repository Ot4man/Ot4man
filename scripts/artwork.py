"""Raster artwork generator. Requires Pillow only; not used by telemetry workflow."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math, os
from design import AS, BG, INK, SKY, LIME, LAV, PEACH, PINK, PAPER, LINK, MUT, GREEN
FONT_DIR=Path(os.getenv('O4_FONT_DIR','/usr/share/fonts/opentype/inter'))
def font(size,weight='Regular'):
 try: return ImageFont.truetype(str(FONT_DIR/f'Inter-{weight}.otf'),size)
 except OSError: return ImageFont.truetype('DejaVuSans-Bold.ttf' if weight!='Regular' else 'DejaVuSans.ttf',size)
def mono(size): return ImageFont.truetype('DejaVuSansMono.ttf',size)
def text(d,xy,s,size,fill=INK,weight='Regular',m=False,anchor=None): d.text(xy,s,fill=fill,font=mono(size) if m else font(size,weight),anchor=anchor)
def panel(d,xy,fill=PAPER,shadow=4):
 x,y,x2,y2=xy;d.rectangle((x+shadow,y+shadow,x2+shadow,y2+shadow),fill=INK);d.rectangle(xy,fill=fill,outline=INK,width=2)
def poly(d,pts,fill,outline=INK,width=2):d.polygon(pts,fill=fill);d.line(pts+[pts[0]],fill=outline,width=width,joint='curve')
def hero():
 frames=[]
 for i in range(40):
  im=Image.new('RGB',(1080,430),BG);d=ImageDraw.Draw(im);d.rectangle((1,1,1078,428),outline=INK,width=2)
  text(d,(28,23),'O4 / DIGITAL ENGINEERING STUDIO',16,m=True);text(d,(1052,23),'VOL. 04 / MOROCCO',15,m=True,anchor='ra');d.line((28,55,1052,55),fill=INK,width=2)
  text(d,(28,82),"HELLO, WORLD. I'M",19,LINK,m=True)
  text(d,(24,111),'OTMAN',84,INK,'Black');text(d,(24,190),'MELLOUKI.',84,INK,'Black')
  panel(d,(29,298,592,337),LIME,4);text(d,(42,305),'BUILD. SECURE. AUTOMATE.',22,INK,m=True)
  text(d,(30,359),'Software engineering × automation × intelligence',21,INK)
  text(d,(30,397),'01 / ENGINEER     02 / AUTOMATE     03 / INTELLIGENCE',13,MUT,m=True)
  # Rotating isometric cube with a fixed editorial grid and a moving orbital dot.
  cx,cy=838,218; a=0.62+2*math.pi*i/40
  panel(d,(679,79,1049,388),PAPER,5)
  for x in range(699,1049,25):d.line((x,100,x,365),fill='#e9e6e1')
  for y in range(100,366,25):d.line((699,y,1028,y),fill='#e9e6e1')
  text(d,(696,92),'FIG. 01 / SYSTEM CORE',12,LINK,m=True)
  verts=[]
  for x,y,z in [(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]:
   X=x*math.cos(a)-y*math.sin(a);Y=x*math.sin(a)+y*math.cos(a)
   verts.append((cx+X*70,cy+Y*35-z*62,Y))
  faces=[([0,1,2,3],PEACH),([4,5,6,7],LIME),([0,1,5,4],SKY),([1,2,6,5],LAV),([2,3,7,6],SKY),([3,0,4,7],LAV)]
  # Orthographic camera is above cube, looking from positive Y; bottom is hidden.
  faces=[f for f in faces if f[0]!=[0,1,2,3]]
  for indices,color in sorted(faces,key=lambda f:sum(verts[j][2] for j in f[0])/4 + (0.8 if f[0]==[4,5,6,7] else 0)):
   poly(d,[(round(verts[j][0]),round(verts[j][1])) for j in indices],color)
  # Top face last, to preserve the outline in all rotations.
  poly(d,[(round(verts[j][0]),round(verts[j][1])) for j in [4,5,6,7]],LIME)
  d.ellipse((cx+math.cos(a)*143-7,cy+math.sin(a)*83-7,cx+math.cos(a)*143+7,cy+math.sin(a)*83+7),fill=LINK,outline=INK,width=1)
  text(d,(696,365),'O4 / GEOMETRY IN MOTION',12,INK,m=True)
  frames.append(im)
 frames[0].save(AS/'identity.gif',save_all=True,append_images=frames[1:],duration=85,loop=0,disposal=2,optimize=True)

def project(name,title,category,tech,col,index,kind):
 im=Image.new('RGB',(530,212),BG);d=ImageDraw.Draw(im)
 panel(d,(2,2,522,204),PAPER,5);d.rectangle((3,3,521,34),fill=col);d.line((3,34,521,34),fill=INK,width=2)
 text(d,(13,10),f'{index:02} / {category.upper()}',13,INK,m=True);text(d,(510,10),'O4',13,INK,m=True,anchor='ra')
 text(d,(14,54),title,34 if len(title)<14 else 28,INK,'Black');text(d,(15,105),tech[0],16,INK,'Medium');text(d,(15,129),tech[1],15,MUT)
 d.line((15,159,515,159),fill=INK,width=1);text(d,(15,173),'PROJECT / '+name.upper(),13,LINK,m=True);text(d,(510,173),'↗',19,INK,'Bold',anchor='ra')
 # Individual geometry in matching color: six distinct technical metaphors.
 x,y=425,98
 if kind=='shield':
  poly(d,[(x-41,y-37),(x+41,y-37),(x+36,y+11),(x,y+49),(x-36,y+11)],col);d.line([(x-19,y),(x-5,y+16),(x+23,y-15)],fill=INK,width=5,joint='curve')
 elif kind=='ai':
  for k in range(6):
   a=k*math.pi/3; q=(x+int(42*math.cos(a)),y+int(42*math.sin(a)));d.line((x,y,*q),fill=INK,width=2);d.ellipse((q[0]-10,q[1]-10,q[0]+10,q[1]+10),fill=col,outline=INK,width=2)
  d.ellipse((x-20,y-20,x+20,y+20),fill=LIME,outline=INK,width=2);text(d,(x,y),'AI',17,INK,'Bold',anchor='mm')
 elif kind=='enterprise':
  for k in range(3):
   yy=y+25-k*30;poly(d,[(x-43,yy),(x,yy-21),(x+43,yy),(x,yy+21)],col if k!=1 else SKY)
 elif kind=='route':
  pts=[(x-52,y+33),(x-22,y+33),(x-22,y-15),(x+20,y-15),(x+20,y+19),(x+49,y+19),(x+49,y-39)];d.line(pts,fill=INK,width=4,joint='curve')
  for p in [pts[0],pts[2],pts[-1]]:d.ellipse((p[0]-9,p[1]-9,p[0]+9,p[1]+9),fill=col,outline=INK,width=2)
 elif kind=='workflow':
  for dx,dy,c in [(-32,-28,col),(32,-28,SKY),(0,31,LAV)]:
   d.line((x+dx,y+dy,x,y+5),fill=INK,width=2);panel(d,(x+dx-17,y+dy-13,x+dx+17,y+dy+13),c,2)
 elif kind=='review':
  panel(d,(x-49,y-39,x+44,y+37),col,4);d.rectangle((x-48,y-38,x+43,y-20),fill=INK);text(d,(x-39,y-35),'•••',13,PAPER);d.line((x-34,y-5,x+29,y-5),fill=INK,width=2);d.line((x-34,y+8,x+17,y+8),fill=INK,width=2);d.line((x-34,y+21,x+24,y+21),fill=INK,width=2)
 im.save(AS/f'{name}.png')
if __name__=='__main__':
 hero()
 for args in [('eventpro','EventPro','Backend engineering',('Java · Spring Boot','JWT · RBAC · PostgreSQL'),SKY,1,'shield'),('smartitsm','SMARTITSM','Artificial intelligence',('Java · Spring Boot · AI','ITSM · SLA · ML / Design'),LAV,2,'ai'),('atlas','Atlas Group','Enterprise automation',('ServiceNow · ITSM','CMDB · CSDM'),LIME,3,'enterprise'),('covoiturage','Covoiturage','Business applications',('Java · Spring Boot','JPA · PostgreSQL'),PEACH,4,'route'),('ekoome','Ekoome','Workflow automation',('Java · Spring Boot','Business processes'),PINK,5,'workflow'),('palace','Palace Review','Team experience',('Laravel · React','Agile · Jira'),SKY,6,'review')]:project(*args)
