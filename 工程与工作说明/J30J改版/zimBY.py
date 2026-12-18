import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import spsolve
def solve(w=.205,g=.25,r=1.,h=.30,er=4.5,mesh=.009,upper=False):
 # Half section with odd mode symmetry, +1 and -1 V. dimensions mm
 def axis(knots):
  return np.unique(np.concatenate([np.linspace(a,b,max(2,int(abs(a-b)/st)+1)) for a,b,st in knots]))
 x=axis([(0,g/2,mesh),(g/2,g/2+w,mesh/2),(g/2+w,r,mesh*1.5),(r,4,.06)])
 y=axis([(-3,-.55,.06),(-.55,0,mesh*1.6),(0,.035,mesh/2),(.035,.035+h,mesh),(.035+h,.07+h,mesh),(.07+h,3,.06)])
 X,Y=np.meshgrid(x,y)
 pos=(X>=g/2-1e-8)&(X<=g/2+w+1e-8)&(Y>=-1e-8)&(Y<=.03500001)
 fixed=pos|(X==0)|((Y>=.035+h-1e-8)&(Y<=.07+h+1e-8)&(X<=r+1e-8))
 if upper:fixed|=(Y<=-.55+1e-8)
 def dual(a):return np.diff(np.r_[a[0],(a[1:]+a[:-1])/2,a[-1]])
 I=np.arange(X.size).reshape(X.shape)
 a=np.r_[I[:,:-1].ravel(),I[:-1,:].ravel()];b=np.r_[I[:,1:].ravel(),I[1:,:].ravel()]
 c=np.r_[(dual(y)[:,None]/np.diff(x)).ravel(),(dual(x)/np.diff(y)[:,None]).ravel()]
 A=sp.coo_matrix((np.r_[c,c,-c,-c],(np.r_[a,b,a,b],np.r_[a,b,b,a])),shape=(X.size,X.size)).tocsr()
 v=pos.ravel().astype(float);f=~fixed.ravel()
 v[f]=spsolve(A[f][:,f],-(A@v)[f])
 return 2*376.7303/(er**.5*(v@(A@v)))
if __name__=='__main__':
 for gap,r in [(.816,.90),(.551,.615),(.581,.70)]:
  print(gap,2*r,solve(.204,gap,r,mesh=.0045),solve(.204,gap,r,mesh=.0045,upper=True))
