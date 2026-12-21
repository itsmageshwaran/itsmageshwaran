from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET
import re, hashlib, random, urllib.request, io
from PIL import Image
ROOT = Path(__file__).resolve().parent
OUT = ROOT / "assets" / "transit-v2"
USER = "itsmageshwaran"
NAME = "Mageshwaran T"
AVATAR = "https://avatars.githubusercontent.com/u/180925799?v=4&s=96"
REPOS = 41
MILES = "1675"
PROJECTS = [
 ("dsa-ai-coach","DSA AI Coach","AI EDUCATION","Personalized DSA learning paths, executable","coding practice and Socratic AI tutoring.","Python · React · FastAPI","DSA-AI-COACH"),
 ("opspilot","OpsPilot","AI OPERATIONS","Correlates infrastructure incidents, diagnoses","root causes and gates automated recovery.","Python · React · FastAPI","OPSPILOT"),
 ("antarctic","Antarctic AI Navigation","MARITIME AI","Predicts iceberg movement and supports","safer route planning for polar navigation.","ML · Geospatial · Routing","SIH_2026"),
 ("toppermind","TopperMind","AGENTIC AI","Teach-back exam coaching with grounded","retrieval, agent roles and progress tracking.","Python · Gradio · RAG","TopperMind-Teach-Back-Arena"),
]
THEMES={
 "light": ("#FAF6EE","#FFFDF9","#15171A","#444952","#D8D0C2","#D93829","#1B56B5","#168052","#C98212","#EFE9DC"),
 "dark": ("#111317","#181B21","#F4F1EA","#B9B5AC","#363B46","#F59E0B","#60A5FA","#34D399","#FB7185","#0D0F13"),
}
FONT="Consolas, Liberation Mono, monospace"
SANS="Segoe UI, Arial, sans-serif"
def esc(s): return escape(str(s), {'"':'&quot;'})
def tx(x,y,s,size=12,fill=None,bold=False,anchor="start",sans=False):
 return f'<text x="{x}" y="{y}" fill="{fill or ink}" font-family="{SANS if sans else FONT}" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{anchor}">{esc(s)}</text>'
def rect(x,y,w,h,c,stroke=None,rx=0):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}"'+(f' stroke="{stroke}"' if stroke else '')+'/>'
def line(x,y,X,Y,c,dash="",width=1):
 return f'<line x1="{x}" y1="{y}" x2="{X}" y2="{Y}" stroke="{c}" stroke-width="{width}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def circ(x,y,r,c,stroke=None):
 return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"'+(f' stroke="{stroke}" stroke-width="2"' if stroke else '')+'/>'
def path(d,fill,stroke=None):
 return f'<path d="{d}" fill="{fill}"'+(f' stroke="{stroke}" stroke-width="1.4"' if stroke else '')+'/>'
def svg(w,h,title,body):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}"><title>{esc(title)}</title>{body}</svg>'
def barcode(x,y,w,h):
 rng=random.Random(int(hashlib.sha256(USER.encode()).hexdigest()[:8],16)); ds=[]; i=0
 while i<w-4:
  n=rng.randint(1,4); ds.append(f'M{x+i} {y}h{n}v{h}h-{n}z'); i+=n+rng.randint(1,3)
 return f'<path shape-rendering="crispEdges" fill="{ink}" d="{"".join(ds)}"/>'
def photo():
 try:
  local=ROOT/"avatar.png"
  if local.exists(): im=Image.open(local)
  else:
   req=urllib.request.Request(AVATAR,headers={"User-Agent":"profile-svg-generator"})
   im=Image.open(io.BytesIO(urllib.request.urlopen(req,timeout=8).read()))
  im=im.convert("RGB").resize((24,24),Image.Resampling.LANCZOS).quantize(colors=28)
  palette=im.getpalette(); groups={}
  for y in range(24):
   for x in range(24):
    k=im.getpixel((x,y)); c="#%02x%02x%02x"%tuple(palette[k*3:k*3+3])
    groups.setdefault(c,[]).append(f"M{678+x*4} {81+y*4}h4v4h-4z")
  return "".join(f'<path shape-rendering="crispEdges" fill="{c}" d="{"".join(ds)}"/>' for c,ds in groups.items()),True
 except Exception as e:
  print("Avatar unavailable:",str(e))
  # A 24-by-24 themed geometric MT identity mark.
  grid=["000000000000000000000000"]*24
  glyphs={"M":["10001","11011","10101","10001","10001"],"T":["11111","00100","00100","00100","00100"]}
  ds=[]
  for k,ch in enumerate("MT"):
   for yy,row in enumerate(glyphs[ch]):
    for xx,v in enumerate(row):
     if v=="1": ds.append(f"M{678+(2+k*12+xx*2)*4} {81+(7+yy*2)*4}h8v8h-8z")
  return f'<path shape-rendering="crispEdges" fill="{accent}" d="{"".join(ds)}"/>',False
