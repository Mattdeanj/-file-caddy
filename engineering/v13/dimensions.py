"""V13 pocket against the two sponge readings. Illustration from model.py numbers, not a scale template."""
from model import PD,H_STRAIGHT,H_ARC,SP_W,SP_SIDE,PW,PT,LIP,RIB_H,RIB_D,EXP
import numpy as np, matplotlib; matplotlib.use('Agg')
from matplotlib import pyplot as plt
fig,ax=plt.subplots(1,3,figsize=(15,6.4)); dark='#123d42'
half=np.arcsin(SP_W/2/SP_SIDE)
for a,(name,arc) in zip(ax[:2],[('Broad edge straight: %.2f mm tall'%H_STRAIGHT,False),('Broad edge a full arc: %.1f mm tall'%H_ARC,True)]):
    a.plot([-PW/2,-PW/2,PW/2,PW/2],[PD,0,0,PD],color=dark,lw=3)
    t=np.linspace(-half,half,41); top=np.c_[SP_SIDE*np.sin(t),SP_SIDE*np.cos(t)] if arc else np.array([[-SP_W/2,H_STRAIGHT],[SP_W/2,H_STRAIGHT]])
    pts=np.vstack([[0,0],top]); a.fill(pts[:,0],pts[:,1],color='#94d6c6',ec=dark)
    a.axhline(PD,color='#c0504d',ls='--'); a.text(-33,PD+0.8,'rim and lips',color='#c0504d',fontsize=9)
    a.axhline(PD+EXP,color='#7030a0',ls=':'); a.text(-33,PD+EXP+0.8,'%.0f mm handle limit'%EXP,color='#7030a0',fontsize=9)
    for d in RIB_D: a.plot([-PW/2+4,PW/2-4],[PD-d,PD-d],color='#e08a00',lw=2)
    crown=top[:,1].max(); a.annotate('%+.2f mm at the middle'%(crown-PD),(0,crown),(8,crown+7),arrowprops=dict(arrowstyle='->',color=dark),fontsize=10)
    a.set_title(name,fontsize=11); a.set_aspect('equal'); a.set_xlim(-36,36); a.set_ylim(-4,PD+EXP+6); a.axis('off')
a=ax[2]; w=PT/2
wall=[(-w,0),(-w,PD-LIP-1.1),(-w+LIP,PD-1.1),(-w+LIP,PD)]
for d in sorted(RIB_D,reverse=True): pass
prof=[(-w,0)]
for d in sorted(RIB_D,reverse=True): prof+=[(-w,PD-d-RIB_H),(-w+RIB_H,PD-d),(-w,PD-d+1.3)]
prof+=[(-w,PD-2.6),(-w+LIP,PD-1.1),(-w+LIP,PD)]
P=np.array(prof); a.plot(P[:,0],P[:,1],color=dark,lw=3); a.plot(-P[:,0],P[:,1],color=dark,lw=3); a.plot([-w,w],[0,0],color=dark,lw=3)
a.text(0,PD-RIB_D[0],'grip ribs %.1f mm'%RIB_H,ha='center',color='#e08a00'); a.text(0,PD-1,'lips',ha='center',color='#c0504d'); a.text(0,20,'%.1f mm wide\n%.1f mm deep'%(PT,PD),ha='center',color=dark)
a.set_title('Pocket seen from the end',fontsize=11); a.set_aspect('equal'); a.set_xlim(-36,36); a.set_ylim(-4,PD+EXP+6); a.axis('off')
fig.suptitle('V13 pocket: one depth for either sponge shape',fontsize=15,color=dark); fig.savefig('results/dimensions.png',dpi=80,bbox_inches='tight')
