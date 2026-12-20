"""Side sections (closed, open) and the detent profile measured on the exported meshes."""
from model import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(1,3,figsize=(17,6.2))
def P(a,g,**k):
    for q in (g.geoms if hasattr(g,'geoms') else [g]): a.fill(*q.exterior.xy,**k)
ext=unary_union([Polygon([(XS,ZT),(XS,ZT+FT+TOP_ADD),(XS-1.6,ZT+FT+TOP_ADD),(XS-1.6-TOP_ADD-FT,ZT)]),Polygon([(XS,ZB),(XS,ZB-FB-BOTTOM_ADD),(XS-1.6,ZB-FB-BOTTOM_ADD),(XS-1.6-BOTTOM_ADD-FB,ZB)])])
for i,t in enumerate((0,130)):
    a=ax[i]; P(a,D,color='#b9b9b9'); P(a,stop_open,color='#8c8c8c'); P(a,stop_closed2,color='#c0504d')
    P(a,R2(body2d().union(ext),t),color='#6fa8c0',alpha=.85); P(a,R2(teeth2d(),t),color='#f6c27a',alpha=.6)
    a.plot(*cheek.exterior.xy,'k-',lw=1); a.plot(*spring_cut().exterior.xy,color='#c00000',lw=.9); a.plot(*FOLLOW,'o',color='#c00000',ms=4)
    ph=np.radians(np.arange(PHI0-TH,PHI0+.1,1)); tr=np.array([R2(Point(RF*np.cos(p),RF*np.sin(p)),t).coords[0] for p in ph]); a.plot(tr[:,0],tr[:,1],color='#7030a0',lw=3,alpha=.55)
    for y,z in SCREWS: a.plot(y,z,'+',color='#00703c',ms=10,mew=2)
    a.plot(0,0,'k+',ms=8); a.axhline(-PH,color='k',lw=1); a.set_aspect('equal'); a.invert_xaxis()
    a.set_title(('Closed' if t==0 else 'Open, 130 degrees')+'  (front at right; mm about the pivot)',fontsize=10)
ax[0].text(60,-70,'grey: dock   blue: tray   orange: 23 mm handle envelope   red: tongue slot and follower\npurple: cam track on the tray side   green +: screws   dark red: closed stop',fontsize=8,va='top')
th,dl,dr=np.load('results/profile.npy'); a=ax[2]; a.plot(th,dr,'-',color='#1f4e79',lw=2,label='follower deflection, each side (mm)')
a.set_xlabel('tray angle (degrees, 0 = closed)'); a.set_ylabel('mm'); a.grid(alpha=.4); a.legend(fontsize=8,loc='upper center'); a.set_title('Detent profile measured on the exported meshes',fontsize=10)
plt.tight_layout(rect=(0,0.05,1,1)); plt.savefig('results/sections.png',dpi=80)
