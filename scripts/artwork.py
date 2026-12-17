"""Recreate the animated header and project illustrations with Pillow."""
from PIL import Image,ImageDraw,ImageFont
import math
from design import AS,BG,PAPER,INK,MUT,C,V,SKY,PEACH,PINK,BORDER

def font(n,bold=False,mono=False): return ImageFont.truetype('DejaVuSansMono.ttf' if mono else ('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'),n)
def t(d,x,y,s,n=20,c=INK,b=False,m=False):d.text((x,y),s,font=font(n,b,m),fill=c)
def hero():
 frames=[]
 for i in range(40):
  im=Image.new('RGB',(1080,300),BG);d=ImageDraw.Draw(im); t(d,28,20,'otman.',23,C,True);t(d,28,76,'Otman Mellouki',56,INK,True);t(d,31,149,'I build software that makes things work better.',25,INK);t(d,32,192,'Java / Spring Boot · ServiceNow · Applied AI',18,MUT);d.line((30,267,1050,267),fill=BORDER,width=1)
  cx,cy=883,141
  for k in range(12):
   a=k*math.pi/12+i*math.pi/40;pts=[]
   for j in range(129):
    p=j*math.tau/128;x=33*math.cos(p);y=97*math.sin(p);pts.append((cx+x*math.cos(a)-y*math.sin(a),cy+x*math.sin(a)+y*math.cos(a)))
   d.line(pts,fill=C if k%3==0 else '#536551',width=1)
  frames.append(im)
 frames[0].save(AS/'identity.gif',save_all=True,append_images=frames[1:],duration=100,loop=0,optimize=True)
def project(file,name,category,tech,c,k):
 im=Image.new('RGB',(640,310),PAPER);d=ImageDraw.Draw(im);d.rounded_rectangle((1,1,638,308),radius=6,outline=BORDER,width=1)
 t(d,23,19,category,15,c);t(d,23,55,name,32,INK,True);t(d,24,103,tech[0],16,MUT);t(d,24,128,tech[1],16,MUT)
 cx,cy=454,174
 if k==0:
  for j in range(5):d.rectangle((cx-100+j*14,cy-65+j*12,cx+82+j*5,cy+62-j*9),outline=c,width=2)
 elif k==1:
  for r in [25,52,79]:d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=c,width=1)
  for j in range(8):
   a=j*math.tau/8;x=cx+79*math.cos(a);y=cy+79*math.sin(a);d.line((cx,cy,x,y),fill=c,width=1);d.ellipse((x-4,y-4,x+4,y+4),fill=c)
 elif k==2:
  for j in range(3):
   y=cy-60+j*40;pts=[(cx,y-25),(cx+85,y+15),(cx,y+55),(cx-85,y+15),(cx,y-25)];d.line(pts,fill=c,width=2)
 elif k==3:
  pts=[(cx-120,cy+35),(cx-60,cy-38),(cx+10,cy+35),(cx+95,cy-56)];d.line(pts,fill=c,width=2)
  for x,y in pts:d.ellipse((x-7,y-7,x+7,y+7),fill=PAPER,outline=c,width=2)
 elif k==4:
  for pts in [[(cx-120,cy),(cx-65,cy),(cx-65,cy-50),(cx+35,cy-50),(cx+35,cy),(cx+110,cy)],[(cx-65,cy),(cx-65,cy+50),(cx+35,cy+50),(cx+35,cy)]]:d.line(pts,fill=c,width=2)
  for x,y in [(cx-120,cy),(cx-15,cy-50),(cx-15,cy+50),(cx+110,cy)]:d.rectangle((x-10,y-10,x+10,y+10),fill=PAPER,outline=c,width=2)
 else:
  for j in range(3):
   x=cx-91+j*31;y=cy-60+j*19;d.rounded_rectangle((x,y,x+118,y+80),radius=5,outline=c,width=2);d.line((x+12,y+24,x+106,y+24),fill=c,width=1)
 d.line((24,263,616,263),fill=BORDER,width=1);t(d,24,277,'Selected work',13,MUT);t(d,580,274,f'0{k+1}',16,c,m=True);im.save(AS/(file+'.png'))
if __name__=='__main__':
 hero()
 for args in [('eventpro','EventPro','Backend engineering',('Java · Spring Boot','JWT · PostgreSQL'),C,0),('smartitsm','SMARTITSM','AI & service management',('Java · Spring Boot','AI · Python'),V,1),('atlas','Atlas Group','Enterprise automation',('ServiceNow · ITSM','CMDB · CSDM'),SKY,2),('covoiturage','Covoiturage','Business applications',('Java · Spring Boot','JPA · PostgreSQL'),PEACH,3),('ekoome','Ekoome','Business workflows',('Java · Spring Boot','Workflow automation'),C,4),('palace','Palace Review','Team experience',('Laravel · React','Agile · Jira'),PINK,5)]:project(*args)
