from model import *
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
fig,ax=plt.subplots(1,3,figsize=(13,5.2),facecolor='#fbfaf6')
ink='#183e42'
def fill(a,shape,color,edge=ink):
    for p in getattr(shape,'geoms',[shape]):
        if p.is_empty:continue
        a.fill(*p.exterior.xy,fc=color,ec=edge,lw=.8)
        for h in p.interiors:a.fill(*h.xy,fc='#fbfaf6',ec=edge,lw=.6)
for a,t in zip(ax[:2],[0,130]):
    fill(a,D.union(stop_open),'#bed9d5')
    fill(a,R2(body2d(),t),'#f0e6d2')
    for row,k in zip(ROWS,['#e4ae40','white','#9f6aca','#969ea0','#f593a9']):
        z=row-AP
        fill(a,R2(box(-21.6,z-9.75,XS,z+9.75),t),'#98cce7')
        fill(a,R2(box(XS-17,z-.3,XS+6,z+.3),t),ink)
        fill(a,R2(box(XS+6,z-2,XS+20,z+2),t),k)
        a.plot(*R2(box(XS,z-8.5,XS+23,z+8.5),t).exterior.xy,color='#c16c3f',lw=.85,ls='--')
    a.add_patch(Circle((0,0),3,fc=ink))
    a.set(xlim=(-85,75),ylim=(-70,86))
a=ax[2]
fill(a,cheek.difference(spring_cut()),'#bed9d5')
for y,z,r,c in [(0,0,4,ink),(1,-18,2.45,'#dc7740')]:
 a.add_patch(Circle((y,z),r,fc=c))
a.annotate('8 mm axle',xy=(0,0),xytext=(10,0),arrowprops=dict(arrowstyle='->'),color=ink)
a.annotate('Follower',xy=(1,-18),xytext=(-10,-30),arrowprops=dict(arrowstyle='->'),color=ink)
a.annotate('Spring root',xy=(30,-18),xytext=(20,-30),arrowprops=dict(arrowstyle='->'),color=ink)
a.set(xlim=(-17,42),ylim=(-34,8))
for a,title in zip(ax,['Closed  /  0°','Open  /  130°','Right cheek  /  inside detail']):
 a.axis('off');a.set_aspect('equal');a.set_title(title,fontsize=13,color=ink,fontweight='bold',loc='left')
fig.text(.03,.94,'FILE CADDY     /     V6      •      MAGNET-FREE PROTOTYPE',fontweight='bold',color=ink,fontsize=16)
fig.text(.03,.046,'Orange dashes show the tested handle envelope. Blue shows compressed foam bounds. Side sections omit side hardware and small lips.',color=ink,fontsize=11)
fig.subplots_adjust(left=.025,right=.98,bottom=.09,top=.85,wspace=.08)
fig.savefig('results/section.png',dpi=130)
