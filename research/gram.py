from fractions import Fraction as Q
from math import lcm
from pathlib import Path
from itertools import chain
import numpy as np
import sys,json
from scipy.linalg import eigvalsh

def data(p):
    X=json.loads((p/'structure.json').read_text())
    cert=json.loads((p/'certificate.json').read_text())
    def common(v):
        w=[Q(x) for x in v.ravel()]
        n=lcm(*(x.denominator for x in w))
        return np.array([int(n*x) for x in w],object).reshape(v.shape),n
    v,d=common(np.array(X['vertices'],object))
    u,m=common(np.array(cert['dirichlet_fields'],object))
    print('length and field scale',d,m)
    tet=np.array(X['tetrahedra'])
    r=tet[:,:4]
    A,B,C=(v[r[:,1:]]-v[r[:,:1]]).transpose(1,0,2)
    def cross(a,b):
        return np.array([a[:,i]*b[:,j]-a[:,j]*b[:,i] for i,j in ((1,2),(2,0),(0,1))]).T
    co=np.stack([cross(B,C),cross(C,A),cross(A,B)],axis=1)
    vol=(co[:,0]*A).sum(axis=-1)
    assert all(vol!=0) and sum(abs(vol))==6*d**3
    L=lcm(*set(abs(vol)))
    print('determinants',set(vol),'lcm',L)
    G=u[:,r,:].transpose(1,0,3,2)
    J=(G[:,:,:,1:]-G[:,:,:,:1])@co[:,None]
    D=J.trace(axis1=2,axis2=3)
    H=(J+J.transpose(0,1,3,2)).reshape(len(r),6,9)

    U=np.concatenate([G,G.sum(axis=3,keepdims=True)],axis=3).reshape(len(r),6,-1)
    out=[]
    for phase in (0,1):
        ids=np.where(tet[:,4]==phase)[0]
        def qform(f,w):
            Z=f[ids].transpose(1,0,2).reshape(6,-1)
            return Z@(f[ids]*w[ids,None,None]).reshape(len(ids),6,-1).transpose(0,2,1).reshape(-1,6)
        M=qform(U,abs(vol))
        T=qform(D[:,:,None],L//abs(vol))
        S=qform(H,L//abs(vol))
        # times 120 d^3 m^2 L
        out.append([T*(20*d*d),S*(10*d*d),M*L])
    return np.array(out,object)
def mats(r,e,a,b):
    ma=1
    mb=e*(1+a)/(1+b)
    return ((2*a/(1-2*a),ma,1),(mb*2*b/(1-2*b),mb,r))
