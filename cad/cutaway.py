import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Arc, FancyArrowPatch
from model import *
IV='#EFE7D6'; IVD='#D9CFB8'; TEAL='#1E8C8C'; FOAM='#A9C6E6'
COL=['#D4A843','#FAFAF7','#7B3FA6','#9A9DA1','#F2A0C4']; NAME=['ProTaper Gold','#15 white','#10 purple','#08 gray','#06 pink']
def dr(ax,g,**k):
    if g.is_empty: return
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        if p.geom_type!='Polygon': continue
        from matplotlib.path import Path; from matplotlib.patches import PathPatch
        verts=list(p.exterior.coords); codes=[Path.MOVETO]+[Path.LINETO]*(len(verts)-2)+[Path.CLOSEPOLY]
        for h in p.interiors:
            hv=list(h.coords); verts+=hv; codes+=[Path.MOVETO]+[Path.LINETO]*(len(hv)-2)+[Path.CLOSEPOLY]
        ax.add_patch(PathPatch(Path(verts,codes),**k))
def rotor_section():
    b=body2d(); parts=[]
    for a in ROWS:
        z0=a-AP-PT/2; z1=a-AP+PT/2
        b=b.difference(box(-UP+FL,z0,XS+1,z1))
        for zz,s in((z0,1),(z1,-1)): parts.append(Polygon([(XS,zz),(XS,zz+s*LIP),(XS-1.0,zz+s*LIP),(XS-1.0-LIP,zz)]))
    return unary_union([b]+parts)
RS=rotor_section()
def draw(ax,th,ghosts=(),dims=None,title=''):
    T=lambda g:affinity.translate(R2(g,th),0,PH)
    Tw=lambda g:affinity.translate(g,0,PH)
    ax.axhline(0,c='#555',lw=1.2); ax.fill_between([-200,200],-8,0,color='#e6e6e6',zorder=0)
    dr(ax,Tw(cheek),fc='#F7F3E8',ec='#C9C0A8',lw=0.8,zorder=1)
    dr(ax,Tw(S),fc='none',ec='#888',lw=0.8,ls=(0,(4,3)),zorder=2)
    for g in ghosts: dr(ax,affinity.translate(R2(RS,g),0,PH),fc='none',ec='#9bb',lw=0.7,zorder=2)
    dr(ax,Tw(D),fc=IVD,ec='#444',lw=1.0,zorder=3,hatch='////')
    dr(ax,Tw(unary_union([stop_open,stop_closed])),fc='#cfc6ae',ec='#666',lw=0.6,zorder=3)
    dr(ax,T(RS),fc=IV,ec='#333',lw=1.0,zorder=5,hatch='\\\\\\\\')
    for k,a in enumerate(ROWS):
        dr(ax,T(box(-UP+FL,a-AP-PT/2+0.05,-UP+FL+48-1.0,a-AP+PT/2-0.05)),fc=FOAM,ec='#567',lw=0.7,alpha=0.75,zorder=4)
        e=18.0 if k else 19.0; hl=11.0 if k else 13.0; top=XS-1.0+e; z=a-AP
        for L,ls in((25,'-'),):
            p=np.array(T(LineString([(top-hl,z),(top-hl-L,z)])).coords); ax.plot(p[:,0],p[:,1],c='#555',lw=1.1,zorder=6)
        t21=np.array(T(Point(top-hl-21,z)).coords[0]); ax.plot(*t21,marker='|',c='k',ms=5,zorder=7)
        hw=2.0 if k else 1.25
        dr(ax,T(box(top-hl,z-hw,top,z+hw)),fc=COL[k],ec='#333',lw=0.7,zorder=7)
        dr(ax,T(box(XS,z-1.7,XS+1.6,z+1.7)),fc='#2B5FA8',ec='#124',lw=0.5,zorder=7)
    ax.plot(0,PH,marker='o',ms=9,mfc=TEAL,mec='k',zorder=9); ax.plot(0,PH,marker='+',ms=14,c='k',zorder=10)
    ax.set_aspect('equal'); ax.set_xlim(-90,74); ax.set_ylim(-26,176); ax.set_title(title,fontsize=13,weight='bold'); ax.axis('off')
def dim(ax,p0,p1,txt,off=(0,0),**k):
    ax.annotate('',xy=p0,xytext=p1,arrowprops=dict(arrowstyle='<->',lw=0.9,color='#b0302a'),zorder=20)
    ax.text((p0[0]+p1[0])/2+off[0],(p0[1]+p1[1])/2+off[1],txt,color='#b0302a',fontsize=9.5,ha='center',va='center',zorder=21,bbox=dict(fc='w',ec='none',pad=0.8,alpha=0.85),**k)
