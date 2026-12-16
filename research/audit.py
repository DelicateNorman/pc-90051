"""Independent structural and receipt cross-check for the three mesh families. No inertia replay."""
from fractions import Fraction as Q
from pathlib import Path
from collections import Counter
from itertools import combinations
from hashlib import sha256
import json,sys

def digest(data):
    return sha256(json.dumps(data,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def read(f):
    return json.loads(Path(f).read_bytes())

def mesh(path,kind):
    s=read(path/'structure.json')
    c=read(path/'certificate.json')
    assert s['lattice']==[[1,0,0],[0,1,0],[0,0,1]]
    n,w,cut,parity={'new':(8,78,1,0),'compact':(7,81,1,0),'contrast':(8,78,0,1)}[kind]
    d=400 if n==7 else 200
    knots={0:d//2}
    for j in range(1,n+1):
        delta=w*j/6 if j<=6 else w+(100-w)*(j-6)/(n-6)
        for sign in (-1,1):
            k=(100+sign*delta)*d/200
            assert k==round(k)
            knots[sign*j]=int(k)
    v=[[Q(x)*d for x in row] for row in s['vertices']]
    assert all(t.denominator==1 for row in v for t in row)
    coords=[tuple(map(int,row)) for row in v]
    lookup={x:i for i,x in knots.items()}
    idx=[tuple(lookup[x] for x in row) for row in coords]
    assert len(set(idx))==len(v)==(2*n+1)**3
    faces=Counter()
    volumes=[0,0]
    diam=[0,0]
    cells=Counter()
    for *ids,t in s['tetrahedra']:
        faces.update(combinations(sorted(ids),3))
        corners=[idx[i] for i in ids]
        label=int(all(max(map(abs,a))<=6 and sum(sorted(map(abs,a))[1:])<=12-cut for a in corners))
        assert t==label
        q=tuple(min(a) for a in zip(*corners))
        assert all(max(a)-min(a)==1 for a in zip(*corners))
        cells[q]+=1
        central=sum(sum(x)%2==parity for x in corners)
        a,b,c1,z=[coords[i] for i in ids]
        (j,k,l),(m,h,p),(u,x,y)=[[A-B for A,B in zip(r,a)] for r in (b,c1,z)]
        det=j*(h*y-p*x)-k*(m*y-p*u)+l*(m*x-h*u)
        brick=1
        for i in q:brick*=knots[i+1]-knots[i]
        assert central in [3,4] and det==(central-2)*brick
        volumes[t]+=det
        for i,j in combinations(ids,2):
            diam[t]=max(diam[t],sum((y-z)**2 for y,z in zip(coords[i],coords[j])))
    assert len(cells)==(2*n)**3 and set(cells.values())=={5}
    assert sum(volumes)==6*d**3 and set(faces.values())=={1,2}
    boundary={i for i,row in enumerate(coords) if any(x in (0,d) for x in row)}
    assert all(all(Q(t)==0 for t in field[i]) for field in c['dirichlet_fields'] for i in boundary)
    assert sorted(c['free_cr']['order'])==list(range(3*len(faces)))
    print(kind,len(v),len(cells)*5,3*len(faces),[Q(a,sum(volumes)) for a in volumes],[Q(a,d*d) for a in diam])
    return s,c,3*len(faces),[Q(a,sum(volumes)) for a in volumes],[Q(a,d*d) for a in diam]

def check(path,kind,receipt,inst):
    s,c,n,vol,diam=mesh(path,kind)
    assert receipt['valid'] is True and receipt['band_count']==6
    assert receipt['input_sha256']==dict(structure=digest(s),certificate=digest(c),instance=digest(inst))
    assert list(map(Q,receipt['material_fractions']))==vol
    r=Q(inst['materials'][1]['density_kg_m3'])/Q(inst['materials'][0]['density_kg_m3'])
    C=Q(11,100)*max(diam[0],r*diam[1])
    a,b=map(Q,(c['omega_lower'],c['omega_upper']))
    assert Q(receipt['C_squared_upper'])==C and C*b*b<1
    assert Q(receipt['cr_threshold'])==b*b/(1-C*b*b)
    assert list(map(Q,receipt['omega_interval']))==[a,b]
    g=2*(b-a)/(a+b)
    assert Q(receipt['relative_gap'])==g
    old={'new':Q(43,125),'compact':Q(148,529),'contrast':Q(97,279)}[kind]
    assert g>old
    stats=receipt['inertia']
    assert stats['negative']==6 and stats['count_kind']=='upper-bound' and stats['pivots']==n
    assert stats['error_bound']<stats['shift_lower']<=Q(c['free_cr']['shift'])
    print('gain',g-old,'score',g,float(g),'C2',C,'CR threshold',receipt['cr_threshold'],'work',receipt['work_units'])

def constants():
    from sympy import symbols,integrate,discriminant,Rational as R
    t=symbols('t')
    h=t-t**3/2
    m,p,q=[integrate(g,(t,-R(1,2),R(1,2))) for g in (h*h,h.diff(t)**2,h.diff(t))]
    assert (p+R(4,3)*(p-q*q))/m==R(21364,1919)<6*R('3.14')**2/5
    assert discriminant(R(138,5)*t*t-22*t+5,t)==-68
    assert 23<12*R('3.14')**2/5
    assert (R(3,4)/R(22,7))**2>R(1,27)
    assert 24*(1+R(4097,400)*R(7,50))<6*R('3.14')**2
    print('verified integral constants and strict comparisons')

if __name__=='__main__':
    constants()
    for directory in sys.argv[2:]:
        kind='contrast' if directory=='submission' else directory
        pair='high-contrast' if kind=='contrast' else 'epoxy-wc'
        receipt='check_output.txt' if directory=='submission' else 'receipts/'+kind+'.json'
        check(Path(directory),kind,read(receipt),read(Path(sys.argv[1])/'instances'/(pair+'.json')))
