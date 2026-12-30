"""Seeded synthetic instances and noisy-address generation."""
import random, string
from .model import Customer, Depot, Vehicle, RoadEdge, DeliveryInstance
def _noisy_address(address,rng):
    words=address.split()
    if not words:return address
    i=rng.randrange(len(words)); op=rng.randrange(4); w=words[i]
    if op==0 and len(w)>2:
        j=rng.randrange(len(w)); words[i]=w[:j]+w[j+1:]
    elif op==1 and len(w)>1:
        j=rng.randrange(len(w)-1); words[i]=w[:j]+w[j+1]+w[j]+w[j+2:]
    elif op==2: words[i]={"Street":"St","Avenue":"Ave","Boulevard":"Blvd"}.get(w,w[:max(1,len(w)//2)])
    else:
        j=rng.randrange(len(w)+1); words[i]=w[:j]+rng.choice(string.ascii_lowercase)+w[j:]
    return " ".join(words)
def generate_instance(n,seed=2026,edge_probability=1.0):
    if n<0: raise ValueError("n must be non-negative")
    if not 0<=edge_probability<=1: raise ValueError("edge_probability must be in [0,1]")
    r=random.Random(seed); depot=Depot("DEPOT-0",50.,50.); customers=[]
    streets=["Oak Street","Maple Avenue","Cedar Boulevard","Main Street"]
    for i in range(n):
        customers.append(Customer(f"C{i:05d}",r.uniform(0,100),r.uniform(0,100),f"{r.randint(1,999)} {r.choice(streets)}",float(r.randint(0,8)),float(r.randint(9,18)),round(r.uniform(.2,20),2),round(r.uniform(1,500),2)))
    nodes=[depot.id]+[c.id for c in customers]; coords={depot.id:(depot.x,depot.y),**{c.id:(c.x,c.y) for c in customers}}; edges=[]
    for i,a in enumerate(nodes):
        for b in nodes[i+1:]:
            if r.random()<=edge_probability:
                ax,ay=coords[a]; bx,by=coords[b]; d=((ax-bx)**2+(ay-by)**2)**.5
                edges.extend((RoadEdge(a,b,d,.1*d),RoadEdge(b,a,d,.1*d)))
    obj=DeliveryInstance(customers,[depot],[Vehicle("V0",500,10)],edges,seed,{"generator":"smart_delivery.generation","n":n}); obj.validate(); return obj
def generate_noisy_addresses(customers,seed=2026):
    r=random.Random(seed); return [{"customer_id":c.id,"original":c.address,"noisy":_noisy_address(c.address,r)} for c in customers]
