from pathlib import Path
from xml.sax.saxutils import escape
import math, random
ROOT=Path(__file__).resolve().parents[1]; AS=ROOT/'assets'
C='#75f5ed'; V='#a78bfa'; MUT='#a0a9c4'; WHITE='#f4f2ff'; BG='#080b17'
def txt(x,y,s,size=16,color=WHITE,weight='normal',anchor='start',mono=False):
 return f'<text x="{x}" y="{y}" font-family="{ "monospace" if mono else "Arial, sans-serif"}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(s))}</text>'
def rect(x,y,w,h,fill='#10172a',stroke='#303a55',r=12): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"/>'
def frame(w,h,section,body):
 return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{escape(section)}</title><defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#202a45" stroke-width=".5"/></pattern><radialGradient id="glow"><stop stop-color="#24355a"/><stop offset="1" stop-color="{BG}"/></radialGradient></defs><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{BG}" stroke="#343b59"/><rect x="2" y="2" width="{w-4}" height="{h-4}" rx="18" fill="url(#grid)" opacity=".7"/>{txt(28,35,section,13,C,'bold',mono=True)}{txt(w-28,35,'O4 / SYSTEM 03',12,MUT,anchor='end',mono=True)}<path d="M28 49H{w-28}" stroke="#303a55"/>{body}</svg>'''
def save(name,w,h,section,body): (AS/name).write_text(frame(w,h,section,body))
def engineering():
 w,h=1080,570; cx,cy=540,296; b=txt(cx,83,'THE ENGINEERING NETWORK',27,WHITE,'bold','middle')
 nodes=[(32,110,'01 / INTERFACE','Angular · TypeScript','React · Tailwind CSS','#75f5ed'),(32,244,'02 / SECURITY','Spring Security · JWT','RBAC · ownership checks','#fb91ad'),(32,378,'03 / PERSISTENCE','JPA · Hibernate','PostgreSQL · MySQL','#64e5ad'),(758,110,'04 / ENTERPRISE','ServiceNow · ITSM','CMDB · Flow Designer','#a78bfa'),(758,244,'05 / INTELLIGENCE','Now Assist · Agentic AI','Data analytics · ML exploration','#c4a4ff'),(758,378,'06 / DELIVERY','Docker · AWS EC2/RDS','Git · Maven · CI/CD','#ffce83')]
 for i,(x,y,t,a,d,c) in enumerate(nodes):
  edge=x+290 if x<cx else x; yy=y+48; path=f'M {edge} {yy} L {cx} {cy}'
  b+=f'<path d="{path}" stroke="{c}" opacity=".55" fill="none" stroke-dasharray="6 8"/><circle cx="{(edge+cx)/2}" cy="{(yy+cy)/2}" r="3.5" fill="{c}"><animate attributeName="opacity" values=".3;1;.3" dur="{2+i*.17}s" repeatCount="indefinite"/></circle>'
  b+=rect(x,y,290,96,stroke=c)+txt(x+16,y+25,t,14,c,'bold',mono=True)+txt(x+16,y+51,a,17)+txt(x+16,y+75,d,14,MUT)
 b+=f'<circle cx="{cx}" cy="{cy}" r="114" fill="url(#glow)" stroke="#303a55"/><circle cx="{cx}" cy="{cy}" r="98" fill="none" stroke="{C}" stroke-dasharray="12 8" opacity=".65"><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="22s" repeatCount="indefinite"/></circle><circle cx="{cx}" cy="{cy}" r="81" fill="#10172a" stroke="{C}"/>'
 b+=txt(cx,cy-35,'SYSTEM CORE',13,C,'bold','middle',True)+txt(cx,cy+2,'JAVA',35,WHITE,'bold','middle')+txt(cx,cy+27,'SPRING BOOT',16,C,'bold','middle')+txt(cx,cy+48,'REST / DOMAIN LOGIC',11,MUT,anchor='middle',mono=True)
 b+=rect(32,500,1016,43,stroke='#303a55',r=7)+txt(48,527,'QUALITY LAYER',14,V,'bold',mono=True)+txt(205,527,'JUnit 5  /  Mockito  /  JaCoCo  /  SonarQube  /  SOLID  /  MapStruct',17)
 save('engineering.svg',w,h,'03 // ENGINEERING NETWORK',b)
