"""Draw the uncompressed design input. This image is not a scale template."""
from model import SP_W as W,SP_H as H,SP_T as T
from matplotlib import pyplot as plt
from matplotlib.patches import Polygon,Rectangle
import numpy as np
fig,ax=plt.subplots(figsize=(10,5.3))
fig.patch.set_facecolor('#f4f8f7')
dark='#123d42';green='#10746d';line='#719492'
ax.set(xlim=(-45,90),ylim=(-9,66),aspect='equal');ax.axis('off')
ax.add_patch(Polygon([(-W/2,H),(W/2,H),(0,0)],fc='#94d6c6',ec=dark,lw=2))
ax.add_patch(Rectangle((45,0),T,H,fc='#94d6c6',ec=dark,lw=2))
def dim(a,b,at,label,rot=0):
    ax.annotate('',xy=a,xytext=b,arrowprops=dict(arrowstyle='<->',color=dark,lw=1.2))
    ax.text(*at,label,ha='center',va='center',color=dark,rotation=rot,fontsize=12,fontweight='bold')
dim((-24,56),(24,56),(0,60),'48 mm across')
dim((45,56),(65,56),(55,60),'20 mm thick')
dim((-30,0),(-30,H),(-34,H/2),'%.2f mm high'%H,90)
ax.plot([-28,0],[0,0],ls='--',color=line)
ax.plot([0,0],[0,H],ls='--',color=dark)
ax.plot([0,3,3],[H-3,H-3,H],color=dark)
ax.text(17.5,H/2,'%.1f mm side'%np.hypot(W/2,H),rotation=np.degrees(np.arctan2(H,W/2)),ha='center',va='center',color=green,fontsize=12)
for x,t in [(0,'FRONT'),(55,'END')]:ax.text(x,-6,t,color=green,fontsize=11,ha='center',weight='bold')
fig.suptitle('V12   /   Uncompressed sponge assumption',color=dark,fontsize=18,weight='bold')
fig.savefig('results/dimensions.png',dpi=140,bbox_inches='tight',pad_inches=.15)
