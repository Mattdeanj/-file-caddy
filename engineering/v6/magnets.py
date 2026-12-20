import numpy as np
from scipy.integrate import quad
from scipy.special import j1
def f(g,b):
 def w(x):
  A=18*np.arccos(x/6)-x*np.sqrt(36-x*x)/2
  h=lambda z:z/(z*z+x*x)**1.5
  return x*A*(h(g)-2*h(g+3)+h(g+6))
 return b*b/(.8*np.pi)*quad(w,0,6,epsabs=1e-12)[0]
for g in [3,3.75,3.9,4,4.02,4.3,4.7,5,6.8,7,7.4,7.8]:
 print(g,*[round(f(g,b),4) for b in [1.31,1.465]],22.5*quad(lambda t:j1(t)**2*np.exp(-g*t/3)*(1-np.exp(-t))**2/t,0,np.inf)[0]*1.31**2)
