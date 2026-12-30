"""Mean, sample standard deviation and normal-approximation 95% CI."""
import math, statistics
def summarize(samples):
    x=[float(v) for v in samples]
    if not x:raise ValueError("at least one sample is required")
    mean=statistics.mean(x); sd=statistics.stdev(x) if len(x)>1 else 0.0; half=1.96*sd/math.sqrt(len(x))
    return {"n":len(x),"mean":mean,"stddev":sd,"ci95_low":mean-half,"ci95_high":mean+half,"ci95_half_width":half}
