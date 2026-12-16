"""Field-energy audit independent of verifier assembly; exact rational pivots."""
from pathlib import Path
import json
from fractions import Fraction as F
import numpy as np
from gram import data,mats

def forms(gram,pr,t):
    A=np.zeros((6,6),object)
    for (T,S,M),(lm,mu,rho) in zip(gram,mats(*map(F,pr))):
        A+=F(t)**2*rho*M-lm*T-mu*S
    assert (A==A.T).all()
    return A.tolist()

def pivots(A):
    p=[]
    while A:
        s=A[0][0]
        assert isinstance(s,F) and s
        p.append(s)
        A=[[a-r[0]*b/s for a,b in zip(r[1:],A[0][1:])] for r in A[1:]]
    return p

def verify(path,inst):
    G=data(path)
    c=json.loads((path/'certificate.json').read_text())
    z=json.loads(inst.read_text())['materials']
    p=[F(z[1][key])/F(z[0][key]) for key in ['density_kg_m3','young_GPa']]+[F(row['poisson']) for row in z]
    a,b=map(F,(c['omega_lower'],c['omega_upper']))
    ok=pivots(forms(G,p,a))
    wrong=pivots(forms(G,p,a-F(1,100)))
    assert min(ok)>0>min(wrong)
    print(path.name,inst.name,p,'score',2*(b-a)/(b+a),'thresholds',a,a-F(1,100),
          ''.join('+' if x>0 else '-' for x in ok),''.join('+' if x>0 else '-' for x in wrong))

if __name__=='__main__':
    import sys
    for v in sys.argv[2:]:
        path=Path(v)
        case='high-contrast' if path.name in ('contrast','submission') else 'epoxy-wc'
        verify(path,Path(sys.argv[1])/'instances'/(case+'.json'))
