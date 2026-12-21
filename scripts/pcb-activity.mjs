
const day=86400000;
const ymd=t=>new Date(t).toISOString().slice(0,10);
const tick=s=>Date.parse(s+'T00:00:00Z');
const monthRanges=(today)=>{let d=new Date(today+'T00:00:00Z');return Array.from({length:12},(_,i)=>{let x=new Date(Date.UTC(d.getUTCFullYear(),d.getUTCMonth()-11+i,1));return [x.toISOString().slice(0,10),ymd(Math.min(Date.UTC(x.getUTCFullYear(),x.getUTCMonth()+1,1)-day,tick(today)))];});};
function render(mode,data,snake){
const p=mode==='dark'?{bg:"#0C1116",panel:"#111A22",ink:"#E9F2ED",sub:"#B1C4CC",border:"#79B8A1",soft:"#344653",gold:"#79B8A1",green:"#69E3AC",levels:["#192D33","#275044","#3A8664","#58BC86","#8DECB1"]}:{bg:"#FAFBF8",panel:"#FFFFFF",ink:"#152A24",sub:"#41564F",border:"#B9C9C1",soft:"#B9C9C1",gold:"#7D5207",green:"#146744",levels:["#E1ECE4","#B9DCC7","#7EB895","#3C9365","#146744"]};
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('"','&quot;');
const tx=(x,y,t,size=11,c=p.ink,a='start',b=false)=>'<text x="'+x+'" y="'+y+'" font-family="Consolas, Liberation Mono, monospace" font-size="'+size+'" fill="'+c+'" text-anchor="'+a+'" font-weight="'+(b?700:400)+'">'+esc(t)+'</text>';
const rect=(x,y,w,h,c,s='',r=2)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+r+'" fill="'+c+'"'+(s?' stroke="'+s+'"':'')+'/>';
const via=(x,y)=>'<circle cx="'+x+'" cy="'+y+'" r="5" fill="'+p.gold+'"/><circle cx="'+x+'" cy="'+y+'" r="2" fill="'+p.bg+'"/>';
const H=snake?158:326, end=tick(data.today),first=end-364*day,start=first-new Date(first).getUTCDay()*day,n=Math.floor((end-start)/(7*day))+1;
const label=data.live?'ACCOUNT CONTRIBUTIONS':'FEATURED REPO COMMITS / ALL AUTHORS';let b=rect(1,1,844,H-2,p.bg,p.border,5)+rect(9,9,828,H-18,'none',p.soft,3)+via(18,18)+via(828,18)+via(18,H-18)+via(828,H-18)+tx(32,27,(snake?'git snake --animate':'git activity --year')+'  // '+label,12,p.green,'start',true)+tx(814,27,data.today,10,p.sub,'end');
const tiles=Array.from({length:5},()=>[]);for(let i=0;i<n;i++){for(let j=0;j<7;j++){let d=start+(i*7+j)*day;if(d<first||d>end)continue;let count=data.days[ymd(d)]||0,k=count===0?0:count<3?1:count<6?2:count<12?3:4;tiles[k].push('M'+(43+i*14)+' '+(53+j*14)+'h10v10h-10z');}let d=new Date(start+i*7*day);if(!snake&&i>0&&i<n-2&&d.getUTCDate()<=7)b+=tx(43+i*14,45,d.toLocaleString('en-US',{month:'short',timeZone:'UTC'}),9,p.sub);}
for(let k=0;k<5;k++)b+='<path fill="'+p.levels[k]+'" d="'+tiles[k].join('')+'"/>';
if(snake){let pts=[];for(let j=0;j<7;j++){for(let v=0;v<n;v++){let i=j%2?n-1-v:v,d=start+(i*7+j)*day;if(d>=first&&d<=end)pts.push([48+i*14,58+j*14]);}}let len=pts.slice(1).reduce((sum,pt,i)=>sum+Math.hypot(pt[0]-pts[i][0],pt[1]-pts[i][1]),0);b+='<style>@media (prefers-reduced-motion: no-preference){@keyframes crawl{from{stroke-dashoffset:0}to{stroke-dashoffset:-'+len+'}}.snake{animation:crawl 27s linear infinite}} @media (prefers-reduced-motion: reduce){.snake{animation:none}}</style><path class="snake" d="M'+pts.map(a=>a.join(',')).join(' L')+'" fill="none" stroke="'+p.gold+'" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="44 '+(len-44)+'"/>';}
else{b+=tx(43,155,'LOW',9,p.sub);p.levels.forEach((c,i)=>b+=rect(71+12*i,146,9,9,c));b+=tx(133,155,'HIGH',9,p.sub);
let cur=0,longest=0,run=0;for(let t=first;t<=end;t+=day){run=data.days[ymd(t)]?run+1:0;longest=Math.max(longest,run);}for(let t=data.days[data.today]?end:end-day;t>=first&&data.days[ymd(t)];t-=day)cur++;
let total=Object.values(data.days).reduce((a,b)=>a+b,0),stats=[[data.live?'12-MONTH CONTRIBUTIONS':'SAMPLED REPO COMMITS',total],[data.live?'COMMIT CONTRIBUTIONS':'ACTIVE COMMIT DAYS',data.live?data.commits:Object.values(data.days).filter(v=>v>0).length],['CURRENT STREAK',data.live?cur+' days':'Awaiting sync'],['LONGEST STREAK',data.live?longest+' days':'Awaiting sync']];stats.forEach(([k,v],i)=>{let x=31+197*i;b+=rect(x,168,189,49,p.panel,p.soft,3)+tx(x+10,184,k,9,p.sub,'start',true)+tx(x+10,206,v,17,p.ink,'start',true);});
b+=tx(31,237,data.live?'MONTHLY COMMIT ACTIVITY':'MONTHLY ACTIVITY / RECENT PROJECT RECORDS',11,p.green,'start',true)+'<line x1="32" x2="813" y1="294" y2="294" stroke="'+p.soft+'"/>';let peak=Math.max(1,...data.monthly);monthRanges(data.today).forEach(([a],i)=>{let v=data.monthly[i],x=37+i*65,h=42*v/peak;if(v)b+=rect(x,294-h,36,h,p.green,'',1);b+=tx(x+18,290-h,v,9,p.ink,'middle')+tx(x+18,307,new Date(tick(a)).toLocaleString('en-US',{month:'short',timeZone:'UTC'}),9,p.sub,'middle');});}
return '<svg xmlns="http://www.w3.org/2000/svg" width="846" height="'+H+'" viewBox="0 0 846 '+H+'" role="img" aria-label="'+label+'"><title>'+label+'</title>'+b+'</svg>';
}

