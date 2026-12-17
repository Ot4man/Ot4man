"""Render public GitHub contribution calendar into two SVG visualizations."""
import json, math, os, sys, urllib.request, random
from design import AS, C, V, WHITE, MUT, SKY, LAV, LIME, txt, rect, save

def fetch():
 query='''query($login:String!) { user(login:$login) { contributionsCollection { contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } } } } }'''
 req=urllib.request.Request('https://api.github.com/graphql', data=json.dumps({'query':query,'variables':{'login':'Ot4man'}}).encode(), headers={'Authorization':'Bearer '+os.environ['GITHUB_TOKEN'],'Content-Type':'application/json','User-Agent':'O4-profile-telemetry'})
 with urllib.request.urlopen(req,timeout=30) as r: result=json.load(r)
 if result.get('errors'): raise RuntimeError(str(result['errors']))
 return result['data']['user']['contributionsCollection']['contributionCalendar']

def render(cal):
 weeks=cal['weeks']; days=[d for w in weeks for d in w['contributionDays']]; total=cal['totalContributions']; active=sum(d['contributionCount']>0 for d in days); peak=max((d['contributionCount'] for d in days),default=0); end=days[-1]['date'] if days else 'unknown'
 # Galaxy: one star per contribution, deterministic placement by day and index.
 b=txt(28,82,'CONTRIBUTION UNIVERSE',27,WHITE,'bold')+txt(1052,82,'CALENDAR THROUGH '+end,12,MUT,anchor='end',mono=True)
 rng=random.Random(42)
 for i in range(160):
  x=rng.uniform(35,1045); y=rng.uniform(104,430); b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r=".7" fill="#a9a3a0" opacity=".4"/>'
 cx,cy=540,270
 for i,d in enumerate(days):
  count=d['contributionCount']; rng=random.Random(d['date'])
  for j in range(count):
   arm=i%4; radius=65+365*(i/max(1,len(days)-1)); angle=arm*math.pi/2+radius*.016+rng.uniform(-.19,.19); x=cx+math.cos(angle)*radius; y=cy+math.sin(angle)*radius*.36+rng.uniform(-7,7); color=[C,V,'#317dad','#a45b37'][arm]; r=1.2+min(count,12)*.08
   b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{color}" opacity=".85"/>'
 b+=f'<circle cx="540" cy="270" r="58" fill="#ffffff" stroke="{C}"/><circle cx="540" cy="270" r="67" fill="none" stroke="{V}" stroke-dasharray="3 8"><animateTransform attributeName="transform" type="rotate" from="0 540 270" to="360 540 270" dur="30s" repeatCount="indefinite"/></circle>'
 b+=txt(540,271,total,30,WHITE,'bold','middle')+txt(540,291,'CONTRIBUTIONS',10,C,'bold','middle',True)
 b+=txt(28,473,'ACTIVE DAYS / '+str(active),15,C,'bold',mono=True)+txt(1052,473,'PEAK DAY / '+str(peak),15,V,'bold','end',True)+txt(540,496,'One colored star = one contribution · decorative background stars excluded',12,MUT,anchor='middle')
 save('galaxy.svg',1080,520,'06 // LIVE TELEMETRY',b)
 # Isometric city: one building for each active day, actual count determines height.
 b=txt(28,82,'CODE CITY',27,WHITE,'bold')+txt(1052,82,'DAILY CONTRIBUTION LANDSCAPE',12,MUT,anchor='end',mono=True)
 n=len(weeks); dx=14; dy=4.7; ox=150; oy=163
 for i,w in enumerate(weeks):
  for d in w['contributionDays']:
   import datetime
   j=(datetime.date.fromisoformat(d['date']).weekday()+1)%7
   x=ox+(i-j)*dx; y=oy+(i+j)*dy; count=d['contributionCount']; height=0 if not count else 8+math.sqrt(count/max(1,peak))*75
   b+=f'<g><title>{d["date"]}: {count} contributions</title><path d="M{x} {y} l7 3.5 -7 3.5 -7 -3.5Z" fill="#f8dfd0" stroke="#10162f" stroke-width=".5"/>'
   if count:
    b+=f'<path d="M{x-6} {y+3.5} L{x} {y+6.5} v{-height:.2f} l-6 -3Z" fill="#abdced" stroke="#10162f" stroke-width=".3"/><path d="M{x} {y+6.5} l6 -3 v{-height:.2f} l-6 3Z" fill="#c8b8f1" stroke="#10162f" stroke-width=".3"/><path d="M{x} {y-height:.2f} l6 3 -6 3 -6 -3Z" fill="{LIME if count>=peak*.5 else LAV}"/>'
   b+='</g>'
 b+=txt(28,500,'Each building = an active day · height scales with square root of daily contributions',14,MUT)+txt(1052,525,end,12,MUT,anchor='end',mono=True)
 save('city.svg',1080,548,'06 // ACTIVITY LANDSCAPE',b)

def pending():
 for file,title,desc in [('galaxy.svg','CONTRIBUTION UNIVERSE','Real contributions will become stars after the first successful sync.'),('city.svg','CODE CITY','Daily contribution counts will become isometric buildings.')]:
  b=txt(540,114,title,30,WHITE,'bold','middle')+txt(540,172,'AWAITING GITHUB SYNC',22,C,'bold','middle',True)+txt(540,213,desc,17,MUT,anchor='middle')+txt(540,255,'Run the O4 telemetry workflow to initialize live data.',15,V,anchor='middle')
  save(file,1080,290,'06 // TELEMETRY OFFLINE',b)
if __name__=='__main__':
 if '--pending' in sys.argv: pending()
 elif '--fixture' in sys.argv: render(json.load(open(sys.argv[sys.argv.index('--fixture')+1])))
 else: render(fetch())
