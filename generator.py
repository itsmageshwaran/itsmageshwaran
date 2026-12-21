from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET
import re, math
ROOT=Path(__file__).resolve().parent
OUT=ROOT/"assets"
USER="itsmageshwaran"
NAME="Mageshwaran T"
REV="2026.12.21"
SOC="MT-AI-SOC"
METRICS=[("PUBLIC REPOS","41"),("NONEMPTY REPOS","38"),("FEATURED MODULES","4"),("REPO SIZE / KB","383,313")]
PROJECTS=[
 ("dsa-ai-coach","DSA AI Coach","AI EDUCATION","Personalized DSA paths, executable practice","and Socratic tutoring with career roadmaps.","Python · React · FastAPI","DSA-AI-COACH"),
 ("opspilot","OpsPilot","AI OPERATIONS","Correlates incidents and diagnoses root causes;","safety-gated automation verifies recovery.","Python · React · FastAPI","OPSPILOT"),
 ("antarctic","Antarctic AI Navigation","MARITIME AI","Predicts iceberg movement and supports","safer polar route planning and navigation.","ML · Geospatial · Routing","SIH_2026"),
 ("toppermind","TopperMind","AGENTIC AI","Teach-back exam coaching with retrieval,","agent roles, feedback and progress tracking.","Python · Gradio · RAG","TopperMind-Teach-Back-Arena"),
]
THEMES={
 "light": dict(bg="#F5F5F2",surface="#FFFFFF",ink="#16211B",sub="#3D4F45",edge="#1C4F38",soft="#CBD6CF",gold="#B87D14",pad="#D49B1A",trace="#1C6B4A",cyan="#0D6975",grid="#DDE4DF",chip="#18241E",chip_inner="#22332B",sig="#1C6B4A",etched="#F2F7F4",goldtext="#80600C"),
 "dark": dict(bg="#0B1F17",surface="#102B20",ink="#F2F7F4",sub="#B6D4C5",edge="#E5B84B",soft="#325B46",gold="#E5B84B",pad="#E5B84B",trace="#34D399",cyan="#38BDF8",grid="#193D2E",chip="#06130E",chip_inner="#0C2219",sig="#34D399",etched="#F2F7F4",goldtext="#E5B84B"),
}
FONT="Consolas, Liberation Mono, monospace"
SANS="Segoe UI, Arial, sans-serif"
def esc(s):return escape(str(s),{'"':'&quot;'})
def tx(x,y,s,size=12,fill=None,bold=False,anchor="start",sans=False):
 return f'<text x="{x}" y="{y}" font-family="{SANS if sans else FONT}" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{anchor}" fill="{fill or p["ink"]}">{esc(s)}</text>'
def rect(x,y,w,h,c,stroke=None,rx=0,sw=1):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}"'+(f' stroke="{stroke}" stroke-width="{sw}"' if stroke else '')+'/>'
def line(x,y,X,Y,c,dash="",width=1):
 return f'<line x1="{x}" y1="{y}" x2="{X}" y2="{Y}" stroke="{c}" stroke-width="{width}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def circ(x,y,r,c,stroke=None,sw=1):
 return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"'+(f' stroke="{stroke}" stroke-width="{sw}"' if stroke else '')+'/>'
def path(d,fill="none",stroke=None,sw=1,extra=""):
 return f'<path d="{d}" fill="{fill}"'+(f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if stroke else '')+f' {extra}/>'
def svg(w,h,title,body):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}"><title>{esc(title)}</title>{body}</svg>'
def via(x,y,r=3.5,square=False):
 return (rect(x-r,y-r,r*2,r*2,p["pad"],p["gold"],.5) if square else circ(x,y,r,p["pad"],p["gold"],.6))+circ(x,y,r*.43,p["bg"],p["gold"],.4)
def mounting(x,y):
 return circ(x,y,9,"none",p["soft"],.9)+circ(x,y,7,p["pad"],p["gold"],.7)+circ(x,y,3.4,p["bg"],p["soft"],.7)+"".join(circ(x+a,y+b,.9,p["pad"]) for a in (-7,7) for b in (-7,7))
def board(w,h,large=False):
 return f'<defs><pattern id="ground" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="8" cy="8" r=".7" fill="{p["grid"]}"/></pattern></defs>'+rect(.8,.8,w-1.6,h-1.6,p["bg"],p["edge"],5,1.5)+rect(8,8,w-16,h-16,"url(#ground)",p["soft"],3,.8)+("".join(mounting(x,y) for x in (18,w-18) for y in (18,h-18)) if large else "")
