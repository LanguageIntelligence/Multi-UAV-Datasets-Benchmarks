"""Figure 1: engineering problem, review contribution, and prospective agenda.
The dates distinguish the completed catalog window from a future outlook.
The conceptual framework is derived from the review, not a tested integrated benchmark.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch,FancyArrowPatch
from pathlib import Path

plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"pdf.fonttype":42})
fig=plt.figure(figsize=(8.4,4.75),facecolor="white")
ax=fig.add_axes([.015,.018,.97,.964]); ax.set(xlim=(0,1),ylim=(0,1)); ax.axis("off")
ink="#202A34"; muted="#51606E"; blue="#E7EEF4"; border="#75899A"; red="#AE2A2C"; redpale="#FFF5F4"
def text(x,y,s,sz=10,bold=False,color=ink,ha="center"):
    ax.text(x,y,s,ha=ha,va="center",fontsize=sz,fontweight="bold" if bold else "normal",color=color,linespacing=1.15)
def box(x,y,w,h,fc="white",ec=border,lw=.9,rounded=.006):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f"round,pad=0,rounding_size={rounded}",facecolor=fc,edgecolor=ec,linewidth=lw))
def arrow(x1,y1,x2,y2,color=muted,lw=1.2):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle="-|>",mutation_scale=11,color=color,linewidth=lw,shrinkA=1,shrinkB=1))
# Upper mission chain:
text(.025,.968,"Engineering problem: cooperative coverage under changing conditions",12,True,ha="left")
text(.025,.915,"Representative research and resource releases, 2024–2026",9,color=muted,ha="left")
items=[(.035,"Coverage planning","Assign regions and paths"),(.36,"Mission disturbance","New task, fault or link loss"),(.685,"Adaptive execution","Reassign tasks and paths")]
w=.28; y=.753; h=.125
for x,heading,body in items:
    box(x,y,w,h,blue)
    text(x+w/2,y+.082,heading,10.5,True); text(x+w/2,y+.033,body,9)
arrow(.316,.818,.357,.818); arrow(.641,.818,.682,.818)
arrow(.825,.749,.825,.699)
# Core issue and original review synthesis: explicit red enclosure.
box(.025,.204,.95,.486,redpale,red,2.15,.01)
text(.045,.654,"REVIEW GAP",10,True,red,ha="left")
text(.5,.595,"Can the fleet maintain or recover valid coverage after a disruption?",11.2,True,red)
text(.5,.535,"Proposed task–evidence–metric framework",11.2,True)
steps=[(.05,"Task fit","Coverage and adaptation\nDirect vs supporting"),(.367,"Evidence fit","Planned, recorded or\nclosed-loop execution"),(.684,"Metric fit","Valid coverage, recovery\nand operating constraints")]
sw=.266; sy=.327; sh=.151
for x,heading,body in steps:
    box(x,sy,sw,sh,"white",border)
    text(x+sw/2,sy+.106,heading,10.8,True)
    text(x+sw/2,sy+.046,body,9.4)
arrow(.317,.407,.366,.407); arrow(.634,.407,.683,.407)
text(.5,.265,"Select compatible resources and identify missing mission evidence",10.3,True)
arrow(.5,.202,.5,.152,red)
# Future: forward-facing label, not search period.
box(.025,.02,.95,.126,"#F1F4F6",border,1)
text(.5,.108,"2027 onward: joint benchmark design (outlook)",10.8,True)
text(.5,.061,"Synchronized events, revised decisions and realized coverage outcomes",9.4)
output=Path(__file__).resolve().parent.parent/"analysis"/"figure1.pdf"
fig.savefig(output,bbox_inches=None,metadata={"Title":"Cooperative coverage and adaptive planning: review gap and contribution"})
fig.savefig(output.with_suffix(".png"),dpi=200)
plt.close(fig)