def credentials():
 b=txt(28,86,'ACHIEVEMENT VAULT',26,WHITE,'bold')+txt(1052,86,'CREDENTIAL STATUS / SELF-REPORTED',12,MUT,anchor='end',mono=True)
 rows=[('01','SYSTEM ADMINISTRATOR','ServiceNow Certified System Administrator (CSA)','CERTIFIED',C),('02','DATA EXPLORER','Google Data Analytics Professional Certificate','COMPLETED','#82b8ff'),('03','INTELLIGENCE OPERATOR','Now Assist · Agentic AI','MICRO-CERTIFICATIONS',V),('04','ENTERPRISE ARCHITECTURE','CMDB · CMDB Health · App Engine Studio','MICRO-CERTIFICATIONS','#64e5ad'),('05','NEXT CHALLENGE','ServiceNow CIS — Data Foundations','LEARNING','#a0a9c4')]
 for i,(n,t,d,status,c) in enumerate(rows):
  y=108+i*86; b+=rect(28,y,1024,73,stroke='#303a55')+f'<path d="M65 {y+9} L90 {y+23} V{y+50} L65 {y+64} L40 {y+50} V{y+23}Z" fill="#17233a" stroke="{c}" stroke-width="1.5"/>'+txt(65,y+43,n,19,c,'bold','middle',True)+txt(112,y+27,t,16,c,'bold',mono=True)+txt(112,y+50,d,17)+txt(1030,y+40,status,13,c,'bold','end',True)
 save('credentials.svg',1080,558,'04 // CREDENTIALS UNLOCKED',b)
def missions():
 b=txt(28,86,'MISSION CONTROL',26,WHITE,'bold')+txt(1052,86,'● SYSTEM ACTIVE',13,'#64e5ad','bold','end',True)
 rows=[('M-001','EVENTPRO','API security and AWS deployment','BUILD',C),('M-002','SMARTITSM','AI-assisted service management / PFE','DESIGN',V),('M-003','SERVICENOW','CIS Data Foundations / Spring Security','LEARN','#ffce83'),('M-004','CAREER','Junior Java / Full-Stack / ServiceNow / PFE','OPEN','#64e5ad'),('M-005','COMMUNICATION','French for interviews and teamwork','PRACTICE','#82b8ff')]
 for i,(n,t,d,status,c) in enumerate(rows):
  y=108+i*70; b+=rect(28,y,1024,59,stroke='#303a55')+f'<rect x="28" y="{y+7}" width="4" height="45" rx="2" fill="{c}"/>'+txt(48,y+23,n,12,MUT,mono=True)+txt(132,y+23,t,16,c,'bold',mono=True)+txt(132,y+44,d,15)+txt(1030,y+35,status,14,c,'bold','end',True)
 save('missions.svg',1080,480,'05 // CURRENT MISSIONS',b)
def footer():
 b=txt(540,102,'GOOD SOFTWARE STARTS',32,WHITE,'bold','middle')+txt(540,142,'WITH A GOOD QUESTION.',32,C,'bold','middle')+txt(540,180,'SIGNAL OPEN / MOROCCO · REMOTE · HYBRID · ON-SITE',14,MUT,anchor='middle',mono=True)
 b+=f'<path d="M28 210 H1052" stroke="#303a55"/><rect x="28" y="209" width="100" height="3" rx="1" fill="{C}"><animate attributeName="x" values="28;952;28" dur="9s" repeatCount="indefinite"/></rect>'
 save('transmission.svg',1080,235,'08 // END OF TRANSMISSION',b)
if __name__=='__main__': engineering(); credentials(); missions(); footer()
