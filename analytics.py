from datetime import date, timedelta, datetime, timezone
from urllib.request import urlopen
from pathlib import Path
import re, math
from xml.etree import ElementTree
start=date(2025,7,25)
today=datetime.now(timezone.utc).date()
counts={}
for year in range(start.year,today.year+1):
    end=min(today,date(year,12,31))
    url=f'https://github.com/users/B-Gobinath2007/contributions?from={year}-01-01&to={end}'
    html=urlopen(url,timeout=30).read().decode()
    tips=dict(re.findall(r'for="(contribution-day-component-[^"]+)"[^>]*>([^<]+)',html))
    for day,key in re.findall(r'data-date="([\d-]+)" id="([^"]+)"',html):
        d=date.fromisoformat(day)
        if start<=d<=today and d.year==year:
            n=tips[key].split()[0].replace(',','')
            assert n=='No' or n.isdigit()
            counts[d]=0 if n=='No' else int(n)
    print(year,len(counts),sum(counts.values()))
assert len(counts)==(today-start).days+1
dates=sorted(counts)
one=timedelta(days=1)
runs=[]
for d in dates:
    if counts[d]:
        if runs and runs[-1][-1]+one==d:runs[-1].append(d)
        else:runs.append([d])
best=max(runs,key=len,default=[])
current=runs[-1] if runs and runs[-1][-1]>=today-one else []
def span(run):
    if not run:return 'No active streak'
    return ' – '.join(d.strftime('%b %d, %Y') for d in dict.fromkeys([run[0],run[-1]]))
blue='#91c6ff'
pink='#ffa4d3'
purple='#c7b8ff'
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 494"><rect width="960" height="494" rx="16" fill="#0d1117"/><g text-anchor="middle" font-family="Verdana,Arial,sans-serif" fill="#ecf2fc">']
def label(x,y,v,size=16,color='#ecf2fc',weight=400):
    s.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}">{v}</text>')
s.append('<path d="M330 26v136M630 26v136" stroke="#2a3548"/><circle cx="480" cy="67" r="41" stroke="#c7b8ff" stroke-width="5" fill="none"/><circle cx="480" cy="26" r="14" fill="#0d1117"/><path fill="#ffa4d3" d="M479 13Q494 26 484 34Q468 39 472 20L476 25Q481 22 479 13Z"/>')
for x,val,title,sub in [(175,sum(counts.values()),'Lifetime Contributions','Jul 25, 2025 – '+today.strftime('%b %d, %Y')),(480,len(current),'Current Streak (days)',span(current)),(785,len(best),'Longest Streak (days)',span(best))]:
    label(x,79,f'{val:,}',34,pink if x==480 else blue,700)
    label(x,128,title,17,purple if x==480 else '#ecf2fc',700)
    label(x,153,sub,14,'#aabbd1')
last=dates[-31:]
label(480,208,'✦  My Contribution Universe',21,purple,700)
label(480,233,'Daily contributions  ·  '+span(last),15,'#b9c6dd')
step=max(1,math.ceil(max(counts[d] for d in last)/5))
for j in range(6):
    y=438-j*36
    label(36,y+5,j*step,14)
    s.append(f'<path d="M58 {y}H928" stroke="#344157" stroke-dasharray="3 4"/>')
pts=[]
for j,d in enumerate(last):
    x=58+j*29
    pts.append((x,438-36*counts[d]/step))
    s.append(f'<path d="M{x} 258V438" stroke="#263349" stroke-dasharray="2 4"/>')
    if j%2==0:label(x,466,d.day,14)
path='M'+' L'.join(f'{x} {y:.2f}' for x,y in pts)
s.append(f'<path d="{path} V438H58Z" fill="#947cff" opacity=".12"/><path d="{path}" fill="none" stroke="{blue}" stroke-width="3.5" stroke-linejoin="round"/>')
for x,y in pts:s.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{pink}"/>')
svg=''.join(s)+'</g></svg>'
ElementTree.fromstring(svg)
Path('analytics.svg').write_text(svg,encoding='utf8')
print(sum(counts.values()),len(current),len(best),span(best))