import {writeFileSync} from 'node:fs';
const login='itsmageshwaran';
async function graph(query,variables){const response=await fetch('https://api.github.com/graphql',{method:'POST',headers:{Authorization:'Bearer '+process.env.GH_TOKEN,'Content-Type':'application/json','User-Agent':'terminal-profile-monitor'},body:JSON.stringify({query,variables})});const data=await response.json();if(!response.ok||data.errors)throw Error(JSON.stringify(data.errors||response.status));return data.data.user;}
const today=ymd(Date.now()),first=ymd(tick(today)-364*day),now=new Date().toISOString();
const result=await graph('query($login:String!,$from:DateTime!,$to:DateTime!){user(login:$login){contributionsCollection(from:$from,to:$to){totalCommitContributions contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}',{login,from:first+'T00:00:00Z',to:now});
const c=result.contributionsCollection;const days=Object.fromEntries(c.contributionCalendar.weeks.flatMap(w=>w.contributionDays.map(d=>[d.date,d.contributionCount])));if(!Object.keys(days).length)throw Error('No calendar received');
const clauses=monthRanges(today).map(([a,b],i)=>'m'+i+':contributionsCollection(from:"'+(a<first?first:a)+'T00:00:00Z",to:"'+(b===today?now:b+'T23:59:59Z')+'"){totalCommitContributions}');
const vals=await graph('query($login:String!){user(login:$login){'+clauses.join(' ')+'}}',{login});
const data={today,days,live:true,commits:c.totalCommitContributions,monthly:clauses.map((_,i)=>vals['m'+i].totalCommitContributions)};
for(const mode of ['light','dark'])for(const snake of [false,true])writeFileSync('assets/pcb-'+(snake?'snake':'activity')+'-'+mode+'.svg',render(mode,data,snake));
