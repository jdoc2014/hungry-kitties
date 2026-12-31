# pick8.py index.html pool...   keeps puzzles 1-200 and rewrites 201-300: 7x7 boards from gen.cpp (-DSZ=7 -DMIN=15),
# starting a touch easier than puzzle 200 and climbing slowly. Turquoise (h) in most of them.
import sys,json,random
random.seed(21);page,*rest=sys.argv[1:];P={}
for f in rest:
    for l in open(f):
        q=l.split()
        if len(q)==7 and len(q[5])==49 and len(q[6])==int(q[0]): n,p=int(q[0]),int(q[1]);P[q[5]]=dict(s=n+p,n=n,p=p,len=int(q[3]),rocks=int(q[4]),g=q[5],c=q[6])
t=open(page).read();i=t.index('const LEVELS=')+13;j=t.index(';\n',i);old=json.loads(t[i:j])[:200];used={g for g,_ in old}
PLAN=[(15,22),(16,26),(17,22),(18,16),(19,10),(20,4)];out=[]
for s,c in PLAN:
    C=sorted((x for x in P.values() if x['s']==s and x['n']>=7 and 2<=x['rocks']<=7 and x['g'] not in used),key=lambda x:x['g']);random.shuffle(C)
    assert len(C)>=c,(s,len(C));out+=sorted(C[:c],key=lambda x:(x['p'],x['len']))
L=[]
for i,x in enumerate(out):
    g,c=x['g'],x['c']
    if 'h' not in g and i%4:
        k=random.choice(sorted(set(c)));g=g.replace(k,'h');c=c.replace(k,'h')   # recoloring changes nothing else
    L.append([g,c])
open(page,'w').write(t[:i and t.index('const LEVELS=')+13]+json.dumps(old+L).replace('], [','],\n[')+t[j:])
print(len(old+L),'different',len({g for g,_ in old+L}),'turquoise',sum('h' in x[0] for x in L),' '.join(str(x['s']) for x in out))
