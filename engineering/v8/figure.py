"""Technical sections drawn from the released triangle meshes."""
from geometry import *
from matplotlib import pyplot as plt
from matplotlib.path import Path as MP
from matplotlib.patches import PathPatch, Circle
import model as cad
ink='#182e45'; teal='#087f79'; pale='#a8dbd4'; gold='#e98939'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':ink,'axes.titlecolor':ink})
fig,axs=plt.subplots(1,3,figsize=(13,5),gridspec_kw={'width_ratios':[1,1.18,.84]})
fig.subplots_adjust(top=.78,bottom=.15,left=.025,right=.985,wspace=.1)
def section(ax,m,x,color):
 g=m.transform([[0,1,0,0],[0,0,1,0],[1,0,0,0]]).slice(x)
 contours=[np.vstack((a,a[:1])) for a in g.to_polygons()]
 if contours: ax.add_patch(PathPatch(MP.make_compound_path(*[MP(t,closed=True) for t in contours]),color=color,lw=.55))
def dot(ax,r):
 ax.add_patch(Circle((0,0),r,fc='white',ec=ink,lw=1.5))
 ax.plot(0,0,'.',color=ink)
T,D,P=parts()
for ax,ang in zip(axs[:2],[0,130]):
 section(ax,D,33,ink)
 section(ax,T.rotate([ang,0,0]),33,teal)
 for z in np.array(cad.ROWS)-cad.AP:
  for a,b,c,d,col in [(-16,30,-8,8,pale),(8,38,-.35,.35,ink),(37,49,-2,2,gold),(31.5,33,-2.3,2.3,ink)]:
   section(ax,box([31,a,z+c],[35,b,z+d]).rotate([ang,0,0]),33,col)
 dot(ax,3.5)
 ax.plot([-84,77],[-57.8,-57.8],color=ink,lw=.7)
 ax.set(xlim=((-51,81) if ang==0 else (-83,81)),ylim=(-61,83))
ax=axs[2]
h,l,r=crop()
section(ax,l,-11,'#dce6ee')
section(ax,l,-6,ink)
section(ax,h,-6,teal)
ax.plot([0,-14],[0,48],'--',color='white',lw=1)
dot(ax,4)
ax.annotate('50 mm',xy=(-14,48),xytext=(7,48),va='center',fontsize=10,arrowprops=dict(arrowstyle='->',color=ink))
ax.annotate('Closed stop',xy=(-5,34),xytext=(7,34),va='center',fontsize=9,arrowprops=dict(arrowstyle='->',color=ink))
ax.annotate('Open stop',xy=(-6,-33),xytext=(-31,-45),va='center',fontsize=9,arrowprops=dict(arrowstyle='->',color=ink))
ax.set(xlim=(-35,48),ylim=(-50,60))
for ax,label in zip(axs,['01    Closed','02    Open  /  130°','03    Test fixture']):
 ax.set_aspect('equal');ax.axis('off');ax.set_title(label,loc='left',fontsize=12,weight='bold',pad=10)
fig.text(.04,.906,'File Caddy    /    V8',fontsize=20,weight='bold')
fig.text(.96,.913,'SIDE SECTIONS     •     OPERATOR AT LEFT',ha='right',fontsize=10,color=teal)
fig.text(.04,.055,'Mesh sections with illustrative foam and instruments. Pivot shown in projection. Fixture shown at a larger scale.',fontsize=10)
fig.savefig('results/sections.png',dpi=135)
