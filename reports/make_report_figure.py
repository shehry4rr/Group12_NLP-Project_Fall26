import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
conds=["Clinical","Patient","Rewrite","Structured\nnotes","Roman\nUrdu"]
data={"Opus 5.5":[85.43,81.16,81.16,82.41,81.91],"GPT-6.1 Sol":[81.91,81.66,82.41,81.91,79.90],
      "Sonnet 5.5":[78.39,76.38,76.13,76.38,70.35],"GPT-6 Luna":[74.37,73.37,74.12,73.62,69.85]}
colors={"Opus 5.5":"#b25a24","GPT-6.1 Sol":"#2b4d86","Sonnet 5.5":"#0f6b59","GPT-6 Luna":"#7d8471"}
plt.rcParams.update({"font.family":"serif","font.size":8})
fig,ax=plt.subplots(figsize=(3.4,2.0))
x=range(len(conds))
for m,v in data.items():
    ax.plot(x,v,marker="o",ms=3.5,lw=1.2,color=colors[m],label=m)
ax.axvspan(3.5,4.5,color="#eeeeee",zorder=0)
ax.set_xticks(list(x)); ax.set_xticklabels(conds); ax.set_ylabel("Top-1 accuracy (%)")
ax.set_ylim(66,88); ax.spines[["top","right"]].set_visible(False)
ax.legend(fontsize=6.5,frameon=False,ncol=2,loc="lower left")
fig.tight_layout(); fig.savefig("top1.pdf"); print("saved")
