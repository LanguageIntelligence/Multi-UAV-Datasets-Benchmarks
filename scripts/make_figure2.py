"""Regenerate Figure 2 from the frozen companion catalog (Python, matplotlib)."""
import argparse
import csv
from pathlib import Path
from collections import Counter
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np

p = argparse.ArgumentParser()
p.add_argument("--catalog-dir", type=Path, default=Path(__file__).resolve().parent.parent / "data")
p.add_argument("--output", type=Path, default=Path(__file__).resolve().parent.parent / "analysis" / "figure2.pdf")
args = p.parse_args()

def read(name):
    with (args.catalog_dir / name).open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

resources = read("resource_catalog.csv")
matrix = {r["resource_id"]:r for r in read("benchmark_design_matrix.csv")}
assert len(resources) == len(matrix) == 53
route = lambda r: (bool(r["data"].strip()), bool(r["code"].strip()))
groups = ["A","B","C","D","E"]
routecats = [(True,False),(False,True),(True,True)]
counts = {g: Counter(route(r) for r in resources if r["category"]==g) for g in groups}
assert sum(sum(c.values()) for c in counts.values())==53
assert all(c[(False,False)]==0 for c in counts.values())
A = [r for r in resources if r["category"]=="A"]
task = lambda r: (matrix[r["id"]]["coverage"]=="direct",matrix[r["id"]]["adaptation"]=="direct")
cells = {k: [r for r in A if task(r)==k] for k in [(True,False),(True,True),(False,False),(False,True)]}
assert [len(cells[k]) for k in [(True,False),(True,True),(False,False),(False,True)]]==[7,2,4,3]
assert [r["id"] for r in cells[(True,True)]]==["A11","A15"]

plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,
                     "pdf.fonttype":42,"axes.spines.top":False,"axes.spines.right":False,
                     "axes.spines.left":False,"axes.spines.bottom":False})
ink="#202A35"; muted="#53616C"; pale="#E8EEF2"; deep="#234E77"; aqua="#92B5C7"
fig = plt.figure(figsize=(8.4,4.3),facecolor="white")
# A. Exclusive access types for the complete catalog
ax = fig.add_axes([.225,.245,.32,.60])
names=["A  Planning/mission","B  Perception","C  State/map/network","D  Routing transfer","E  Auxiliary"]
y=np.arange(5)
ax.axhspan(-.44,.44,color="#F1F5F8",zorder=0)
left=np.zeros(5)
for k,col,hatch,label in zip(routecats,[pale,aqua,deep],["","///",""],["Data only","Code only","Data + code"]):
    vals=np.array([counts[g][k] for g in groups])
    ax.barh(y,vals,left=left,height=.55,color=col,edgecolor="#667480",linewidth=.55,
            hatch=hatch,label=label,zorder=3)
    for j,v in enumerate(vals):
        if v:
            ax.text(left[j]+v/2,j,str(v),ha="center",va="center",
                    color="white" if k==(True,True) else ink,fontsize=9,fontweight="semibold",zorder=4)
    left+=vals
for j,total in enumerate(left):
    ax.text(total+.25,j,f"{int(total)}",va="center",fontsize=9,fontweight="bold",color=ink)
ax.set_yticks(y,names)
ax.tick_params(axis="y",length=0,pad=5,labelcolor=ink)
ax.get_yticklabels()[0].set_fontweight("bold")
ax.set_xlim(0,18.5)
ax.set_ylim(4.6,-.6)
ax.set_xticks([0,4,8,12,16])
ax.tick_params(axis="x",length=0,labelsize=9,labelcolor=muted)
ax.grid(axis="x",color="#DCE2E6",linewidth=.6,zorder=1)
ax.set_xlabel("Resources (n)",fontsize=9,color=muted,labelpad=4)
fig.text(.037,.93,"(a) Catalog and access",fontsize=12,fontweight="bold",color=ink)
fig.text(.037,.875,"53 resources across five groups",fontsize=10,color=muted)
handles, labels=ax.get_legend_handles_labels()
fig.legend(handles,labels,loc="lower left",bbox_to_anchor=(.030,.045),ncol=3,frameon=False,
           fontsize=9,handlelength=1.4,columnspacing=1.1,handletextpad=.5)
# B. 2x2 direct-task matrix; joint category annotated by source IDs
bx=fig.add_axes([.655,.255,.31,.505])
bx.set_xlim(0,2); bx.set_ylim(0,2); bx.set_axis_off()
for cov,adapt in cells:
    x=int(adapt); y=int(cov); count=len(cells[(cov,adapt)])
    joint=cov and adapt
    bx.add_patch(Rectangle((x+.025,y+.025),.95,.95,facecolor=deep if joint else "#F0F3F5",
                           edgecolor=deep if joint else "#B5C0C8",linewidth=1.1))
    c="white" if joint else ink
    bx.text(x+.5,y+.63,str(count),ha="center",va="center",color=c,fontsize=20,fontweight="bold")
    rr=Counter(route(r) for r in cells[(cov,adapt)])
    if joint:
        bx.text(x+.5,y+.30,"1 data + code\n1 code only",ha="center",va="center",color=c,fontsize=9,linespacing=1.12)
    else:
        lab={(True,False):"Coverage only",(False,True):"Adaptation only",(False,False):"Neither direct"}[(cov,adapt)]
        bx.text(x+.5,y+.31,lab,ha="center",va="center",color=c,fontsize=8.5)
bx.text(.5,2.05,"No",ha="center",va="bottom",fontsize=9,color=muted)
bx.text(1.5,2.05,"Yes",ha="center",va="bottom",fontsize=9,color=muted)
bx.text(1,2.23,"Direct adaptation",ha="center",va="bottom",fontsize=10,color=ink)
bx.text(-.055,1.5,"Yes",ha="right",va="center",fontsize=9,color=muted)
bx.text(-.055,.5,"No",ha="right",va="center",fontsize=9,color=muted)
bx.text(-.32,1,"Direct coverage",ha="center",va="center",rotation=90,fontsize=10,color=ink)
fig.text(.596,.93,"(b) Direct mission tasks",fontsize=12,fontweight="bold",color=ink)
fig.text(.596,.875,"16 Group A resources",fontsize=10,color=muted)
fig.text(.64,.16,"Joint-task resources",fontsize=9.5,fontweight="bold",color=deep)
fig.text(.64,.105,"A11  CoreSense — data + code",fontsize=9,color=ink)
fig.text(.64,.057,"A15  ROS 2 CARIC — code only",fontsize=9,color=ink)
fig.savefig(args.output, bbox_inches=None, metadata={"Title":"Resource access and direct mission-task coverage"})
fig.savefig(args.output.with_suffix(".png"), dpi=200)
plt.close(fig)