def traces():
 routes=["M35 51H428L453 76H578L595 93H620","M35 56H422L447 81H573L590 98H620","M512 153H569L586 136H620","M512 160H572L596 136","M746 92H774L793 73H813","M746 107H787L801 121H813","M746 149H777L802 174H813","M746 157H767L792 182H813","M648 195V207L638 217H605","M710 195V208L723 221H790"]
 body="".join(path(d,stroke=p["soft"],sw=1.4) for d in routes)
 body+="".join(via(x,y,2.7) for x,y in [(35,51),(35,56),(512,153),(512,160),(813,73),(813,121),(813,174),(813,182),(605,217),(790,221)])
 for d in (routes[0],routes[2],routes[4],routes[6],routes[8]):
  body+=path(d,stroke=p["pad"],sw=2,extra='class="pulse" stroke-dasharray="12 180"')
 return body
def passive(x,y,label,value,capacitor=False):
 return tx(x+12,y-5,label,8,p["sub"],True,"middle")+rect(x-2,y-2,28,14,"none",p["soft"],1)+rect(x,y,6,10,p["pad"],p["gold"],1)+rect(x+18,y,6,10,p["pad"],p["gold"],1)+rect(x+5,y+1,14,8,p["cyan"] if capacitor else p["chip"],None,1)+tx(x+12,y+20,value,8,p["sub"],False,"middle")
def qfp():
 # 8 leads per side: QFP-32 with plated toes and bent lead shoulders.
 x,y,w,h=632,86,112,100
 htm=""
 for i in range(8):
  px=x+14+i*12; py=y+11+i*11
  for yy in (y-15,y+h):
   htm+=rect(px-2.3,yy,4.6,15,p["pad"],p["gold"],.7,.5)+rect(px-3,yy+(0 if yy<y else 12),6,3,p["gold"],None,.5)
  for xx in (x-15,x+w):
   htm+=rect(xx,py-2.3,15,4.6,p["pad"],p["gold"],.7,.5)+rect(xx+(0 if xx<x else 12),py-3,3,6,p["gold"],None,.5)
 htm+=path(f"M{x-21} {y-10}v-11h11 M{x+w+10} {y-21}h11v11 M{x-21} {y+h+10}v11h11 M{x+w+10} {y+h+21}h11v-11",stroke=p["edge"])
 htm+=path(f"M{x+9} {y}H{x+w}V{y+h}H{x}V{y+9}Z",p["chip"],p["gold"],1.4)+rect(x+7,y+7,w-14,h-14,p["chip_inner"],"#53604A",2,.7)
 htm+=circ(x+15,y+15,3.4,"#E5B84B")+tx(x+25,y+18,"PIN 1",8,"#B6D4C5",True)
 htm+=tx(x+w/2,y+42,"U1 · "+SOC,12,"#E5B84B",True,"middle")+tx(x+w/2,y+58,USER,9,"#F2F7F4",True,"middle")+tx(x+w/2,y+73,"QFP-32",9,"#B6D4C5",True,"middle")+tx(x+w/2,y+86,"REV "+REV[2:],8,"#B6D4C5",False,"middle")
 return htm
def hero():
 h=board(846,300,True)
 h+='<style>@media (prefers-reduced-motion: no-preference) { @keyframes signal { from { stroke-dashoffset:192; } to { stroke-dashoffset:0; } } @keyframes power { 0%,100% { opacity:1; } 50% { opacity:.45; } } .pulse { animation:signal 4.8s linear infinite; } .power { animation:power 3.2s ease-in-out infinite; } } @media (prefers-reduced-motion: reduce) { .pulse,.power { animation:none; } }</style>'
 h+=traces()+rect(33,11,780,27,p["bg"],None,2)+tx(40,28,"REV "+REV+" // PCB-846 · ENIG GOLD",11,p["goldtext"],True)+tx(593,28,"FR-4 / 4L",10,p["sub"],True,"end")
 h+=f'<circle class="power" cx="615" cy="24" r="4" fill="{p["sig"]}"/>'+tx(626,28,"3V3 PWR",10,p["sub"],True)+tx(803,28,"HW / SW",10,p["goldtext"],True,"end")+line(32,39,814,39,p["soft"])
 h+=rect(41,64,500,126,p["bg"],None,3)+tx(43,79,"SILKSCREEN // ENGINEERING PROFILE",10,p["trace"],True)
 h+=tx(41,118,NAME.upper(),35,p["ink"],True)+rect(43,130,162,22,p["surface"],p["soft"],3)+tx(53,145,"@"+USER,12,p["trace"],True)
 h+=tx(43,172,"AI Developer · Full Stack Engineer",16,p["ink"],True,sans=True)+tx(43,191,"Building intelligent systems and dependable software.",13,p["sub"],False,sans=True)
 h+=rect(42,201,489,25,p["surface"],p["soft"],2)+tx(51,217,"BUS  //  PYTHON · TYPESCRIPT · REACT · FASTAPI",11,p["ink"],True)
 h+=qfp()+passive(571,112,"R01","10K")+passive(773,135,"C02","100n",True)+tx(582,190,"VCC",9,p["trace"],True,"middle")+path("M582 180v-7m-4 4 4-4 4 4",stroke=p["trace"],sw=1.3)+tx(780,204,"GND",9,p["sub"],True,"middle")+path("M780 184v7m-7 0h14m-5 3h10m-2 3h4",stroke=p["trace"],sw=1.2)
 h+=rect(32,234,782,45,p["surface"],p["soft"],3)
 for i,(lab,value) in enumerate(METRICS):
  x=43+i*195; h+=via(x+3,249,4.4,i==0)+tx(x+15,250,f"PIN {i+1:02d} / {lab}",9,p["sub"],True)+tx(x+15,270,value,19,p["ink"],True)
  if i<3:h+=line(x+181,241,x+181,272,p["soft"],"2 3")
 return svg(846,300,NAME+" · solder mask PCB engineering profile",h)
