# pick.py out.json pool...  : (blocks, blocks to park first, stones) wanted for each level
import sys,json
WANT=[(3,0,2),(3,1,2),(3,1,3),(4,1,3),(4,1,4),(4,2,3),(4,2,4),(4,3,3),(5,2,3),(5,3,3),(4,4,4),(5,4,3),(5,4,4),(5,5,3),(6,4,2),(6,5,3),(5,6,4),(6,6,3),(6,7,3),(6,8,3)]
P=[]
for f in sys.argv[2:]:
    for l in open(f):
        n,p,w,ln,W,g,c=l.split()
        if len(set(c))==len(c): P.append((int(n),int(p),int(w),int(ln),int(W),g,c))
out=[]
for n,p,w in WANT:
    b=min((x for x in P if x not in out),key=lambda x:9*abs(x[0]-n)+9*abs(x[1]-p)+2*abs(x[4]-w)-x[3]/6-x[2]);out.append(b);print(b)
json.dump([[x[5],x[6]] for x in out],open(sys.argv[1],'w'))
