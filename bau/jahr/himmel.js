// Himmelsdaten 2027 (deutsche Zeit) für jahr.py
const A=require('../../garten/astronomy.js'),J=2027,z0=Date.UTC(J,0,1)-36e5,z1=Date.UTC(J+1,0,1)-36e5,rev=x=>((x%360)+360)%360,L=(k,t)=>k==="Sun"?A.SunPosition(new Date(t)).elon:k==="Moon"?A.EclipticGeoMoon(new Date(t)).lon:A.Ecliptic(A.GeoVector(k,new Date(t),true)).elon;
const S=t=>{const p={};new Intl.DateTimeFormat('en-US',{timeZone:'Europe/Berlin',hourCycle:'h23',year:'numeric',month:'numeric',day:'numeric',hour:'numeric',minute:'numeric'}).formatToParts(new Date(Math.round(+t/6e4)*6e4)).forEach(x=>p[x.type]=+x.value);return[p.year,p.month,p.day,p.hour,p.minute]};
const bis=(g,x,y)=>{const s=g(x);for(let i=0;i<30;i++){const m=(x+y)/2;g(m)===s?x=m:y=m}return y},O={zeichen:{},rueck:{},mond:[],tage:[]},H=6*36e5;
for(const k of["Sun","Mercury","Venus","Mars","Jupiter"]){const z=t=>Math.floor(L(k,t)/30);let a=z0-120*864e5,o=[[null,z(a)]];for(let t=a;t<z1+120*864e5;t+=H)if(z(t)!==z(t+H))o.push([S(bis(z,t,t+H)),z(t+H)]);O.zeichen[k]=o}
let q=A.SearchMoonQuarter(new Date(z0));while(+q.time.date<z1){const l=L("Moon",q.time.date);O.mond.push({q:q.quarter,t:S(q.time.date),z:Math.floor(l/30),g:Math.floor(l%30),km:Math.round(A.GeoMoon(q.time.date).Length()*149597870.7)});q=A.NextMoonQuarter(q)}
for(let d=0;d<365;d++)O.tage.push(Math.round(A.MoonPhase(new Date(z0+d*864e5+12*36e5))*10)/10);
console.log(JSON.stringify(O))
