
const themes={
dark:{bg:"#0C1116",panel:"#111A22",bar:"#17222D",edge:"#344653",ink:"#E9F2ED",sub:"#B1C4CC",green:"#69E3AC",blue:"#9BCDFF",gold:"#FFD689",rose:"#FF8F9B",petal:"#FFC0C4",stem:"#5DBF8F",shadow:"#1B3031",muted:"#7E98A5"},
light:{bg:"#FAFBF8",panel:"#FFFFFF",bar:"#E9F0EC",edge:"#B9C9C1",ink:"#152A24",sub:"#41564F",green:"#146744",blue:"#205B8D",gold:"#7D5207",rose:"#B02748",petal:"#DF6A7A",stem:"#247449",shadow:"#E1ECE4",muted:"#576A63"}
};
const user="itsmageshwaran";
const projects=[
 ["dsa-ai-coach","DSA AI Coach","ai / education","Personalized DSA paths, executable practice","and Socratic tutoring with career roadmaps.","Python · React · FastAPI","DSA-AI-COACH"],
 ["opspilot","OpsPilot","ai / operations","Correlates incidents, diagnoses root causes","and verifies safety-gated automated recovery.","Python · React · FastAPI","OPSPILOT"],
 ["antarctic","Antarctic AI Navigation","ai / geospatial","Predicts iceberg movement and supports","safer route planning for polar navigation.","ML · Geospatial · Routing","SIH_2026"],
 ["toppermind","TopperMind","ai / agents","Teach-back coaching grounded in retrieval,","agent roles, feedback and progress tracking.","Python · Gradio · RAG","TopperMind-Teach-Back-Arena"]
];
let p;
const esc=x=>String(x).replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll('"',"&quot;");
const txt=(x,y,t,s=12,c=p.ink,b=false,a="start",font="mono")=>'<text x="'+x+'" y="'+y+'" font-size="'+s+'" font-family="'+(font==="serif"?"Georgia, Times New Roman, serif":"Consolas, Liberation Mono, monospace")+'" text-anchor="'+a+'" font-weight="'+(b?700:400)+'" fill="'+c+'">'+esc(t)+'</text>';
const rect=(x,y,w,h,c,st="",r=0)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+r+'" fill="'+c+'"'+(st?' stroke="'+st+'"':'')+'/>';
const path=(d,c,stroke="",sw=1,extra="")=>'<path d="'+d+'" fill="'+c+'"'+(stroke?' stroke="'+stroke+'" stroke-width="'+sw+'" stroke-linecap="round" stroke-linejoin="round"':'')+' '+extra+'/>';
const dot=(x,y,r,c)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+c+'"/>';
const line=(x,y,X,Y,c)=>'<line x1="'+x+'" y1="'+y+'" x2="'+X+'" y2="'+Y+'" stroke="'+c+'"/>';
const svg=(w,h,label,body)=>'<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'" viewBox="0 0 '+w+' '+h+'" role="img" aria-label="'+esc(label)+'"><title>'+esc(label)+'</title>'+body+'</svg>';
function frame(w,h,label,right="bash"){
 let a=rect(1,1,w-2,h-2,p.bg,p.edge,11)+rect(2,2,w-4,35,p.bar,"",10)+rect(2,23,w-4,15,p.bar)+line(2,38,w-2,38,p.edge);
 a+=dot(17,19,4.5,p.rose)+dot(31,19,4.5,p.gold)+dot(45,19,4.5,p.green)+txt(60,23,label,11,p.sub,true)+txt(w-16,23,right,10,p.sub,false,"end");return a;
}
function leaf(x,y,ang,len=15){
 return '<g transform="translate('+x+' '+y+') rotate('+ang+')">'+path('M0 0Q'+len*.50+' -'+len*.65+' '+len+' 0Q'+len*.50+' '+len*.42+' 0 0',p.stem)+path("M1 0H"+(len-2),"none",p.bg,.6)+"</g>";
}
function flower(x,y,r,angle=0){
 let a='<g transform="translate('+x+' '+y+') rotate('+angle+')">';
 for(let j=0;j<6;j++){a+='<ellipse cx="0" cy="'+(-r*.57)+'" rx="'+r*.42+'" ry="'+r*.63+'" transform="rotate('+(j*60)+')" fill="'+(j%2?p.rose:p.petal)+'" opacity=".94"/>';}
 a+=dot(0,0,r*.38,p.rose)+dot(0,0,r*.20,p.gold)+path('M-'+r*.19+' 0Q0 -'+r*.22+' '+r*.18+' 0Q0 '+r*.2+' 0 0',"none",p.bg,.8)+"</g>";return a;
}
function hero(){
 let a=frame(846,300,user+"@workspace: ~","zsh  •  UTF-8");
 a+='<style>@media (prefers-reduced-motion: no-preference){@keyframes grow{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes bloom{0%{opacity:0;transform:scale(.55)}100%{opacity:1;transform:scale(1)}}@keyframes cursor{0%,70%,100%{opacity:1}85%{opacity:0}}@keyframes type{from{width:0}to{width:535px}}.vine{stroke-dasharray:1;animation:grow 2.1s ease-out both}.bloom{transform-box:fill-box;transform-origin:center;animation:bloom 1.1s .8s both}.cursor{animation:cursor 1.65s steps(1,end) infinite}.reveal{animation:type 1.15s steps(14,end) both}}@media (prefers-reduced-motion: reduce){.vine,.bloom,.cursor,.reveal{animation:none}}</style><defs><clipPath id="name-reveal"><rect class="reveal" x="32" y="76" width="535" height="73"/></clipPath></defs>';
 a+=txt(32,65,"❯  whoami",13,p.green,true);
 // Original garden traces curl around the name and branch up through the empty right region.
 const stems=[
 ["M42 139 C110 151 174 136 238 140 S350 157 407 135 S492 95 556 113",[[97,145,-30],[174,140,150],[248,142,32],[343,149,-35],[449,122,-30],[520,109,40]]],
 ["M550 142 C584 124 585 75 631 68 C658 63 679 87 666 108 C652 130 624 111 635 91",[[576,119,-70],[606,78,-155],[650,70,-20],[664,103,42]]],
 ["M566 145 C613 153 646 144 691 108 C718 87 754 86 783 112 C804 130 798 149 781 150",[[608,149,-42],[650,132,60],[702,103,-80],[739,94,15],[784,112,75]]],
 ["M588 149 C624 176 650 170 688 155 C735 137 760 166 785 183",[[625,166,155],[691,155,-55],[744,151,40],[772,172,-55]]],
 ["M720 143 C713 118 736 52 779 70 C804 80 790 96 777 89",[[717,116,205],[744,75,-60],[780,71,22]]]
 ];
 for(const [d,leaves] of stems){a+=path(d,"none",p.stem,1.7,'class="vine" pathLength="1"');a+='<g class="bloom">'+leaves.map(q=>leaf(...q)).join("")+'</g>';}
 a+='<g clip-path="url(#name-reveal)">'+txt(32,123,"Mageshwaran T",49,p.ink,true,"start","serif")+'</g>';
 a+='<g class="bloom">'+[[87,144,6,15],[223,140,5,-10],[397,138,6,15],[555,111,9,0],[631,68,15,20],[666,108,8,10],[686,112,12,0],[756,96,10,15],[782,151,9,30],[785,182,12,0],[778,69,10,45]].map(v=>flower(...v)).join("")+'</g>';
 a+=txt(32,170,"AI Engineer / Full Stack Developer",16,p.blue,true)+txt(32,191,"Building intelligent systems and dependable software.",12,p.sub);
 a+=line(32,207,814,207,p.edge);
 const stat=[["PUBLIC REPOS","41"],["NONEMPTY REPOS","38"],["FEATURED","04"],["STACK","AI / FULL STACK"]];
 for(let i=0;i<4;i++){let x=32+i*202;a+=txt(x,229,stat[i][0],9,p.sub,true)+txt(x,252,stat[i][1],i===3?13:21,p.green,true);if(i<3)a+=line(x+182,220,x+182,258,p.edge);}
 a+=txt(32,280,"❯  ready to build",11,p.green,true)+rect(161,270,7,11,p.green,"",1).replace('/>',' class="cursor"/>')+txt(811,280,"SRM University AP  ·  2028",10,p.muted,false,"end");
 return svg(846,300,"Mageshwaran T — developer terminal with original botanical typography",a);
}
function button(i,label){let w=Math.ceil(Math.max(138,label.length*7.4+53));return svg(w,30,label,rect(1,1,w-2,28,p.panel,p.edge,5)+txt(10,19,"❯",12,p.green,true)+txt(27,19,label,11,p.ink,true)+txt(w-11,19,"↗",10,p.blue,true,"end"));}
function section(label,comment){let a=rect(1,1,844,38,p.bar,p.edge,6)+txt(14,25,"❯",14,p.green,true)+txt(34,25,label,13,p.ink,true)+txt(829,25,comment,10,p.muted,false,"end");return svg(846,40,label,a);}
function card(i,v){const [key,name,tag,d1,d2,stack]=v;let a=frame(417,196,"~/projects/"+key,""+(i+1).toString().padStart(2,"0"));a+=txt(18,61,"❯  cat README.md",10,p.green,true)+txt(18,90,name,21,p.ink,true)+txt(18,110,"# "+tag,10,p.blue,true)+txt(18,131,d1,11,p.sub)+txt(18,148,d2,11,p.sub)+line(16,158,401,158,p.edge)+txt(18,178,stack,10,p.muted,true)+txt(400,178,"repo ↗",10,p.green,true,"end");return svg(417,196,name,a);}
function profile(){
 let a=frame(846,190,"~/profile","read-only");
 a+=txt(22,61,"❯  cat education.txt",11,p.green,true)+txt(22,84,"SRM University AP",18,p.ink,true)+txt(22,105,"B.Tech CSE · AI & Future Technologies",12,p.sub)+txt(22,126,"2024 – 2028  /  CGPA: 9.5",12,p.blue,true);
 a+=line(410,49,410,171,p.edge)+txt(433,61,"❯  printenv STACK",11,p.green,true);
 const groups=[["AI","Python • PyTorch • RAG • Agents"],["WEB","TypeScript • React • Next.js • FastAPI"],["DATA","PostgreSQL • MongoDB • Redis"],["OPS","Docker • Git • REST APIs • Testing"]];
 groups.forEach(([k,v],i)=>{a+=txt(433,87+i*22,k+"=",11,p.blue,true)+txt(485,87+i*22,v,11,p.sub)});
 a+=txt(22,159,"Focus: AI systems · security · automation",11,p.muted);return svg(846,190,"Education and technical stack",a);
}
function generate(){let f={};for(const mode of ["dark","light"]){p=themes[mode];f["hero-"+mode+".svg"]=hero();f["sec-work-"+mode+".svg"]=section("ls ~/projects","4 selected repositories");f["sec-activity-"+mode+".svg"]=section("git activity --year","contributions / streaks / commits");f["terminal-profile-"+mode+".svg"]=profile();for(const [i,[k,l]] of [["github","GitHub"],["linkedin","LinkedIn"],["flagship","DSA AI Coach"],["repos","41 public repos"]].entries())f["btn-"+k+"-"+mode+".svg"]=button(i,l);for(const [i,v] of projects.entries())f["card-"+v[0]+"-"+mode+".svg"]=card(i,v);}return f;}

import {writeFileSync} from "node:fs";
for (const [name,svg] of Object.entries(generate())) writeFileSync("assets/"+name,svg);
