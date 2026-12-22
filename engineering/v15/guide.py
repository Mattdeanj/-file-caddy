"""Right-side view of actual mating outlines looking toward the left cheek."""
from model import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
fig=plt.figure(figsize=(12,6.6),facecolor='#f6f7f4')
ink='#13323c';teal='#14776e'; amber='#ffb147'
fig.text(.041,.906,'File Caddy   /   15',color=teal,fontsize=15,weight='bold')
fig.text(.96,.909,'RIGHT SIDE   •   FRONT TO YOUR LEFT',ha='right',fontsize=10,color=ink,weight='bold')
fig.text(.041,.828,'Fit the cheek with the dock lying on its left side',fontsize=21,color=ink,weight='bold')
def draw(ax,g,c):
    for a in getattr(g,'geoms',[g]):
        ax.fill(*a.exterior.xy,color=c,lw=0)
        for hole in a.interiors:ax.fill(*hole.xy,color='#f6f7f4',lw=0)
for i,(head,foot) in enumerate([('1   Seat the axle','Hold the tray 60–75° open. Tip the top\nof the cheek 16° toward the front.'),('2   Twist clockwise','Keep the cheek flat. Turn until the\nbase lines up and the tab clicks.'),('3   Check the latch','The tooth sits beside the gold block.\nFor removal, push up and turn back.')]):
    x=.04+.319*i
    ax=fig.add_axes([x,.205,.29,.505]);ax.axis('off');ax.set_aspect('equal')
    ax.set_xlim(-82,95);ax.set_ylim(-71,92)
    fig.text(x,.735,head,fontsize=15,weight='bold',color=ink)
    fig.text(x,.112,foot,fontsize=11,color=ink,linespacing=1.45)
    def turn(g):return affinity.rotate(g,TWIST if i==0 else 0,origin=(0,AXLE_UP))
    if i!=2:
        draw(ax,D.union(stop_open),'#b7cbc9')
        draw(ax,R2(body2d(),67),'#d9e4e2')
    draw(ax,turn(plate_shape().difference(spring_cut())),teal)
    for yz in STUDS:
        draw(ax,Point(*yz).buffer(HEAD),amber)
    draw(ax,PIN,amber)
    if i!=2:
        ax.plot(0,.25,'+',color='white',markersize=11,mew=1.6)
        if i==0:ax.add_patch(FancyArrowPatch((-10,65),(28,78),connectionstyle='arc3,rad=-0.33',arrowstyle='-|>',color=ink,mutation_scale=18,lw=2))
        else: ax.plot([12,12],[-64,-57],c=ink,lw=1.4)
    else:
        ax.set_xlim(-2,30);ax.set_ylim(-71,-40)
        ax.annotate('',(7,-56.3),(7,-63),arrowprops=dict(arrowstyle='-|>',color=ink,lw=2,mutation_scale=16))
        ax.text(7,-65,'Lift to release',ha='center',color=ink,fontsize=10,weight='bold')
fig.text(.04,.035,'Teal = removable cheek     •     Gold = fixed posts and latch block     •     Colors are for illustration only.',fontsize=10,color=teal)
fig.savefig('results/assembly.png',dpi=145)