def button(i,label):
 w=max(145,len(label)*7+83); h=rect(1,1,w-2,28,p["surface"],p["edge"],3,1.2)
 for j in range(3):h+=rect(2,4+j*8,20,5,p["pad"],p["gold"],.8,.4)
 h+=via(30,7,2)+via(30,23,2)+line(38,5,38,25,p["soft"])+tx(45,19,f"J{i+1}",11,p["goldtext"],True)+tx(67,19,label,11,p["ink"],True)+tx(w-10,19,"↗",11,p["trace"],True,"end")
 return svg(w,30,label,h)
def section(i,title,right):
 h=rect(1,1,844,38,p["bg"],p["edge"],4,1.2)
 h+=via(17,14,4)+via(17,26,4)+path("M24 14H40L48 22H71M24 26H36L48 14H71",stroke=p["gold"],sw=1.8)+via(72,14,2.6)+via(72,22,2.6)+tx(87,25,f"BUS {i+1:02d} // "+title,13,p["ink"],True)
 h+=tx(786,25,right,10,p["sub"],True,"end")+path("M796 14h14l8 8h9 M796 26h14l8-8h9",stroke=p["trace"],sw=1.5)+via(829,18,3)+via(829,22,3)
 return svg(846,40,title,h)
def card(i,proj):
 _,name,tag,d1,d2,stack,_=proj
 h=board(417,196)+''.join(via(x,y,4.6) for x in (14,403) for y in (14,182))
 # Six gull-wing leads on each long side. Inner footprint is raised above solder mask.
 for j in range(6):
  y=43+j*16
  h+=rect(8,y,25,5,p["pad"],p["gold"],.6,.4)+rect(384,y,25,5,p["pad"],p["gold"],.6,.4)
  h+=rect(7,y-.5,8,6,p["gold"],None,.5)+rect(402,y-.5,8,6,p["gold"],None,.5)
 h+=rect(29,32,359,112,p["surface"],p["edge"],3,1.1)
 h+=circ(40,43,3.1,p["pad"])+tx(49,46,f"U{i+1} / {tag}",9.5,p["trace"],True)+tx(375,46,"IC-12",9,p["sub"],True,"end")
 h+=line(42,53,375,53,p["soft"])+tx(42,79,name,21,p["ink"],True,sans=True)+tx(42,105,d1,12.4,p["sub"],False,sans=True)+tx(42,124,d2,12.4,p["sub"],False,sans=True)
 h+=rect(23,151,371,34,p["surface"],p["soft"],3)+via(35,168,4)+tx(47,172,f"TP{i+1} // "+stack,10,p["ink"],True)+tx(383,172,"OPEN ↗",10,p["trace"],True,"end")
 return svg(417,196,name,h)
def picture(key,alt,width=None):
 return f'<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/{key}-dark.svg"><img src="./assets/{key}-light.svg" alt="{esc(alt)}" '+(f'width="{width}"' if width else 'height="30"')+'></picture>'
