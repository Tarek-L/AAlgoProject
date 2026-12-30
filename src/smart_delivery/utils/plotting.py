"""Optional Matplotlib plotting utilities."""
from pathlib import Path
def plot_series(x,series,*,xlabel,ylabel,title,output,log_x=False,log_y=False):
    try: import matplotlib.pyplot as plt
    except ImportError as e: raise RuntimeError("Install with pip install -e '.[plots]'") from e
    fig,ax=plt.subplots()
    for label,y in series.items():ax.plot(x,y,marker="o",label=label)
    if log_x:ax.set_xscale("log")
    if log_y:ax.set_yscale("log")
    ax.set(xlabel=xlabel,ylabel=ylabel,title=title); ax.grid(True,which="both",alpha=.25); ax.legend()
    p=Path(output); p.parent.mkdir(parents=True,exist_ok=True); fig.tight_layout(); fig.savefig(p,dpi=160); plt.close(fig); return p
