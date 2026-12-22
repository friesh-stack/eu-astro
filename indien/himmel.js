/* Astronomischer Rechenkern: Sonne, Mond und Planeten nach P. Schlyter */
"use strict";
const SKY=(()=>{const R=Math.PI/180,sin=x=>Math.sin(x*R),cos=x=>Math.cos(x*R),at2=(y,x)=>Math.atan2(y,x)/R,rev=x=>((x%360)+360)%360;
const EL={ // N, i, w, a, e, M (Startwert, Änderung pro Tag)
Merkur:[48.3313,3.24587e-5,7.0047,5e-8,29.1241,1.01444e-5,.387098,0,.205635,5.59e-10,168.6562,4.0923344368],
Venus:[76.6799,2.4659e-5,3.3946,2.75e-8,54.891,1.38374e-5,.72333,0,.006773,-1.302e-9,48.0052,1.6021302244],
Mars:[49.5574,2.11081e-5,1.8497,-1.78e-8,286.5016,2.92961e-5,1.523688,0,.093405,2.516e-9,18.6021,.5240207766],
Jupiter:[100.4542,2.76854e-5,1.303,-1.557e-7,273.8777,1.64505e-5,5.20256,0,.048498,4.469e-9,19.895,.0830853001],
Saturn:[113.6634,2.3898e-5,2.4886,-1.081e-7,339.3939,2.97661e-5,9.55475,0,.055546,-9.499e-9,316.967,.0334442282],
Uranus:[74.0005,1.3978e-5,.7733,1.9e-8,96.6612,3.0565e-5,19.18171,-1.55e-8,.047318,7.45e-9,142.5905,.011725806],
Neptun:[131.7806,3.0173e-5,1.77,-2.55e-7,272.8461,-6.027e-6,30.05826,3.313e-8,.008606,2.15e-9,260.2471,.005995147]};
const dayNo=t=>t/864e5+2440587.5-2451543.5;
function orbit(N,i,w,a,e,M){let E=M+e/R*sin(M)*(1+e*cos(M));for(let k=0;k<8;k++)E-=(E-e/R*sin(E)-M)/(1-e*cos(E));
 const x=a*(cos(E)-e),y=a*Math.sqrt(1-e*e)*sin(E),v=at2(y,x),r=Math.hypot(x,y),u=v+w;
 return{lon:at2(sin(N)*cos(u)+cos(N)*sin(u)*cos(i),cos(N)*cos(u)-sin(N)*sin(u)*cos(i)),lat:Math.asin(sin(u)*sin(i))/R,r}}
function sky(t){const d=dayNo(t),o={},ws=282.9404+4.70935e-5*d,Ms=rev(356.047+.9856002585*d);
 const s=orbit(0,0,ws,1,.016709-1.151e-9*d,Ms);o.Sonne=rev(s.lon);const xs=s.r*cos(s.lon),ys=s.r*sin(s.lon);
 const Nm=125.1228-.0529538083*d,wm=318.0634+.1643573223*d,Mm=rev(115.3654+13.0649929509*d),m=orbit(Nm,5.1454,wm,60.2666,.0549,Mm);
 const Ls=Ms+ws,Lm=Mm+wm+Nm,D=Lm-Ls,F=Lm-Nm;
 o.Mond=rev(m.lon-1.274*sin(Mm-2*D)+.658*sin(2*D)-.186*sin(Ms)-.059*sin(2*Mm-2*D)-.057*sin(Mm-2*D+Ms)+.053*sin(Mm+2*D)+.046*sin(2*D-Ms)+.041*sin(Mm-Ms)-.035*sin(D)-.031*sin(Mm+Ms)-.015*sin(2*F-2*D)+.011*sin(Mm-4*D));
 const Mj=19.895+.0830853001*d,Msa=316.967+.0334442282*d,Mu=142.5905+.011725806*d;
 for(const n in EL){const q=EL[n],p=orbit(q[0]+q[1]*d,q[2]+q[3]*d,q[4]+q[5]*d,q[6]+q[7]*d,q[8]+q[9]*d,rev(q[10]+q[11]*d));
  if(n=='Jupiter')p.lon+=-.332*sin(2*Mj-5*Msa-67.6)-.056*sin(2*Mj-2*Msa+21)+.042*sin(3*Mj-5*Msa+21)-.036*sin(Mj-2*Msa)+.022*cos(Mj-Msa)+.023*sin(2*Mj-3*Msa+52)-.016*sin(Mj-5*Msa-69);
  if(n=='Saturn')p.lon+=.812*sin(2*Mj-5*Msa-67.6)-.229*cos(2*Mj-4*Msa-2)+.119*sin(Mj-2*Msa-3)+.046*sin(2*Mj-6*Msa-69)+.014*sin(Mj-3*Msa+32);
  if(n=='Uranus')p.lon+=.04*sin(Msa-2*Mu+6)+.035*sin(Msa-3*Mu+33)-.015*sin(Mj-Mu+20);
  o[n]=rev(at2(p.r*cos(p.lat)*sin(p.lon)+ys,p.r*cos(p.lat)*cos(p.lon)+xs))}
 return o}
function asc(t,lat,lon){const d=dayNo(t),e=23.4393-3.563e-7*d,jd=t/864e5+2440587.5,q=rev(280.46061837+360.98564736629*(jd-2451545)+lon);
 return rev(at2(cos(q),-(sin(q)*cos(e)+Math.tan(lat*R)*sin(e))))}
function zoned(ds,ts,tz){const[y,m,d]=ds.split('-').map(Number),[h,n]=ts.split(':').map(Number),want=Date.UTC(y,m-1,d,h,n);let t=want;
 const f=new Intl.DateTimeFormat('en-US',{timeZone:tz,hourCycle:'h23',year:'numeric',month:'numeric',day:'numeric',hour:'numeric',minute:'numeric',second:'numeric'});
 for(let k=0;k<3;k++){const p={};f.formatToParts(t).forEach(x=>p[x.type]=+x.value);t+=want-Date.UTC(p.year,p.month-1,p.day,p.hour,p.minute,p.second)}return t}

return{sky,asc,zoned}})();
