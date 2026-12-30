import argparse,json
from pathlib import Path
from smart_delivery.generation import generate_instance,generate_noisy_addresses
from smart_delivery.io import save_instance
def main():
 p=argparse.ArgumentParser(); p.add_argument('--output',default='data/generated'); p.add_argument('--seed',type=int,default=2026); p.add_argument('--sizes',type=int,nargs='+',default=[8,10,12,15,20,100,1000,10000]); a=p.parse_args(); out=Path(a.output); out.mkdir(parents=True,exist_ok=True); manifest=[]
 for i,n in enumerate(a.sizes):
  seed=a.seed+i; obj=generate_instance(n,seed); ip=out/f'instance_n{n}_seed{seed}.json'; save_instance(obj,ip); np=out/f'noisy_addresses_n{n}_seed{seed}.json'; np.write_text(json.dumps(generate_noisy_addresses(obj.customers,seed+100000),indent=2),encoding='utf-8'); manifest.append({'n':n,'seed':seed,'instance':ip.name,'noisy_addresses':np.name,'noisy_seed':seed+100000}); print('wrote',ip)
 (out/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
if __name__=='__main__':main()
