"""Warm-up and repeated benchmark measurements using a monotonic high-resolution clock."""
import csv,json,platform,time
from pathlib import Path
from ..utils.statistics import summarize
def benchmark(function,*args,warmups=1,repeats=30,**kwargs):
    if warmups<0 or repeats<1:raise ValueError("invalid warmups/repeats")
    for _ in range(warmups):function(*args,**kwargs)
    samples=[]; result=None
    for _ in range(repeats):
        t=time.perf_counter(); result=function(*args,**kwargs); samples.append(time.perf_counter()-t)
    out=summarize(samples); out.update({"result":result,"python":platform.python_version(),"platform":platform.platform(),"timer":"time.perf_counter"}); return out
def write_benchmark_results(records,output_dir,stem="benchmark"):
    p=Path(output_dir); p.mkdir(parents=True,exist_ok=True); jp=p/f"{stem}.json"; jp.write_text(json.dumps(records,indent=2,default=str),encoding="utf-8")
    cp=p/f"{stem}.csv"
    if records:
        fields=sorted({k for row in records for k in row if k!="result"})
        with cp.open("w",newline="",encoding="utf-8") as f:
            w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows({k:r.get(k) for k in fields} for r in records)
    return jp,cp
