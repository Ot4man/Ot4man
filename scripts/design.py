"""O4 Studio V4 — vector panels. Standard-library only."""
from pathlib import Path
from xml.sax.saxutils import escape
import math
ROOT=Path(__file__).resolve().parents[1]; AS=ROOT/'assets'
BG='#fff0e5'; INK='#10162f'; WHITE=INK; MUT='#4b5368'; C='#176a91'; V='#5931b9'; SKY='#d3f2fc'; LIME='#e9fbc4'; LAV='#e8ddff'; PEACH='#ffdfbf'; PINK='#ffdce7'; PAPER='#ffffff'; LINK='#3a10e5'; GREEN='#356438'
def txt(x,y,s,size=16,color=WHITE,weight='normal',anchor='start',mono=False):
 return f'<text x="{x}" y="{y}" font-family="{"monospace" if mono else "Arial, sans-serif"}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(s))}</text>'
def rect(x,y,w,h,fill=PAPER,stroke=INK,r=4):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'
def line(x,y,x2,y2,color=INK,dash=''):
 return f'<path d="M{x} {y}L{x2} {y2}" stroke="{color}" stroke-width="1.2" fill="none"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def card(x,y,w,h,fill=PAPER): return rect(x+4,y+4,w,h,INK,INK)+rect(x,y,w,h,fill)
def frame(w,h,section,body):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{escape(section)}</title>{rect(1,1,w-2,h-2,BG)}{txt(28,35,section,13,INK,"bold",mono=True)}{txt(w-28,35,"O4 / DIGITAL ENGINEERING STUDIO",12,MUT,anchor="end",mono=True)}{line(28,49,w-28,49)}{body}</svg>'
def save(name,w,h,section,body): (AS/name).write_text(frame(w,h,section,body),encoding='utf-8')
def label(x,y,w,word,color): return rect(x,y,w,27,color)+txt(x+w/2,y+18,word,12,INK,'bold','middle',True)
def engineering():
 b=txt(28,86,'The engineering network.',30,INK,'bold')+txt(1052,86,'SKILL MAP / CONCEPTUAL',12,MUT,anchor='end',mono=True)
 nodes=[(32,110,'01 / INTERFACE','Angular · TypeScript','React · Tailwind CSS',SKY),(32,244,'02 / SECURITY','Spring Security · JWT','RBAC · ownership checks',PINK),(32,378,'03 / PERSISTENCE','JPA · Hibernate','PostgreSQL · MySQL',LIME),(758,110,'04 / ENTERPRISE','ServiceNow · ITSM','CMDB · Flow Designer',LIME),(758,244,'05 / INTELLIGENCE','Now Assist · Agentic AI','Data analytics · ML exploration',LAV),(758,378,'06 / DELIVERY','Docker · AWS EC2/RDS','Git · Maven · CI/CD',PEACH)]
 cx,cy=540,296
 for i,(x,y,t,a,d,c) in enumerate(nodes):
  edge=x+290 if x<cx else x; yy=y+48
  b+=line(edge,yy,cx,cy,INK,'5 5')+f'<circle cx="{(edge+cx)/2}" cy="{(yy+cy)/2}" r="4" fill="{LINK}"><animate attributeName="opacity" values="1;.2;1" dur="{2+i*.17}s" repeatCount="indefinite"/></circle>'
  b+=card(x,y,290,96)+rect(x,y,290,30,c)+txt(x+12,y+20,t,13,INK,'bold',mono=True)+txt(x+12,y+55,a,17,INK,'bold')+txt(x+12,y+78,d,14,MUT)
 b+=f'<circle cx="{cx+4}" cy="{cy+4}" r="111" fill="{INK}"/><circle cx="{cx}" cy="{cy}" r="111" fill="{SKY}" stroke="{INK}" stroke-width="1.5"/><circle cx="{cx}" cy="{cy}" r="99" fill="none" stroke="{LINK}" stroke-dasharray="12 8"><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="22s" repeatCount="indefinite"/></circle><circle cx="{cx}" cy="{cy}" r="81" fill="{PAPER}" stroke="{INK}"/>'
 b+=txt(cx,cy-35,'SYSTEM CORE',13,INK,'bold','middle',True)+txt(cx,cy+2,'JAVA',35,INK,'bold','middle')+txt(cx,cy+27,'SPRING BOOT',16,LINK,'bold','middle')+txt(cx,cy+48,'REST / DOMAIN LOGIC',11,MUT,anchor='middle',mono=True)
 b+=rect(32,500,1016,43,LAV)+txt(48,527,'QUALITY LAYER',14,INK,'bold',mono=True)+txt(205,527,'JUnit 5  /  Mockito  /  JaCoCo  /  SonarQube  /  SOLID  /  MapStruct',17)
 save('engineering.svg',1080,570,'03 // ENGINEERING NETWORK',b)
