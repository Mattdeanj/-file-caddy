"""Independent statics and quasi-steady ramp work. Units g mm N rad mJ."""
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.signal import savgol_filter
np.set_printoptions(precision=4,suppress=True)
for d in [.6,.8,1]:
 print('V6 free degrees',d,[round(np.degrees(2*np.arcsin((mouth-.65-r*d)/(2*np.sqrt(325))))-post,3) for mouth,r,post in [(4.27,1.8,5.6),(2.75,1,3.3)]])
(m,y,z),(d,u,_),(p,v,_)=np.loadtxt('mass.txt')
A,D=np.loadtxt('cam.csv',delimiter=',').T
rad=np.deg2rad(A)
M=m+30
W=(M+d+p)*.00981
Y=(m*y+30*9.8)/M
Z=(m*z+30*7.15)/M
def moment(y,z,t):
 return -.00981*M*(y*np.cos(t)-z*np.sin(t))
G=moment(Y,Z,rad)
B=(-G+.00981*(d*u+p*v))/W
ix=lambda deg:np.argmin(abs(A-deg))
c,o=ix(0),ix(130)
lip=69.3*np.sin(rad)-30.2*np.cos(rad)
grip=55.3*np.cos(rad)-np.sin(rad)
print('CG reversal, W',Y,Z,np.degrees(np.arctan2(Y,Z)),W)
print('gravity, CG, arms',G[[c,o]],B[[c,o]],grip[c],lip[o])
print('slide, tip, lift, press',.25*W,W*(B[c]+35)/(57.772+grip[c]),W*(64.886-B[o])/(64.886+lip[o]),W*(B[o]+35)/(lip[o]-35))
a=np.deg2rad(40)
print('slide axial pull, push',*[.25*W/(np.sin(a)+i*.25*np.cos(a)) for i in [1,-1]])
for E,mu in [(2400,.2),(3000,.3),(3500,.35)]:
 k=E*6*2.2**3/(4*40**3)
 def wedge(s):return (s+mu)/(1-mu*s)
 def cam(h,angle):return 26*k*h*wedge(np.tan(np.deg2rad(angle)))
 U=cam(.79,35)-G[ix(4.5)]
 V=cam(1.48,40)+G[ix(124)]
 print('E, mu, k',E,mu,k)
 print('table reproduction old levers',np.array([U/grip[c],V/lip[o],(G[o]+cam(.975,40))/54.15,V/54.15,V/31.85,cam(.79,12)+G[ix(5.5)],cam(1.48,15)-G[ix(123)]]))
 for gap,bearing,ratio,shift in [(1,0,1,0),(1,2,1,0),(.6,2,1,0),(1.4,2,1,0),(1,2,.75,0),(1,2,1,1.236)]:
  g=moment(Y+shift,Z,rad)
  slope=savgol_filter(D,11,1,deriv=1,delta=13*(rad[1]-rad[0]))
  force=2*k*ratio*np.maximum(0,D-(gap-1)/2)
  def res(direction):return force*13*wedge(slope*direction)+bearing-direction*g
  plus,minus=res(1),res(-1)
  i=c+np.argmax(plus[c:ix(24)])
  j=ix(98)+np.argmax(minus[ix(98):o+1])
  print('gap bearing kScale CGshift',gap,bearing,ratio,shift,'peaks deg, Nmm, forces (open close pink-start pink-release rotary-release)',np.array([A[i],A[j],plus[i],minus[j],plus[i]/grip[i],minus[j]/lip[j],minus[o]/50.15,minus[j]/50.15,minus[j]/35.85]))
  for sense,start,end,r in [(-1,24,0,minus),(1,98,130,plus)]:
   sl=slice(ix(start),ix(end)+sense,sense)
   work=cumulative_trapezoid(r[sl],rad[sl]*sense,initial=0)
   print(start,'peak deficit Nmm, angle, required initial KE mJ, net work required mJ',np.array([r[sl].max(),A[sl][np.argmax(r[sl])],work.max(),work[-1]]))
