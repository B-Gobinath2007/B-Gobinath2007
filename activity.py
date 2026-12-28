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
for x,n,label in [(30,sum(counts),'contributions'),(330,sum(map(bool,counts)),'active days'),(625,max(runs,default=0),'best streak · days')]:
    svg.append(f'<text x="{x}" y="48" font-size="30" font-weight="bold">{n}</text><text x="{x}" y="72" font-size="16" fill="#c6bdfa">{label}</text>')
colors=['#282642','#504290','#7859de','#a78bfa','#5ce8ce']
for date,i,l in days:
    row,col=map(int,i.split('-')[-2:])
    svg.append(f'<rect x="{30+col*15.9}" y="{93+row*16}" width="13" height="13" rx="3" fill="{colors[int(l)]}"/>')
path='M36 99'+''.join(('H863' if r%2==0 else 'H36')+('v16' if r<6 else '') for r in range(7))
for k in reversed(range(8)):
    svg.append(f'<circle r="{7-k*.5}" fill="#faffff" opacity="{1-k*.1}"><animateMotion dur="34s" begin="{-1+k*.085}s" repeatCount="indefinite" path="{path}"/></circle>')
Path('activity.svg').write_text(''.join(svg)+'</g></svg>',encoding='utf8')
print(days[0],days[-1],sum(counts))