def palette(mode):
 global bg,surface,ink,sub,border,accent,blue,green,ochre,flap
 bg,surface,ink,sub,border,accent,blue,green,ochre,flap=THEMES[mode]
def fg(mode,i): return "#111317" if mode=="dark" or i==3 else "#FFFFFF"
GARDEN = {
  "light": "<g aria-hidden=\"true\"><style>@media (prefers-reduced-motion: no-preference){@keyframes gardenGrow{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes gardenBloom{0%{opacity:0;transform:scale(.55)}100%{opacity:1;transform:scale(1)}}.garden-vine{stroke-dasharray:1;animation:gardenGrow 2.2s ease-out both}.garden-bloom{transform-box:fill-box;transform-origin:center;animation:gardenBloom 1s .8s both}}@media (prefers-reduced-motion: reduce){.garden-vine,.garden-bloom{animation:none}}</style><path class=\"garden-vine\" pathLength=\"1\" d=\"M289 169C330 179 346 157 382 158S441 176 470 153S528 151 570 166\" fill=\"none\" stroke=\"#168052\" stroke-width=\"1.7\" stroke-linecap=\"round\"/><path class=\"garden-vine\" pathLength=\"1\" d=\"M393 161C404 147 420 143 433 152\" fill=\"none\" stroke=\"#168052\" stroke-width=\"1.7\" stroke-linecap=\"round\"/><path class=\"garden-vine\" pathLength=\"1\" d=\"M470 153C482 144 511 143 531 155\" fill=\"none\" stroke=\"#168052\" stroke-width=\"1.7\" stroke-linecap=\"round\"/><path class=\"garden-vine\" pathLength=\"1\" d=\"M328 171C337 157 347 150 358 151\" fill=\"none\" stroke=\"#168052\" stroke-width=\"1.7\" stroke-linecap=\"round\"/><g class=\"garden-bloom\"><g transform=\"translate(315 171) rotate(-40)\"><path d=\"M0 0Q6.5 -6.5 13 0Q6.5 5.2 0 0\" fill=\"#168052\"/></g><g transform=\"translate(346 159) rotate(145)\"><path d=\"M0 0Q5.5 -5.5 11 0Q5.5 4.4 0 0\" fill=\"#168052\"/></g><g transform=\"translate(373 159) rotate(-40)\"><path d=\"M0 0Q7.5 -7.5 15 0Q7.5 6 0 0\" fill=\"#168052\"/></g><g transform=\"translate(406 162) rotate(40)\"><path d=\"M0 0Q6.5 -6.5 13 0Q6.5 5.2 0 0\" fill=\"#168052\"/></g><g transform=\"translate(445 166) rotate(-50)\"><path d=\"M0 0Q6.5 -6.5 13 0Q6.5 5.2 0 0\" fill=\"#168052\"/></g><g transform=\"translate(480 151) rotate(-35)\"><path d=\"M0 0Q5.5 -5.5 11 0Q5.5 4.4 0 0\" fill=\"#168052\"/></g><g transform=\"translate(512 151) rotate(25)\"><path d=\"M0 0Q6 -6 12 0Q6 4.800000000000001 0 0\" fill=\"#168052\"/></g><g transform=\"translate(547 156) rotate(40)\"><path d=\"M0 0Q6.5 -6.5 13 0Q6.5 5.2 0 0\" fill=\"#168052\"/></g><g transform=\"translate(358 151)\"><ellipse cx=\"0\" cy=\"-2.9700000000000006\" rx=\"2.2680000000000002\" ry=\"3.5100000000000002\" transform=\"rotate(0)\" fill=\"#D93829\"/><ellipse cx=\"0\" cy=\"-2.9700000000000006\" rx=\"2.2680000000000002\" ry=\"3.5100000000000002\" transform=\"rotate(72)\" fill=\"#EB8790\"/><ellipse cx=\"0\" cy=\"-2.9700000000000006\" rx=\"2.2680000000000002\" ry=\"3.5100000000000002\" transform=\"rotate(144)\" fill=\"#D93829\"/><ellipse cx=\"0\" cy=\"-2.9700000000000006\" rx=\"2.2680000000000002\" ry=\"3.5100000000000002\" transform=\"rotate(216)\" fill=\"#EB8790\"/><ellipse cx=\"0\" cy=\"-2.9700000000000006\" rx=\"2.2680000000000002\" ry=\"3.5100000000000002\" transform=\"rotate(288)\" fill=\"#D93829\"/><circle r=\"1.5120000000000002\" fill=\"#C98212\"/></g><g transform=\"translate(433 152)\"><ellipse cx=\"0\" cy=\"-3.355\" rx=\"2.562\" ry=\"3.965\" transform=\"rotate(0)\" fill=\"#D93829\"/><ellipse cx=\"0\" cy=\"-3.355\" rx=\"2.562\" ry=\"3.965\" transform=\"rotate(72)\" fill=\"#EB8790\"/><ellipse cx=\"0\" cy=\"-3.355\" rx=\"2.562\" ry=\"3.965\" transform=\"rotate(144)\" fill=\"#D93829\"/><ellipse cx=\"0\" cy=\"-3.355\" rx=\"2.562\" ry=\"3.965\" transform=\"rotate(216)\" fill=\"#EB8790\"/><ellipse cx=\"0\" cy=\"-3.355\" rx=\"2.562\" ry=\"3.965\" transform=\"rotate(288)\" fill=\"#D93829\"/><circle r=\"1.708\" fill=\"#C98212\"/></g><g transform=\"translate(469 153)\"><ellipse cx=\"0\" cy=\"-4.785\" rx=\"3.6539999999999995\" ry=\"5.654999999999999\" transform=\"rotate(0)\" fill=\"#D93829\"/><ellipse cx=\"0\" cy=\"-4.785\" rx=\"3.6539999999999995\" ry=\"5.654999999999999\" transform=\"rotate(72)\" fill=\"#EB8790\"/><ellipse cx=\"0\" cy=\"-4.785\" rx=\"3.6539999999999995\" ry=\"5.654999999999999\" transform=\"rotate(144)\" fill=\"#D93829\"/><ellipse cx=\"0\" cy=\"-4.785\" rx=\"3.6539999999999995\" ry=\"5.654999999999999\" transform=\"rotate(216)\" fill=\"#EB8790\"/><ellipse cx=\"0\" cy=\"-4.785\" rx=\"3.6539999999999995\" ry=\"5.654999999999999\" transform=\"rotate(288)\" fill=\"#D93829\"/><circle r=\"2.436\" fill=\"#C98212\"/></g><g transform=\"translate(531 155)\"><ellipse cx=\"0\" cy=\"-3.2450000000000006\" rx=\"2.478\" ry=\"3.8350000000000004\" transform=\"rotate(0)\" fill=\"#D93829\"/><ellipse cx=\"0\" cy=\"-3.2450000000000006\" rx=\"2.478\" ry=\"3.8350000000000004\" transform=\"rotate(72)\" fill=\"#EB8790\"/><ellipse cx=\"0\" cy=\"-3.2450000000000006\" rx=\"2.478\" ry=\"3.8350000000000004\" transform=\"rotate(144)\" fill=\"#D93829\"/><ellipse cx=\"0\" cy=\"-3.2450000000000006\" rx=\"2.478\" ry=\"3.8350000000000004\" transform=\"rotate(216)\" fill=\"#EB8790\"/><ellipse cx=\"0\" cy=\"-3.2450000000000006\" rx=\"2.478\" ry=\"3.8350000000000004\" transform=\"rotate(288)\" fill=\"#D93829\"/><circle r=\"1.6520000000000004\" fill=\"#C98212\"/></g><g transform=\"translate(570 166)\"><ellipse cx=\"0\" cy=\"-3.8500000000000005\" rx=\"2.94\" ry=\"4.55\" transform=\"rotate(0)\" fill=\"#D93829\"/><ellipse cx=\"0\" cy=\"-3.8500000000000005\" rx=\"2.94\" ry=\"4.55\" transform=\"rotate(72)\" fill=\"#EB8790\"/><ellipse cx=\"0\" cy=\"-3.8500000000000005\" rx=\"2.94\" ry=\"4.55\" transform=\"rotate(144)\" fill=\"#D93829\"/><ellipse cx=\"0\" cy=\"-3.8500000000000005\" rx=\"2.94\" ry=\"4.55\" transform=\"rotate(216)\" fill=\"#EB8790\"/><ellipse cx=\"0\" cy=\"-3.8500000000000005\" rx=\"2.94\" ry=\"4.55\" transform=\"rotate(288)\" fill=\"#D93829\"/><circle r=\"1.9600000000000002\" fill=\"#C98212\"/></g></g></g>",
  "dark": "<g aria-hidden=\"true\"><style>@media (prefers-reduced-motion: no-preference){@keyframes gardenGrow{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes gardenBloom{0%{opacity:0;transform:scale(.55)}100%{opacity:1;transform:scale(1)}}.garden-vine{stroke-dasharray:1;animation:gardenGrow 2.2s ease-out both}.garden-bloom{transform-box:fill-box;transform-origin:center;animation:gardenBloom 1s .8s both}}@media (prefers-reduced-motion: reduce){.garden-vine,.garden-bloom{animation:none}}</style><path class=\"garden-vine\" pathLength=\"1\" d=\"M289 169C330 179 346 157 382 158S441 176 470 153S528 151 570 166\" fill=\"none\" stroke=\"#34D399\" stroke-width=\"1.7\" stroke-linecap=\"round\"/><path class=\"garden-vine\" pathLength=\"1\" d=\"M393 161C404 147 420 143 433 152\" fill=\"none\" stroke=\"#34D399\" stroke-width=\"1.7\" stroke-linecap=\"round\"/><path class=\"garden-vine\" pathLength=\"1\" d=\"M470 153C482 144 511 143 531 155\" fill=\"none\" stroke=\"#34D399\" stroke-width=\"1.7\" stroke-linecap=\"round\"/><path class=\"garden-vine\" pathLength=\"1\" d=\"M328 171C337 157 347 150 358 151\" fill=\"none\" stroke=\"#34D399\" stroke-width=\"1.7\" stroke-linecap=\"round\"/><g class=\"garden-bloom\"><g transform=\"translate(315 171) rotate(-40)\"><path d=\"M0 0Q6.5 -6.5 13 0Q6.5 5.2 0 0\" fill=\"#34D399\"/></g><g transform=\"translate(346 159) rotate(145)\"><path d=\"M0 0Q5.5 -5.5 11 0Q5.5 4.4 0 0\" fill=\"#34D399\"/></g><g transform=\"translate(373 159) rotate(-40)\"><path d=\"M0 0Q7.5 -7.5 15 0Q7.5 6 0 0\" fill=\"#34D399\"/></g><g transform=\"translate(406 162) rotate(40)\"><path d=\"M0 0Q6.5 -6.5 13 0Q6.5 5.2 0 0\" fill=\"#34D399\"/></g><g transform=\"translate(445 166) rotate(-50)\"><path d=\"M0 0Q6.5 -6.5 13 0Q6.5 5.2 0 0\" fill=\"#34D399\"/></g><g transform=\"translate(480 151) rotate(-35)\"><path d=\"M0 0Q5.5 -5.5 11 0Q5.5 4.4 0 0\" fill=\"#34D399\"/></g><g transform=\"translate(512 151) rotate(25)\"><path d=\"M0 0Q6 -6 12 0Q6 4.800000000000001 0 0\" fill=\"#34D399\"/></g><g transform=\"translate(547 156) rotate(40)\"><path d=\"M0 0Q6.5 -6.5 13 0Q6.5 5.2 0 0\" fill=\"#34D399\"/></g><g transform=\"translate(358 151)\"><ellipse cx=\"0\" cy=\"-2.9700000000000006\" rx=\"2.2680000000000002\" ry=\"3.5100000000000002\" transform=\"rotate(0)\" fill=\"#FB7185\"/><ellipse cx=\"0\" cy=\"-2.9700000000000006\" rx=\"2.2680000000000002\" ry=\"3.5100000000000002\" transform=\"rotate(72)\" fill=\"#FDA4AF\"/><ellipse cx=\"0\" cy=\"-2.9700000000000006\" rx=\"2.2680000000000002\" ry=\"3.5100000000000002\" transform=\"rotate(144)\" fill=\"#FB7185\"/><ellipse cx=\"0\" cy=\"-2.9700000000000006\" rx=\"2.2680000000000002\" ry=\"3.5100000000000002\" transform=\"rotate(216)\" fill=\"#FDA4AF\"/><ellipse cx=\"0\" cy=\"-2.9700000000000006\" rx=\"2.2680000000000002\" ry=\"3.5100000000000002\" transform=\"rotate(288)\" fill=\"#FB7185\"/><circle r=\"1.5120000000000002\" fill=\"#FBBF24\"/></g><g transform=\"translate(433 152)\"><ellipse cx=\"0\" cy=\"-3.355\" rx=\"2.562\" ry=\"3.965\" transform=\"rotate(0)\" fill=\"#FB7185\"/><ellipse cx=\"0\" cy=\"-3.355\" rx=\"2.562\" ry=\"3.965\" transform=\"rotate(72)\" fill=\"#FDA4AF\"/><ellipse cx=\"0\" cy=\"-3.355\" rx=\"2.562\" ry=\"3.965\" transform=\"rotate(144)\" fill=\"#FB7185\"/><ellipse cx=\"0\" cy=\"-3.355\" rx=\"2.562\" ry=\"3.965\" transform=\"rotate(216)\" fill=\"#FDA4AF\"/><ellipse cx=\"0\" cy=\"-3.355\" rx=\"2.562\" ry=\"3.965\" transform=\"rotate(288)\" fill=\"#FB7185\"/><circle r=\"1.708\" fill=\"#FBBF24\"/></g><g transform=\"translate(469 153)\"><ellipse cx=\"0\" cy=\"-4.785\" rx=\"3.6539999999999995\" ry=\"5.654999999999999\" transform=\"rotate(0)\" fill=\"#FB7185\"/><ellipse cx=\"0\" cy=\"-4.785\" rx=\"3.6539999999999995\" ry=\"5.654999999999999\" transform=\"rotate(72)\" fill=\"#FDA4AF\"/><ellipse cx=\"0\" cy=\"-4.785\" rx=\"3.6539999999999995\" ry=\"5.654999999999999\" transform=\"rotate(144)\" fill=\"#FB7185\"/><ellipse cx=\"0\" cy=\"-4.785\" rx=\"3.6539999999999995\" ry=\"5.654999999999999\" transform=\"rotate(216)\" fill=\"#FDA4AF\"/><ellipse cx=\"0\" cy=\"-4.785\" rx=\"3.6539999999999995\" ry=\"5.654999999999999\" transform=\"rotate(288)\" fill=\"#FB7185\"/><circle r=\"2.436\" fill=\"#FBBF24\"/></g><g transform=\"translate(531 155)\"><ellipse cx=\"0\" cy=\"-3.2450000000000006\" rx=\"2.478\" ry=\"3.8350000000000004\" transform=\"rotate(0)\" fill=\"#FB7185\"/><ellipse cx=\"0\" cy=\"-3.2450000000000006\" rx=\"2.478\" ry=\"3.8350000000000004\" transform=\"rotate(72)\" fill=\"#FDA4AF\"/><ellipse cx=\"0\" cy=\"-3.2450000000000006\" rx=\"2.478\" ry=\"3.8350000000000004\" transform=\"rotate(144)\" fill=\"#FB7185\"/><ellipse cx=\"0\" cy=\"-3.2450000000000006\" rx=\"2.478\" ry=\"3.8350000000000004\" transform=\"rotate(216)\" fill=\"#FDA4AF\"/><ellipse cx=\"0\" cy=\"-3.2450000000000006\" rx=\"2.478\" ry=\"3.8350000000000004\" transform=\"rotate(288)\" fill=\"#FB7185\"/><circle r=\"1.6520000000000004\" fill=\"#FBBF24\"/></g><g transform=\"translate(570 166)\"><ellipse cx=\"0\" cy=\"-3.8500000000000005\" rx=\"2.94\" ry=\"4.55\" transform=\"rotate(0)\" fill=\"#FB7185\"/><ellipse cx=\"0\" cy=\"-3.8500000000000005\" rx=\"2.94\" ry=\"4.55\" transform=\"rotate(72)\" fill=\"#FDA4AF\"/><ellipse cx=\"0\" cy=\"-3.8500000000000005\" rx=\"2.94\" ry=\"4.55\" transform=\"rotate(144)\" fill=\"#FB7185\"/><ellipse cx=\"0\" cy=\"-3.8500000000000005\" rx=\"2.94\" ry=\"4.55\" transform=\"rotate(216)\" fill=\"#FDA4AF\"/><ellipse cx=\"0\" cy=\"-3.8500000000000005\" rx=\"2.94\" ry=\"4.55\" transform=\"rotate(288)\" fill=\"#FB7185\"/><circle r=\"1.9600000000000002\" fill=\"#FBBF24\"/></g></g></g>"
}