def link(url,content):return f'<a href="{url}">{content}</a>'
def main():
 global p
 OUT.mkdir(exist_ok=True)
 buttons=[("github","GitHub",f"https://github.com/{USER}"),("linkedin","LinkedIn",f"https://www.linkedin.com/in/{USER}"),("flagship","DSA AI Coach",f"https://github.com/{USER}/DSA-AI-COACH"),("repos","41 public repos",f"https://github.com/{USER}?tab=repositories")]
 for mode,p in THEMES.items():
  assets={"hero":hero(),"sec-work":section(0,"IC MODULES","U1–U4 / PROJECTS"),"sec-activity":section(1,"CLOCK & COMMITS","STACK / ACTIVITY")}
  for i,(key,label,_) in enumerate(buttons):assets["btn-"+key]=button(i,label)
  for i,proj in enumerate(PROJECTS):assets["card-"+proj[0]]=card(i,proj)
  for key,data in assets.items():(OUT/f"{key}-{mode}.svg").write_text(data,encoding="utf-8")
 readme=f'<p align="center">{picture("hero",NAME+" — AI developer and full stack engineer; 41 public repos, 38 nonempty, 4 featured, 383313 KB combined public repo size","100%")}</p>\n\n<p align="center">'+ " ".join(link(url,picture("btn-"+key,label)) for key,label,url in buttons)+'</p>\n\n'
 readme+=f'<p>{picture("sec-work","IC modules — selected systems","100%")}</p>\n\n'
 for n in range(0,len(PROJECTS),2):
  readme+='<p align="center">'+ "&nbsp;".join(link(f"https://github.com/{USER}/{proj[-1]}",picture("card-"+proj[0],proj[1]+" — "+proj[3]+" "+proj[4],"49%")) for proj in PROJECTS[n:n+2])+'</p>\n'
 readme+=f'\n<p>{picture("sec-activity","Clock & commits — skills and activity","100%")}</p>\n\n'
 readme+="""<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/pcb-activity-dark.svg"><img src="./assets/pcb-activity-light.svg" alt="PCB activity heatmap, commit graph, and streak figures" width="100%"></picture></p>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/pcb-snake-dark.svg"><img src="./assets/pcb-snake-light.svg" alt="Animated PCB contribution snake" width="100%"></picture></p>

<sub>Activity is refreshed daily by the <a href="https://github.com/itsmageshwaran/itsmageshwaran/actions/workflows/pcb-activity.yml">PCB Activity Monitor</a>. Until the first successful sync, the charts show recent commit records from the four featured repositories (all authors), not account-wide contributions. Streaks are shown only after account-wide data is available.</sub>

### Engineering profile

B.Tech Computer Science & Engineering · AI & Future Technologies  
SRM University AP · 2024–2028 · CGPA: 9.5

Building applied AI systems, autonomous agents, full-stack platforms, and dependable infrastructure. Exploring AI-powered cybersecurity and real-world optimization.

### Technical bus

| Channel | Toolkit |
| :--- | :--- |
| AI & ML | Python · PyTorch · Scikit-learn · TensorFlow · RAG · AI agents |
| Full stack | TypeScript · JavaScript · React · Next.js · Node.js · FastAPI |
| Infrastructure | PostgreSQL · MongoDB · Redis · SQLite · Docker · Git |
| Engineering | Java · C++ · REST APIs · Testing · System design |

### Clock & commits

[GitHub contribution activity](https://github.com/itsmageshwaran#contribution-activity) · [Daily LeetCode practice](https://github.com/itsmageshwaran/daily-leetcode-practice)

> PCB metrics are a snapshot of the connected GitHub account on 21 December 2026. PIN 01: public repositories (41). PIN 02: public repositories with reported size above zero (38). PIN 03: selected public project modules (4). PIN 04: sum of GitHub's reported size field for all public repositories (383,313 KB). Stars, followers and account-wide language rankings were not available from this connection. Electronic markings are visual design elements, not hardware specifications.

**Mageshwaran T** · [LinkedIn](https://www.linkedin.com/in/itsmageshwaran)
"""
 (ROOT/"README.md").write_text(readme,encoding="utf-8")
 forbidden=re.compile(r"Furina-he|NeverGiveUp|cloudlink|openpet|myfurina|blessc\.com",re.I)
 for f in OUT.glob("*.svg"):
  data=f.read_text(encoding="utf-8"); root=ET.fromstring(data)
  for el in root.iter():
   assert el.tag.split("}")[-1]!="script"
   assert not any(k.split("}")[-1].lower().startswith("on") for k in el.attrib)
   if el.tag.split("}")[-1]=="image": assert not any(v.startswith(("http:","https:")) for k,v in el.attrib.items() if k.endswith("href"))
  assert "@keyframes" not in data or ("@media (prefers-reduced-motion: no-preference)" in data and "@media (prefers-reduced-motion: reduce)" in data)
  assert not forbidden.search(data)
 assert not forbidden.search(readme)
 assert all((ROOT/x).exists() for x in re.findall(r'\./(assets/[^" ]+)',readme))
 print("Validated",len(list(OUT.glob('*.svg'))),"SVGs and README links")
if __name__=="__main__":main()
