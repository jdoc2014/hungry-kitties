# pick.py index.html first20.json pool...
# Puzzles 1-10 stay exactly as they are. The other ten of the original 20 move to where they fit on the
# slower climb (the printed map goes in MOVED in index.html, so solved marks follow them).
import sys,json,random
random.seed(9)
page,first,*rest=sys.argv[1:];old=json.load(open(first));P={}
for f in rest:
    for l in open(f):
        q=l.split()
        if len(q)==7: P[q[5]]=(int(q[0])+int(q[1]),int(q[0]),q[5],q[6])
OLD=[3,4,4,5,5,6,6,7,7,8,8,9,9,10,10,11,11,12,13,14]          # slides of the original 20
PLAN=[(8,15,(4,5)),(9,22,(4,5)),(10,22,(4,5)),(11,16,(5,6)),(12,10,(5,6)),(13,4,(5,6)),(14,1,(6,))]  # slides, how many, blocks
out=old[:10]
for n,c,bl in PLAN:
    keep=[old[i] for i in range(10,20) if OLD[i]==n];have={x[0] for x in old}
    C=sorted((x for x in P.values() if x[0]==n and x[1] in bl and x[2] not in have),key=lambda x:x[2]);random.shuffle(C)
    new=[[x[2],x[3]] for x in sorted(C[:c-len(keep)],key=lambda x:x[1])]
    assert len(new)+len(keep)==c,(n,len(C));out+=new+keep
s=open(page).read();i=s.index('const LEVELS=')+13;j=s.index(';\n',i)
s=s[:i]+json.dumps(out).replace('], [','],\n[')+s[j:]
a=s.index('const MOVED=');s=s[:a]+'const MOVED='+json.dumps([out.index(x) for x in old])+s[s.index(';',a):]
open(page,'w').write(s);print(len(out),'moved',[out.index(x)+1 for x in old])