def credentials():
 b=txt(28,86,'Credentials & achievements.',30,INK,'bold')+txt(1052,86,'CREDENTIAL STATUS / SELF-REPORTED',12,MUT,anchor='end',mono=True)
 rows=[('01','SYSTEM ADMINISTRATOR','ServiceNow Certified System Administrator (CSA)','CERTIFIED',LIME),('02','DATA EXPLORER','Google Data Analytics Professional Certificate','COMPLETED',SKY),('03','INTELLIGENCE OPERATOR','Now Assist · Agentic AI','MICRO-CERTIFICATIONS',LAV),('04','ENTERPRISE ARCHITECTURE','CMDB · CMDB Health · App Engine Studio','MICRO-CERTIFICATIONS',PEACH),('05','NEXT CHALLENGE','ServiceNow CIS — Data Foundations','LEARNING',BG)]
 for i,(n,t,d,status,c) in enumerate(rows):
  y=108+i*86; b+=card(28,y,1020,73)+rect(28,y,74,73,c)+txt(65,y+44,n,24,INK,'bold','middle',True)+txt(122,y+27,t,15,LINK,'bold',mono=True)+txt(122,y+50,d,17)+label(815,y+23,215,status,c)
 save('credentials.svg',1080,558,'04 // ACHIEVEMENT VAULT',b)
def missions():
 b=txt(28,86,'Work in motion.',30,INK,'bold')+label(879,63,173,'SYSTEM ACTIVE',LIME)
 rows=[('M-001','EVENTPRO','API security and AWS deployment','BUILD',SKY),('M-002','SMARTITSM','AI-assisted service management / PFE','DESIGN',LAV),('M-003','SERVICENOW','CIS Data Foundations / Spring Security','LEARN',PEACH),('M-004','CAREER','Junior Java / Full-Stack / ServiceNow / PFE','OPEN',LIME),('M-005','COMMUNICATION','French for interviews and teamwork','PRACTICE',PINK)]
 for i,(n,t,d,status,c) in enumerate(rows):
  y=108+i*70; b+=card(28,y,1020,59)+rect(28,y,88,59,c)+txt(72,y+35,n,13,INK,'bold','middle',True)+txt(132,y+23,t,16,INK,'bold',mono=True)+txt(132,y+44,d,15,MUT)+label(879,y+16,151,status,c)
 save('missions.svg',1080,480,'05 // CURRENT MISSIONS',b)
def footer():
 b=txt(540,100,'Good software starts',36,INK,'bold','middle')+txt(540,144,'with a good question.',36,LINK,'bold','middle')+txt(540,180,'OPEN / MOROCCO · REMOTE · HYBRID · ON-SITE',14,MUT,anchor='middle',mono=True)
 b+=line(28,210,1052,210)+f'<rect x="28" y="206" width="100" height="8" fill="{LIME}" stroke="{INK}"><animate attributeName="x" values="28;952;28" dur="9s" repeatCount="indefinite"/></rect>'
 save('transmission.svg',1080,235,'08 // END OF TRANSMISSION',b)
