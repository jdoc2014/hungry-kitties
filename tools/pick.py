# pick.py index.html pool6... -- pool7...   keeps puzzles 1-20 exactly as they are (saved progress refers to them),
# then writes 21-50 (6x6) and 51-100 (7x7), ordered by the number of slides needed.
import sys,json,re,random
random.seed(3)
page,rest=sys.argv[1],sys.argv[2:];k=rest.index('--')
def pool(fs):
    P={}
    for f in fs:
        for l in open(f):
            q=l.split()
            if len(q)==7: P[q[5]]=(int(q[0])+int(q[1]),int(q[2]),int(q[3]),int(q[4]),q[5],q[6])
    return list(P.values())
def take(P,want):
    out=[]
    for w in want:
        # nearest slide count, then more order-dependence and longer paths, with a few stones
        b=min((x for x in P if x not in out),key=lambda x:(abs(x[0]-w)*10-x[1]-x[2]/12+(4 if x[3]<2 else 0)));out.append(b)
    return sorted(out,key=lambda x:(x[0],x[2]))
s=open(page).read();i=s.index('const LEVELS=')+13;j=s.index(';\n',i);old=json.loads(s[i:j])[:20]
a=take(pool(rest[:k]),[14+4*(t/29)**1.1 for t in range(30)])
b=take(pool(rest[k+1:]),[18+6*(t/49)**1.3 for t in range(50)])
print([x[0] for x in a],[x[0] for x in b])
s=s[:i]+json.dumps(old+[[x[4],x[5]] for x in a+b]).replace('], [','],\n[')+s[j:]
open(page,'w').write(s)
