"""Editorial profile artwork. No third-party packages needed for SVGs or telemetry."""
from pathlib import Path
from xml.sax.saxutils import escape
import math
ROOT=Path(__file__).resolve().parents[1]; AS=ROOT/'assets'
BG='#0d1117'; PAPER='#161b22'; INK='#e6edf3'; WHITE=INK; MUT='#a0a9b3'; BORDER='#30363d'; C='#a3b899'; V='#b5abc9'; SKY='#b9c6d4'; LIME=C; LAV=V; PEACH='#d4bd9f'; PINK='#c9a6ad'; LINK=C; GREEN=C

def txt(x,y,s,size=16,color=WHITE,weight='normal',anchor='start',mono=False):
 return f'<text x="{x}" y="{y}" font-family="{"monospace" if mono else "Arial, sans-serif"}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(s))}</text>'
def rect(x,y,w,h,fill=PAPER,stroke=BORDER,r=5):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1"/>'
def line(x,y,x2,y2,color=BORDER,dash=''):
 return f'<path d="M{x} {y}L{x2} {y2}" stroke="{color}" stroke-width="1" fill="none"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def frame(w,h,section,body):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{escape(section)}</title>{body}</svg>'
def save(name,w,h,section,body): (AS/name).write_text(frame(w,h,section,body),encoding='utf-8')
def engineering():
 b=txt(28,40,'How the pieces fit together',25,INK,'bold')+txt(1052,40,'Conceptual skill map',15,MUT,anchor='end')
 nodes=[(28,78,'Interface','Angular · TypeScript','React · Tailwind CSS',SKY),(28,190,'Security','Spring Security · JWT','RBAC · ownership checks',PINK),(28,302,'Persistence','JPA · Hibernate','PostgreSQL · MySQL',C),(752,78,'Enterprise','ServiceNow · ITSM','CMDB · Flow Designer',C),(752,190,'Intelligence','Now Assist · Agentic AI','Data analytics · ML exploration',V),(752,302,'Delivery','Docker · AWS EC2/RDS','Git · Maven · CI/CD',PEACH)]
 for i,(x,y,t,a,d,c) in enumerate(nodes):
  ex=x+300 if x<540 else x; yy=y+44
  b+=f'<path d="M{ex} {yy} H{370 if x<540 else 710} V234 H540" fill="none" stroke="{c}" stroke-opacity=".45"/>'
  b+=f'<circle cx="{(ex+(370 if x<540 else 710))/2}" cy="{yy}" r="3" fill="{c}"><animate attributeName="opacity" values=".35;1;.35" dur="{4+i*.35}s" repeatCount="indefinite"/></circle>'
  b+=rect(x,y,300,88)+txt(x+15,y+23,t,15,c,'bold')+txt(x+15,y+48,a,17,INK)+txt(x+15,y+70,d,14,MUT)
 b+=f'<circle cx="540" cy="234" r="115" fill="{BG}" stroke="{BORDER}"/><circle cx="540" cy="234" r="101" fill="none" stroke="{C}" stroke-dasharray="2 8"><animateTransform attributeName="transform" type="rotate" from="0 540 234" to="360 540 234" dur="60s" repeatCount="indefinite"/></circle><circle cx="540" cy="234" r="82" fill="{PAPER}" stroke="{BORDER}"/>'
 b+=txt(540,222,'Java',32,INK,'bold','middle')+txt(540,250,'Spring Boot',20,C,anchor='middle')+txt(540,274,'REST / domain logic',12,MUT,anchor='middle')
 b+=line(28,421,1052,421)+txt(28,449,'Testing & quality',15,C,'bold')+txt(210,449,'JUnit 5 · Mockito · JaCoCo · SonarQube · SOLID · MapStruct',16,INK)
 save('engineering.svg',1080,468,'Engineering skills',b)
def credentials():
 rows=[('ServiceNow CSA','Certified System Administrator','Certified',C),('Google Data Analytics','Professional Certificate','Completed',SKY),('Now Assist · Agentic AI','ServiceNow','Micro-certifications',V),('CMDB · CMDB Health · App Engine Studio','ServiceNow','Micro-certifications',PEACH),('CIS — Data Foundations','ServiceNow','Currently learning',MUT)]
 b=''
 for i,(t,d,s,c) in enumerate(rows):
  y=15+i*66;b+=line(28,y,1052,y)+txt(28,y+29,t,20,INK,'bold')+txt(28,y+50,d,14,MUT)+txt(1052,y+35,s,16,c,anchor='end')
 b+=line(28,345,1052,345);save('credentials.svg',1080,360,'Certifications and learning',b)
