import argparse
from smart_delivery.benchmarks.tasks import TASK_BENCHMARKS
from smart_delivery.benchmarks.runner import benchmark,write_benchmark_results
def main():
 p=argparse.ArgumentParser(); p.add_argument('--output',default='results'); p.add_argument('--seed',type=int,default=2026); p.add_argument('--repeats',type=int,default=30); p.add_argument('--modules',nargs='*',default=list('ABCDEF')); p.add_argument('--tasks',nargs='*',default=[]); a=p.parse_args(); names=a.tasks or [x for x in TASK_BENCHMARKS if x[0] in a.modules]; rows=[]
 for name in names:
  if name not in TASK_BENCHMARKS: print(f'SKIP {name}: no benchmark adapter registered'); continue
  row=benchmark(TASK_BENCHMARKS[name],repeats=a.repeats); row.update(task=name,seed=a.seed); rows.append(row)
 if rows:write_benchmark_results(rows,a.output)
 else:print('No benchmark adapters registered. Add completed tasks in benchmarks/tasks.py.')
if __name__=='__main__':main()
