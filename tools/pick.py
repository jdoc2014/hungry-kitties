# pick.py index.html pool...   writes all 100 puzzles as one even climb in slides needed.
import sys,json,random
random.seed(4);page,*rest=sys.argv[1:];P={}
for f in rest:
    for l in open(f):
        q=l.split()
        if len(q)==7: n,p=int(q[0]),int(q[1]);P[q[5]]=dict(s=n+p,n=n,p=p,len=int(q[3]),rocks=int(q[4]),g=q[5],c=q[6])
# slides needed, how many puzzles, how many blocks
PLAN=[(3,7,(3,)),(4,10,(3,4)),(5,12,(3,4)),(6,13,(4,5)),(7,13,(4,5)),(8,13,(4,5)),(9,12,(5,)),(10,10,(5,6)),(11,7,(5,6)),(12,3,(6,))]
out=[]
for s,c,bl in PLAN:
    C=sorted((x for x in P.values() if x['s']==s and x['n'] in bl and 1<=x['rocks']<=5),key=lambda x:x['g']);random.shuffle(C)
    pick=[x for i in range(c) for x in [x for x in C if x['n']==bl[i%len(bl)]][i//len(bl):i//len(bl)+1]];assert len(pick)==c,(s,len(pick))
    out+=sorted(pick,key=lambda x:(x['p'],x['len']))   # inside a step: fewer blocks to move aside first
t=open(page).read();i=t.index('const LEVELS=')+13;j=t.index(';\n',i)
open(page,'w').write(t[:i]+json.dumps([[x['g'],x['c']] for x in out]).replace('], [','],\n[')+t[j:])
print(len(out),' '.join(str(x['s']) for x in out))