def missions():
 rows=[('EventPro','API security and AWS deployment','In progress',C),('SMARTITSM','AI-assisted service management / PFE','Design',V),('ServiceNow','CIS Data Foundations and Spring Security','Learning',SKY),('Career','Junior Java / Full-Stack / ServiceNow / PFE','Open',C),('Communication','French for interviews and teamwork','Practising',PEACH)]
 b=''
 for i,(t,d,s,c) in enumerate(rows):
  y=15+i*64;b+=line(28,y,1052,y)+f'<circle cx="34" cy="{y+32}" r="4" fill="{c}"/>'+txt(51,y+26,t,20,INK,'bold')+txt(51,y+48,d,15,MUT)+txt(1052,y+32,s,16,c,anchor='end')
 b+=line(28,335,1052,335);save('missions.svg',1080,350,'Currently working on',b)
def footer():
 b=line(28,16,1052,16)+txt(28,63,'Good software starts with a good question.',26,INK,'bold')+txt(28,92,'Open to opportunities in Morocco, remote, hybrid or on-site.',17,MUT)+txt(1052,63,'otman.',22,C,'bold','end')
 b+=line(28,115,1052,115);save('transmission.svg',1080,132,'Get in touch',b)
def interface():
 for name in ['portfolio','linkedin','contact','code']:
  b=txt(15,32,'LinkedIn' if name=='linkedin' else name.capitalize(),20,INK,'bold')+f'<path d="M233 31l11-11m-9 0h9v9" fill="none" stroke="{C}" stroke-width="1.5"/>'+line(15,44,245,44)
  save('nav-'+name+'.svg',260,54,name,b)
 b=txt(28,35,'Junior Full-Stack Developer · ServiceNow CSA · Applied AI',22,INK,'bold')+txt(28,65,'UM6P — YouCode / Java & Angular / Morocco',17,MUT)+f'<circle cx="34" cy="91" r="4" fill="{C}"><animate attributeName="opacity" values="1;.65;1" dur="4s" repeatCount="indefinite"/></circle>'+txt(48,97,'Available for junior roles and PFE internships.',17,C)
 save('status-panel.svg',1080,115,'Professional introduction',b)
 b=''
 for i,(t,a,d,c) in enumerate([('Engineering','Java · Spring Boot','Angular · Secure APIs',C),('Automation','ServiceNow · ITSM','Enterprise workflows',SKY),('Intelligence','Applied AI · Now Assist','Agentic AI',V)]):
  x=28+i*348;b+=line(x,16,x+320,16,c)+txt(x,43,t,20,c,'bold')+txt(x,72,a,17,INK)+txt(x,95,d,15,MUT)
 b+=txt(28,142,'Build it. Secure it. Test it. Explain it.',20,INK,'bold');save('system-dna.svg',1080,161,'Areas of work',b)
 b=rect(28,15,600,220,BG,BORDER,8)+line(28,49,628,49)+txt(44,38,'otman@profile:~',14,MUT,mono=True)
 for i,(cmd,desc) in enumerate([('whoami','About me'),('projects','Selected work'),('stack','Technical skills'),('hire','Availability')]):
  y=79+i*35;b+=txt(46,y,'$ '+cmd,17,C,mono=True)+txt(260,y,desc,16,MUT)
 b+=f'<rect x="46" y="211" width="9" height="13" fill="{C}"><animate attributeName="opacity" values="1;1;0;0;1" dur="2s" repeatCount="indefinite"/></rect>'
 b+=txt(672,73,'Try the terminal.',28,INK,'bold')+txt(672,108,'A small interactive way',18,MUT)+txt(672,132,'to explore my work.',18,MUT)+txt(672,182,'Open in browser',19,C,'bold')+f'<path d="M840 179l11-11m-9 0h9v9" fill="none" stroke="{C}" stroke-width="1.5"/>'
 save('remote-access.svg',1080,250,'Interactive terminal',b)
if __name__=='__main__': engineering();credentials();missions();footer();interface()
