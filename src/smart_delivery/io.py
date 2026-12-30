"""JSON instance and CSV customer IO."""
import csv, json
from pathlib import Path
from .model import DeliveryInstance, Customer
def save_instance(instance, path):
    p=Path(path); p.parent.mkdir(parents=True,exist_ok=True); instance.validate(); p.write_text(json.dumps(instance.to_dict(),indent=2),encoding="utf-8"); return p
def load_instance(path): return DeliveryInstance.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))
def save_customers_csv(customers, path):
    p=Path(path); p.parent.mkdir(parents=True,exist_ok=True); fields=list(Customer.__dataclass_fields__)
    with p.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows({k:getattr(c,k) for k in fields} for c in customers)
    return p
def load_customers_csv(path):
    with Path(path).open(newline="",encoding="utf-8") as f:
        return [Customer(r["id"],float(r["x"]),float(r["y"]),r["address"],float(r["window_open"]),float(r["window_close"]),float(r["weight"]),float(r["value"])) for r in csv.DictReader(f)]