def interface():
 for i,(name,color) in enumerate([('portfolio',SKY),('linkedin',LAV),('contact',LIME),('code',PEACH)]):
  b=card(1,1,252,69,color)+txt(14,23,f'0{i+1} / CHANNEL',11,INK,mono=True)+txt(14,50,name.upper(),20,INK,'bold')+f'<path d="M218 48l13-13m-10 0h10v10" stroke="{INK}" stroke-width="2" fill="none"/>'
  (AS/f'nav-{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="260" height="76" viewBox="0 0 260 76" role="img"><title>{name}</title>{b}</svg>')
 b=txt(28,82,'Junior Full-Stack Developer',30,INK,'bold')+txt(28,111,'Java / Spring Boot / Angular · ServiceNow CSA · Applied AI',20,LINK)+txt(28,141,'UM6P — YouCode / Morocco',17,MUT,mono=True)
 b+=card(760,65,288,76,LIME)+f'<circle cx="780" cy="86" r="5" fill="{GREEN}"><animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/></circle>'+txt(794,91,'OPEN TO OPPORTUNITIES',15,GREEN,'bold',mono=True)+txt(904,119,'Junior roles / PFE internships',16,INK,anchor='middle')
 save('status-panel.svg',1080,166,'O4 // OPERATOR STATUS',b)
 b=txt(28,87,'Three domains. One engineering mindset.',30,INK,'bold')
 for i,(t,a,d,c,ico) in enumerate([('ENGINEERING','Java · Spring Boot','Angular · Secure APIs',SKY,'{ }'),('AUTOMATION','ServiceNow · ITSM','Enterprise workflows',LIME,'↗'),('INTELLIGENCE','Applied AI · Now Assist','Agentic AI',LAV,'+')]):
  x=28+i*348; b+=card(x,111,324,151)+rect(x,111,324,34,c)+txt(x+12,133,f'0{i+1} / MODULE',13,INK,mono=True)+txt(x+16,180,t,22,INK,'bold')+txt(x+16,210,a,19)+txt(x+16,239,d,17,MUT)+txt(x+308,179,ico,23,LINK,'bold','end',True)
  b+=f'<path d="M{x+162} 266v18H540v15" fill="none" stroke="{INK}" stroke-dasharray="4 5"/>'
 b+=card(28,300,1020,60,LAV)+txt(46,324,'O4 / PRINCIPLE',13,LINK,'bold',mono=True)+txt(46,347,'Build it. Secure it. Test it. Explain it.',22,INK,'bold')+txt(1032,337,'SYSTEM DNA',13,INK,'bold','end',True)
 save('system-dna.svg',1080,382,'01 // THE IDEA BEHIND THE CODE',b)
 b=card(28,66,650,233,INK)+txt(352,90,'otman@o4-os:~',14,SKY,anchor='middle',mono=True)+line(40,102,666,102,SKY)
 for j,c in enumerate([PINK,PEACH,LIME]): b+=f'<circle cx="{47+j*15}" cy="85" r="4" fill="{c}"/>'
 for i,(cmd,desc) in enumerate([('whoami','Developer identity'),('projects','Project universe'),('stack','Engineering inventory'),('hire','Availability & contact')]):
  y=132+i*40;b+=txt(48,y,'$ '+cmd,19,LIME,'bold',mono=True)+txt(260,y,desc,18,PAPER)
 b+=f'<rect x="48" y="270" width="10" height="17" fill="{LIME}"><animate attributeName="opacity" values="1;0;1" dur="1.4s" repeatCount="indefinite"/></rect>'
 b+=card(698,66,350,233,LAV)+txt(873,103,'REMOTE ACCESS',16,INK,'bold','middle',True)+txt(873,142,'O4 OS',36,INK,'bold','middle')+txt(873,166,'Browser-based terminal',17,MUT,anchor='middle')+card(720,193,304,56,LIME)+txt(872,228,'ENTER TERMINAL ↗',20,INK,'bold','middle',True)+txt(873,278,'CLICK TO LAUNCH',12,LINK,anchor='middle',mono=True)
 save('remote-access.svg',1080,326,'07 // REMOTE ACCESS',b)
if __name__=='__main__': engineering(); credentials(); missions(); footer(); interface()