fig,axs=plt.subplots(1,3,figsize=(21,9.6))
bk=back+WALL; top=PH+C.bounds[3]+WALL
draw(axs[0],0,title='CLOSED  (files horizontal, handles inside the rear hood)')
draw(axs[1],55,title='MID-SWING  55°')
draw(axs[2],TH,title='OPEN  130°  (files lean 40° toward the operator, tray resting on the base pad)')
ax=axs[0]
dim(ax,(-UP-TOE,-5),(bk,-5),f'cabinet {bk+UP:.0f} deep, {bk+UP+TOE:.0f} with base toe')
dim(ax,(bk+6,0),(bk+6,top),f'{top:.0f} tall',rotation=90)
dim(ax,(-UP-14,0),(-UP-14,PH),f'pivot {PH:.0f}',rotation=90)
dim(ax,(-UP+FL,PH+ZT+20),(-UP+FL+48,PH+ZT+20),'sponge 48')
dim(ax,(XS,PH+ZT+29),(XS+20,PH+ZT+29),'exposed 15–20',off=(14,6))
z0=ROWS[2]-AP-PT/2+PH; ax.annotate('',xy=(-UP-5,z0),xytext=(-UP-5,z0+PT),arrowprops=dict(arrowstyle='<->',lw=0.9,color='#b0302a')); ax.text(-UP-7,z0+PT/2,'sponge 20\n(pocket 19.5)',color='#b0302a',fontsize=9,ha='right',va='center')
ax.text(-86,-12,'Section through the right-hand (25 mm) column.  Blade drawn at 25 mm; tick = tip of a 21 mm blade.\nDashed line = everything the tray and handles sweep through.  Hatched = cut plastic.',fontsize=9,va='top',color='#333')
for k,a in enumerate(ROWS): ax.text(XS+24.5,PH+a-AP,NAME[k],fontsize=8,va='center',ha='left',color='#333',zorder=30,bbox=dict(fc='w',ec='none',pad=0.5,alpha=0.8)) if False else None
ax=axs[2]
op=R2(rotor2d(),TH)
dim(ax,(op.bounds[0],-5),(bk,-5),f'{bk-op.bounds[0]:.0f} deep open  (base on counter: {bk+UP+TOE:.0f})')
ax.add_patch(Arc((0,PH),60,60,theta1=90,theta2=90+40,color='#b0302a',lw=1)); ax.plot([0,0],[PH,PH+42],c='#b0302a',lw=0.7,ls=':')
ax.text(-9,PH+36,'40°',color='#b0302a',fontsize=10)
al=np.radians(40); axd=np.array([-np.sin(al),np.cos(al)])
tip0=np.array(R2(Point(XS-1+19,ROWS[0]-AP),TH).coords[0])+[0,PH]
lipx=XS+0.2; 
ax.annotate('back-row handle to hood edge:\n%.0f mm clear, pull path moves away'%(np.hypot(lipx-tip0[0],0)),xy=tip0,xytext=(40,PH+98),fontsize=9,color='#333',arrowprops=dict(arrowstyle='->',lw=0.7),ha='center')
for k,a in enumerate(ROWS):
    p=np.array(R2(Point(XS-1+19+3,a-AP),TH).coords[0])+[0,PH]+axd*4
    ax.text(p[0]-2,p[1]+1,NAME[k],fontsize=8.5,ha='center',va='bottom',rotation=50,color='#222')
p1=np.array(R2(Point(XS,ROWS[3]-AP),TH).coords[0])+[0,PH]; p2=np.array(R2(Point(XS,ROWS[2]-AP),TH).coords[0])+[0,PH]
ax.text(-86,-12,'Row pitch 21.5 mm →  each row sits %.1f mm higher\nand %.1f mm further back than the one in front'%(p2[1]-p1[1],p2[0]-p1[0]),fontsize=9,color='#333',va='top')
ax=axs[1]
ax.add_patch(FancyArrowPatch((-40,PH+62),(-66,PH+22),connectionstyle='arc3,rad=0.3',arrowstyle='->',mutation_scale=16,color=TEAL,lw=2))
ax.text(-62,PH+60,'finger in the\ntop pocket,\nroll forward',color=TEAL,fontsize=10,ha='center')
ax.text(-86,-12,'Pivot: two 8 mm printed stub axles on the side cheeks, on the\nsame axis, %.0f mm behind the front face and %.0f mm above the counter.'%(UP,PH)+'',fontsize=9,va='top',color='#333')
plt.tight_layout(); plt.savefig('final/cutaway_section.png',dpi=120,facecolor='w',bbox_inches='tight')
print('tip0',tip0,'lip',lipx, 'rise/run',p2-p1)
