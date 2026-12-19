"""Dimensionless lattice check, independent of the empirical gravitational constant."""
import numpy as np, scipy, matplotlib, csv
from scipy.fft import dstn
import matplotlib.pyplot as plt
from scipy.constants import c,G,proton_mass
print(np.__version__,scipy.__version__,matplotlib.__version__)
# u=1/r outside a point source. Exact Dirichlet values on faces of [-2,2]^3
data=[]
for n in (32,64,128,192):
 h=4/n
 x=np.arange(1,n)*h-2
 a=x**2
 b=np.zeros((n-1,)*3)
 i=n//2-1
 b[i,i,i]=4*np.pi/h
 face=1/np.sqrt(4+a[:,None]+a)
 for j in (0,-1):
  b[j,:,:]+=face
  b[:,j,:]+=face
  b[:,:,j]+=face
 d=4*np.sin(np.arange(1,n)*np.pi/(2*n))**2
 den=d[:,None,None]+d[None,:,None]+d
 u=dstn(dstn(b,type=1,norm='ortho')/den,type=1,norm='ortho')
 res=6*u[1:-1,1:-1,1:-1]-b[1:-1,1:-1,1:-1]
 for k in range(3):
  w=np.moveaxis(u,k,0)
  np.moveaxis(res,k,0)[:]-=w[2:,1:-1,1:-1]+w[:-2,1:-1,1:-1]
 v=u[i:,i,i]; p=n//4
 g=(v[p-1]-v[p+1])/(2*h)
 r=x[i+1:]; mask=(r>=.75)&(r<=1.25)
 grad=(v[:-2]-v[2:])/(2*h)
 slope=-np.polyfit(np.log(r[mask]),np.log(grad[mask[:-1]]),1)[0]
 data.append([n,h,abs(v[p]-1),abs(g-1),slope,np.max(abs(res))/b[i,i,i]])
 print(data[-1])
 del u,res,b,den,w
np.savetxt('grid.csv',data,delimiter=',',header='N,h,abs_phi_error,abs_g_error,force_exponent,relative_residual',comments='')
assert data[-1][3]<.001 and abs(data[-1][4]-2)<.003
assert all(t[-1]<1e-11 for t in data)
# Independent continuous time telegraph simulation, k01=s, k10=3s
rng=np.random.default_rng(427)
for s in (1,.1):
 t=rng.exponential(1/np.array([s,3*s]),size=(300000,2))
 p=t[:,1].sum()/t.sum(); rate=t.size/t.sum()
 print('telegraph',s,p,rate)
 assert abs(p-.25)<.003 and abs(rate/(1.5*s)-1)<.01
C=c**4/(4*np.pi*G); rp=G*proton_mass/c**2
print('C, rp, eta(1fm), eta Earth',C,rp,rp/1e-15,G*5.972e24/6.371e6/c**2)
print('F_CMB',c*4.17e-14/4)
print('Yukawa x=.01,.1,1',[(1+x)*np.exp(-x) for x in (.01,.1,1)])
print('cavity',np.pi*(0.02**2)*4.17e-14*c)
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.alpha':.18,'axes.labelcolor':'#193348'})
fig,ax=plt.subplots(1,2,figsize=(8.4,3.05),layout='constrained')
a=np.array(data)
for j,l,col in [(2,'Поле','#bd5829'),(3,'Ускорение','#007777')]:
 ax[0].loglog(a[:,0],a[:,j],'o-',label=l,color=col)
ax[0].set(xticks=a[:,0],xticklabels=list(map(str,a[:,0].astype(int))),xlabel='Интервалов на ребре',ylabel='Ошибка при r = 1')
ax[0].minorticks_off(); ax[0].legend(frameon=False)
r=np.logspace(-2,1,200)
ax[1].semilogx(r,(1+r)*np.exp(-r),color='#007777',lw=2)
ax[1].set(xlabel='Расстояние r / ℓ',ylabel='Сила относительно ньютоновской',ylim=(0,1.05))
fig.savefig('grid.png',dpi=240)
H=67.4*1000/3.085677581491367e22*31557600
print('H/yr, 4H, bound on logarithmic derivative', H,4*H,(5+2*9.6)*1e-15/(4*H))
print('Saturation toy model analytic:')
for x in (1e-6,.001,.1,1.,10.):
 f=3*(1-np.tanh(x)/x)/x**2 if x>.001 else 1-2*x*x/5+17*x**4/105
 print(x,f)
# For y(r)=r*w(r), in radius units, y(0)=0 and y'(1)=1 follow from matching.
from scipy.integrate import solve_bvp
for x in (.1,1.,10.):
 t=np.linspace(0,1,70)
 sol=solve_bvp(lambda r,y:np.vstack((y[1],x*x*y[0])),
   lambda a,b:np.array([a[0],b[1]-1]),t,np.array([t,np.ones_like(t)]),tol=1e-10,max_nodes=20000)
 assert sol.success
 s=3*(1-sol.sol(1)[0])/x**2
 diff=abs(s-3*(1-np.tanh(x)/x)/x**2)
 print('BVP',x,s,diff)
 assert diff<1e-8
# One inclusion, theta=lambda=Delta=N=1, charge and its derivative
f=lambda z:-np.logaddexp(0,z-1)
z=1.e-4
q=(f(-z)-f(z))/(2*z)
dq=(2*f(0)-f(z)-f(-z))/z**2
print('charge and derivative',q,dq)
assert abs(q-1/(1+np.e))<1e-8 and abs(dq-q*(1-q))<1e-7