def hero(mode):
 d="M9 1H597a11 11 0 0 0 22 0H837Q845 1 845 9V291Q845 299 837 299H619a11 11 0 0 0-22 0H9Q1 299 1 291V9Q1 1 9 1Z"
 a,real=photo(); print(mode,"real portrait:",real)
 h=f'<defs><clipPath id="ticket"><path d="{d}"/></clipPath></defs><style>@media (prefers-reduced-motion: no-preference) {{ @keyframes boarding {{ 0%,100% {{ opacity:1; }} 50% {{ opacity:.4; }} }} .led {{ animation:boarding 2.8s ease-in-out infinite; }} }} @media (prefers-reduced-motion: reduce) {{ .led {{ animation:none; }} }}</style><g clip-path="url(#ticket)">'
 h+=rect(0,0,846,300,bg)+rect(608,0,238,300,flap)
 h+=rect(0,0,608,44,accent if mode=="light" else flap)+rect(608,0,238,44,blue if mode=="light" else flap)
 hc= "#fff" if mode=="light" else accent
 h+=rect(0,0,608,4,accent)+rect(608,0,238,4,blue)
 h+=tx(24,28,"BOARDING PASS  /  DEVELOPER EXPRESS",12,hc,True)+tx(587,28,"IND · 2026",10,hc,True,"end")+tx(726,28,"PASSENGER STUB",11,"#fff" if mode=="light" else blue,True,"middle")
 h+=tx(24,63,"ORIGIN / DEVELOPMENT",9,sub,True)+tx(242,63,"DEST / OPEN SOURCE",9,sub,True)
 h+=tx(24,101,"DEV",36,ink,True,sans=True)+tx(242,101,"OSS",36,ink,True,sans=True)
 h+=circ(116,86,4,bg,accent)+line(122,86,152,86,border,"4 3",2)+path("M151 85h17l-5-9h4l9 9h9q5 2 0 4h-9l-9 9h-4l5-9h-17z",accent)+line(190,86,222,86,border,"4 3",2)+circ(226,86,4,accent)
 h+=rect(464,65,122,26,surface,border,13)+f'<circle class="led" cx="480" cy="78" r="4" fill="{green}"/>'+tx(492,82,"BOARDING",11,green,True)
 h+=line(24,117,586,117,border)+tx(24,136,"PASSENGER / GITHUB",10,sub,True)+tx(586,136,"@"+USER,11,blue,True,"end")
 h+=tx(24,169,NAME.upper(),31,ink,True)+GARDEN[mode]+tx(24,193,"AI Developer · Full Stack Engineer · Intelligent Systems",14,sub,False,sans=True)
 for i,(label,value) in enumerate([("GATE / FLAGSHIPS","04"),("SEAT / PUBLIC REPOS",str(REPOS)),("CLASS / FOCUS","AI / FSE"),("MILES / CONTRIBS",MILES)]):
  x=24+i*143; h+=rect(x,216,132,60,surface,border,3)+tx(x+9,235,label,9,sub,True)+tx(x+9,262,value,21,accent if i==0 else ink,True)
  if mode=="dark": h+=line(x+1,248,x+131,248,border,"",.7)
 h+=tx(726,63,"PASSPORT / 24 × 24",10,sub,True,"middle")+rect(668,71,116,116,surface,border,4)+rect(678,81,96,96,bg,border)+a
 h+=f'<circle class="led" cx="772" cy="83" r="3" fill="{green}"/>'+tx(726,201,"GITHUB AVATAR" if real else "MT / ID EMBLEM",10,sub,True,"middle")
 h+=line(628,213,824,213,border,"3 3")+rect(624,220,204,46,surface,border,3)+barcode(630,225,192,36)+tx(726,282,"@"+USER,10,sub,True,"middle")
 h+=line(608,14,608,286,border,"4 4",1.6)+"</g>"+path(d,"none",border)
 return svg(846,300,NAME+" · developer boarding pass",h)
