"""Shared entities and validation for delivery instances."""
from dataclasses import dataclass, asdict
from typing import Any
@dataclass(frozen=True)
class Customer:
    id: str; x: float; y: float; address: str
    window_open: float; window_close: float; weight: float; value: float
    def __post_init__(self):
        if not self.id: raise ValueError("customer id must not be empty")
        if self.window_open > self.window_close: raise ValueError("invalid time window")
        if self.weight < 0 or self.value < 0: raise ValueError("weight/value must be non-negative")
@dataclass(frozen=True)
class Depot:
    id: str; x: float; y: float
@dataclass(frozen=True)
class Vehicle:
    id: str; capacity: float; max_working_hours: float
    def __post_init__(self):
        if self.capacity < 0 or self.max_working_hours < 0: raise ValueError("vehicle limits must be non-negative")
@dataclass(frozen=True)
class RoadEdge:
    source: str; target: str; mean_time: float; stddev: float = 0.0
    def __post_init__(self):
        if self.mean_time < 0 or self.stddev < 0: raise ValueError("edge times must be non-negative")
@dataclass
class DeliveryInstance:
    customers: list[Customer]
    depots: list[Depot]
    vehicles: list[Vehicle]
    road_edges: list[RoadEdge]
    seed: int | None = None
    metadata: dict[str, Any] | None = None
    def validate(self):
        for label, records in (("customer",self.customers),("depot",self.depots),("vehicle",self.vehicles)):
            ids=[x.id for x in records]
            if len(ids)!=len(set(ids)): raise ValueError(f"duplicate {label} ids")
        known={x.id for x in self.customers}|{x.id for x in self.depots}
        for e in self.road_edges:
            if e.source not in known or e.target not in known: raise ValueError("unknown road endpoint")
    def to_dict(self):
        return {"seed":self.seed,"metadata":self.metadata or {},"customers":[asdict(x) for x in self.customers],"depots":[asdict(x) for x in self.depots],"vehicles":[asdict(x) for x in self.vehicles],"road_edges":[asdict(x) for x in self.road_edges]}
    @classmethod
    def from_dict(cls,d):
        obj=cls([Customer(**x) for x in d.get("customers",[])],[Depot(**x) for x in d.get("depots",[])],[Vehicle(**x) for x in d.get("vehicles",[])],[RoadEdge(**x) for x in d.get("road_edges",[])],d.get("seed"),d.get("metadata",{}))
        obj.validate(); return obj
