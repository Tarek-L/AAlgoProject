"""Register ready-to-run benchmark adapters here. Keep data setup outside timed call."""
TASK_BENCHMARKS={}
def register(name):
    def deco(fn):
        if name in TASK_BENCHMARKS:raise ValueError(f"duplicate benchmark {name}")
        TASK_BENCHMARKS[name]=fn; return fn
    return deco