def button(mode,i,label):
 color=[accent,blue,green,ochre][i]; w=max(145,len(label)*7+71)
 d=f"M6 1H{w-6}Q{w-1} 1 {w-1} 6V11a4 4 0 0 0 0 8V24Q{w-1} 29 {w-6} 29H6Q1 29 1 24V6Q1 1 6 1Z"
 body=path(d,surface,border)+rect(6,5,33,20,color,rx=10)+tx(22,19,f"L{i+1}",10,fg(mode,i),True,"middle")+line(44,5,44,25,border,"2 2")+tx(51,19,label,11,ink,True)+tx(w-12,19,"↗",11,sub,True,"end")
 return svg(w,30,label,body)
def section(mode,i,title,right):
 color=[accent,blue][i]; body=rect(1,1,844,38,surface,border,5)+rect(2,34,842,4,color)+circ(24,18,12,color)+tx(24,22,f"L{i+1}",10,fg(mode,i),True,"middle")+path("M43 17h14l-5-5 2-2 9 8-9 8-2-2 5-5H43z",color)+tx(72,23,title,14,ink,True,sans=True)+tx(829,22,right,10,sub,True,"end")
 return svg(846,40,title,body)
def card(mode,i,p):
 _,name,tag,d1,d2,stack,_=p; color=[accent,blue,green,ochre][i]
 d="M7 1H410Q416 1 416 7V142a6 6 0 0 0 0 12V189Q416 195 410 195H7Q1 195 1 189V154a6 6 0 0 0 0-12V7Q1 1 7 1Z"
 body=f'<defs><clipPath id="card"><path d="{d}"/></clipPath></defs><g clip-path="url(#card)">'+rect(0,0,417,196,surface)+rect(0,0,417,44,flap)+rect(14,11,55,22,color,rx=11)+tx(41,26,f"ST-0{i+1}",10,fg(mode,i),True,"middle")
 body+=line(83,22,242,22,color,"",3)+circ(83,22,4,surface,color)+circ(162,22,6,surface,color)+circ(162,22,3,color)+circ(242,22,4,surface,color)+tx(401,26,tag,10,ink,True,"end")
 body+=tx(18,80,name,22,ink,True,sans=True)+tx(18,108,d1,13,sub,sans=True)+tx(18,128,d2,13,sub,sans=True)
 body+=rect(0,148,417,48,bg)+line(12,148,405,148,border,"4 3")+rect(18,167,6,6,color,rx=1)+tx(30,174,stack,11,sub,True)+barcode(315,163,24,15)+tx(400,174,"BOARD ↗",10,ink,True,"end")+"</g>"+path(d,"none",border)
 return svg(417,196,name,body)
