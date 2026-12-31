// Adds the twists to puzzles 201-300: sleepy cats (from 201, two at a time from 231) and wrapped blocks (from 251).
// A sleeper is only kept if the puzzle still solves without getting much longer. Usage: node tools/nap.cjs
const fs=require('fs'),path=require('path'),F=path.join(__dirname,'../index.html');let t=fs.readFileSync(F,'utf8');
const i=t.indexOf('const LEVELS=')+13,j=t.indexOf(';\n',i),LEVELS=JSON.parse(t.slice(i,j)),a=t.indexOf('const parse='),b=t.indexOf('// ---- sound',a);
const G=new Function('LEVELS','let N,SIDE;'+t.slice(a,b)+';return{parse,advise,inCat,canMatch,zs}')(LEVELS);let seed=77;const rnd=n=>(seed=seed*16807%2147483647)%n;
const slides=(l)=>{const L=G.parse(l),s=L.pos.slice();let n=0,held=0;while(s.some(x=>x>=0)&&n<60){for(const k in L.naps)if(G.zs(L,s,k)){const w=L.naps[k];L.naps[k]=0;if(L.bl.some((q,z)=>q.k===k&&s[z]>=0&&G.canMatch(L,s,z)!==undefined))held++;L.naps[k]=w}const h=G.advise(L,s);if(!h)return null;n++;s[h.i]=G.inCat(L,h.i,h.to)?-1:h.to}return n<60?{n,held}:null};
const out=[];for(let l=200;l<300;l++){LEVELS[l]=LEVELS[l].slice(0,2);const n=l+1,base=slides(l).n,cats=Object.keys(G.parse(l).cats),want=n<211||n%5?(n>230&&n%3===0?2:1):0;let best=null;
 if(want)for(let q=0;q<60;q++){const pickd=[...cats].sort(()=>rnd(3)-1).slice(0,want),z=k=>n<204?1:n<211?1+rnd(2):2+rnd(n<240?2:3),nap=pickd.map(k=>k+z(k)).join('');LEVELS[l][2]=nap;const r=slides(l);if(r&&r.n<=base+2&&(!best||r.held>best.held))best={...r,nap}}
 const wrap=n>250&&(n<256||n%4)?[...LEVELS[l][1]].map((_,x)=>x).sort(()=>rnd(3)-1).slice(0,n<254?1:n<275?2:3).sort().join(''):'';LEVELS[l]=[LEVELS[l][0],LEVELS[l][1]];if(best||wrap)LEVELS[l].push(best?best.nap:'');if(wrap)LEVELS[l].push(wrap);const f=slides(l);out.push(`${n}:${f.n}${best?' z'+best.nap+(best.held?'':'-'):''}${wrap?' w'+wrap:''}`)}
fs.writeFileSync(F,t.slice(0,i)+JSON.stringify(LEVELS).replace(/\],\[/g,'],\n[').replace(/","/g,'", "')+t.slice(j));console.log(out.join(' | '))
