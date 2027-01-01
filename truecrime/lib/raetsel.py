# 0 Kueche(oben links) 1 Bad(oben rechts) 2 Bibliothek(unten links) 3 Schlafzimmer(unten rechts). Moerder = wer in 2 war; er luegt, die anderen sagen die Wahrheit.
from itertools import permutations,product
N=['Koechin','Arzt','Witwe','Gaertner'];P=list(permutations(range(4)))
def aus(i):
    A=[('Ich war oben',lambda p:p[i]<2)]
    for j in range(4):
        if j==i:continue
        A+=[(f'{N[j]} war neben mir (gleiche Etage)',lambda p,j=j:p[i]//2==p[j]//2),(f'{N[j]} war direkt ueber mir',lambda p,j=j:p[j]==p[i]-2),(f'{N[j]} war direkt unter mir',lambda p,j=j:p[j]==p[i]+2),(f'{N[j]} war oben',lambda p,j=j:p[j]<2),(f'{N[j]} war unten',lambda p,j=j:p[j]>1),(f'{N[j]} war nicht auf meiner Etage',lambda p,j=j:p[i]//2!=p[j]//2)]
    return A
T=[[(s,frozenset(k for k,p in enumerate(P) if f(p)!=(p[i]==2))) for s,f in aus(i)] for i in range(4)]
R=[]
for c in product(*T):
    X=c[0][1]&c[1][1]&c[2][1]&c[3][1]
    if len(X)!=1:continue
    # jede Aussage noetig, und zwar fuer den Taeter: ohne sie bleiben mehrere Verdaechtige
    off=[]
    for i in range(4):
        y=frozenset(range(24))
        for j in range(4):
            if j!=i:y&=c[j][1]
        off.append(len({P[k].index(2) for k in y}))
    # nach zwei Aussagen sollen moeglichst alle vier verdaechtig bleiben
    zwei=min(len({P[k].index(2) for k in c[i][1]&c[j][1]}) for i in range(4) for j in range(i))
    p=P[next(iter(X))];R.append((min(off),sum(off),zwei,len({s.split(' ',1)[1] for s,_ in c}),p.index(2),p,[s for s,_ in c]))
R.sort(key=lambda r:(-r[0],-r[2],-r[1],-r[3]));print(len(R))
for m in range(4):
    print('--- Taeter',N[m])
    for r in [r for r in R if r[4]==m][:9]:print(r[:4],r[5],r[6])
