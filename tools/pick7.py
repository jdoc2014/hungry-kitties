# pick7.py index.html pool...   keeps puzzles 1-100 and rewrites 101-200: 7x7 boards, a slow climb, and the
# turquoise kitty (color h) in most of them, always in the first ten.
import sys,json,random
random.seed(8);page,*rest=sys.argv[1:];P={}
for f in rest:
    for l in open(f):
        q=l.split()
        if len(q)==7: n,p=int(q[0]),int(q[1]);P[q[5]]=dict(s=n+p,n=n,p=p,len=int(q[3]),rocks=int(q[4]),g=q[5],c=q[6])
PLAN=[(10,14,(5,6)),(11,18,(6,)),(12,18,(6,7)),(13,18,(6,7)),(14,15,(7,)),(15,11,(7,8)),(16,6,(7,8))]
out=[]
for s,c,bl in PLAN:
    pick=[]
    for k,n in enumerate(bl):
        C=sorted((x for x in P.values() if x['s']==s and x['n']==n and 2<=x['rocks']<=7),key=lambda x:x['g']);random.shuffle(C)
        want=c//len(bl)+(k<c%len(bl));assert len(C)>=want,(s,n,len(C));pick+=C[:want]
    out+=sorted(pick,key=lambda x:(x['p'],x['len']))
L=[]
for i,x in enumerate(out):
    g,c=x['g'],x['c']
    if 'h' not in g and (i<10 or i%4):
        k=random.choice(sorted(set(c)));g=g.replace(k,'h');c=c.replace(k,'h')   # recoloring changes nothing else
    L.append([g,c])
t=open(page).read();i=t.index('const LEVELS=')+13;j=t.index(';\n',i);old=json.loads(t[i:j])[:100]
open(page,'w').write(t[:i]+json.dumps(old+L).replace('], [','],\n[')+t[j:])
print(len(old+L),'with turquoise',sum('h' in x[0] for x in L),' '.join(str(x['s']) for x in out))