def picture(key,alt,width=None):
 return f'<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/transit-v2/{key}-dark.svg"><img src="./assets/transit-v2/{key}-light.svg" alt="{esc(alt)}" '+(f'width="{width}"' if width else 'height="30"')+'></picture>'
def link(url,content):return f'<a href="{url}">{content}</a>'
def main():
 OUT.mkdir(parents=True, exist_ok=True)
 buttons=[("github","GitHub",f"https://github.com/{USER}"),("linkedin","LinkedIn",f"https://www.linkedin.com/in/{USER}"),("flagship","DSA AI Coach",f"https://github.com/{USER}/DSA-AI-COACH"),("repos",f"{REPOS} public repos",f"https://github.com/{USER}?tab=repositories")]
 for mode in THEMES:
  palette(mode)
  assets={"hero":hero(mode),"sec-work":section(mode,0,"SELECTED SYSTEMS","ST-01 → ST-04 · PROJECT ROUTES"),"sec-activity":section(mode,1,"DEPARTURE LOG","CONTRIBUTIONS · STREAKS →")}
  for i,(key,label,_) in enumerate(buttons):assets["btn-"+key]=button(mode,i,label)
  for i,p in enumerate(PROJECTS):assets["card-"+p[0]]=card(mode,i,p)
  for key,data in assets.items():(OUT/f"{key}-{mode}.svg").write_text(data,encoding="utf-8")
 readme=f'<p align="center">{picture("hero",NAME+" — AI developer and full stack engineer; 4 featured projects, 41 public repositories","100%")}</p>\n\n<p align="center">'+ " ".join(link(url,picture("btn-"+key,label)) for key,label,url in buttons)+'</p>\n\n'
 readme+=f'<p>{picture("sec-work","Selected systems","100%")}</p>\n\n'
 for n in range(0,len(PROJECTS),2):
  readme+='<p align="center">'+ "&nbsp;".join(link(f"https://github.com/{USER}/{p[-1]}",picture("card-"+p[0],p[1]+" — "+p[3]+" "+p[4],"49%")) for p in PROJECTS[n:n+2])+'</p>\n'
 readme+=f'\n<p>{picture("sec-activity","Departure log — contributions and streaks","100%")}</p>\n\n'
 readme+="""<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/transit-v2/pcb-activity-dark.svg"><img src="./assets/transit-v2/pcb-activity-light.svg" alt="Departure log: real GitHub contribution heatmap, monthly commits and streaks" width="100%"></picture></p>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/transit-v2/pcb-snake-dark.svg"><img src="./assets/transit-v2/pcb-snake-light.svg" alt="Animated transit route over the contribution calendar" width="100%"></picture></p>

<sub>Activity refreshes daily via the <a href="https://github.com/itsmageshwaran/itsmageshwaran/actions/workflows/pcb-activity.yml">Transit Activity Monitor</a>.</sub>

### On board

B.Tech Computer Science & Engineering · AI & Future Technologies  
SRM University AP · 2024–2028 · CGPA: 9.5

Building applied AI systems, autonomous agents, full-stack platforms, and dependable infrastructure. Exploring AI-powered cybersecurity and real-world optimization.

### Technical routes

| Line | Toolkit |
| :--- | :--- |
| AI & ML | Python · PyTorch · Scikit-learn · TensorFlow · RAG · AI Agents |
| Full stack | TypeScript · JavaScript · React · Next.js · Node.js · FastAPI |
| Data & infrastructure | PostgreSQL · MongoDB · Redis · SQLite · Docker · Git |
| Engineering | Java · C++ · REST APIs · Testing · System design |

### Departure log

[GitHub contribution activity](https://github.com/itsmageshwaran#contribution-activity) · [Daily LeetCode practice](https://github.com/itsmageshwaran/daily-leetcode-practice)

> GATE = 4 featured public repositories; SEAT = 41 public repositories listed by the connected GitHub account on 21 Dec 2026; CLASS = stated engineering focus; MILES = 1675 GitHub contributions over the preceding 12 months, verified on 21 Dec 2026. The engineering focus is not a language ranking.

**Mageshwaran T** · [LinkedIn](https://www.linkedin.com/in/itsmageshwaran)
"""
 (ROOT/"README.md").write_text(readme,encoding="utf-8")
 for f in OUT.glob("*.svg"):
  data=f.read_text(encoding="utf-8"); root=ET.fromstring(data)
  for el in root.iter():
   assert el.tag.split("}")[-1]!="script"
   assert not any(k.split("}")[-1].lower().startswith("on") for k in el.attrib)
   if el.tag.split("}")[-1]=="image":assert not any(v.startswith(("http:","https:")) for k,v in el.attrib.items() if k.endswith("href"))
  assert "@keyframes" not in data or "@media (prefers-reduced-motion: no-preference)" in data
  assert not re.search(r"Furina-he|NeverGiveUp|cloudlink|openpet|myfurina|blessc\.com",data,re.I)
 assert not re.search(r"Furina-he|NeverGiveUp|cloudlink|openpet|myfurina|blessc\.com",readme,re.I)
 assert all((ROOT/x).exists() for x in re.findall(r'\./(assets/[^" ]+)',readme))
 print("Validated",len(list(OUT.glob("*.svg"))),"assets and README links")
if __name__=="__main__":main()
