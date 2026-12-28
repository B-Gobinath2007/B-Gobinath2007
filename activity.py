from pathlib import Path
from urllib.request import urlopen
import re
from itertools import groupby
html=urlopen('https://github.com/users/B-Gobinath2007/contributions',timeout=30).read().decode()
tips=dict(re.findall(r'for="(contribution-day-component-[^"]+)"[^>]*>([^<]+)',html))
days=sorted(re.findall(r'data-date="([\d-]+)" id="([^"]+)" data-level="(\d)"',html))
assert len(days)>=350 and all(i in tips for _,i,_ in days)
counts=[int(tips[i].split()[0].replace(',','')) if tips[i][0].isdigit() else 0 for _,i,_ in days]
runs=[len(list(g)) for active,g in groupby(counts,key=bool) if active]
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 222"><rect width="900" height="222" rx="18" fill="#100f24"/><g font-family="Verdana,sans-serif" fill="#eeeaff">']
for x,n,label in [(30,sum(counts),'contributions · past year'),(330,sum(map(bool,counts)),'active days'),(625,max(runs,default=0),'best streak Â· days')]:
    svg.append(f'<text x="{x}" y="48" font-size="30" font-weight="bold">{n}</text><text x="{x}" y="72" font-size="16" fill="#c6bdfa">{label}</text>')
colors=['#282642','#504290','#7859de','#a78bfa','#5ce8ce']
# Synchronize color changes with the distance traveled along the snake path.
width, step, rows = 827, 16, 7
distance = rows * width + (rows - 1) * step

def arrival(row, col):
    x = col * 15.9
    return (row * (width + step) + (x if row % 2 == 0 else width - x)) / distance

for date,i,l in days:
    row,col=map(int,i.split('-')[-2:])
    tick=max(.00001, arrival(row,col))
    eat=f'<animate attributeName="fill" values="{colors[int(l)]};#282642;{colors[int(l)]}" keyTimes="0;{tick:.5f};1" calcMode="discrete" dur="34s" repeatCount="indefinite"/>' if int(l) else ''
    svg.append(f'<rect x="{30+col*15.9}" y="{93+row*16}" width="13" height="13" rx="3" fill="{colors[int(l)]}">{eat}</rect>')
path='M36 99'+''.join((f'H{36+width}' if r%2==0 else 'H36')+(f'v{step}' if r<rows-1 else '') for r in range(rows))

for k in reversed(range(9)):
    body='<rect x="-7" y="-7" width="14" height="14" rx="5" fill="#66f5d1"/><circle cx="3" cy="-3" r="1.6"/><circle cx="3" cy="3" r="1.6"/>' if not k else f'<rect x="-6" y="-6" width="12" height="12" rx="4" fill="#{["53d9c5","42bebf","34a2bc","478acb","6971db","805de1","904ee0","a748d6"][k-1]}"/>'
    svg.append(f'<g transform="translate(0 0)"><animateMotion dur="34s" begin="{k*.092}s" rotate="auto" repeatCount="indefinite" path="{path}"/>{body}</g>')
Path('activity.svg').write_text(''.join(svg)+'</g></svg>',encoding='utf8')
print(days[0],days[-1],sum(counts))
