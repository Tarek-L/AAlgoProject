import pytest
from smart_delivery.generation import generate_instance,generate_noisy_addresses
from smart_delivery.io import save_instance,load_instance
from smart_delivery.utils.graph_utils import distance_matrix
from smart_delivery.utils.statistics import summarize
from smart_delivery.utils.metrics import approximation_ratio,is_valid_tour
from smart_delivery.utils.input_utils import validate_points,validate_intervals,validate_square_matrix
def test_generation_reproducible(): assert generate_instance(5,77).to_dict()==generate_instance(5,77).to_dict()
def test_generation_size(): assert len(generate_instance(8,4).customers)==8
def test_json_round_trip(tmp_path):
 x=generate_instance(4,9); assert load_instance(save_instance(x,tmp_path/'i.json')).to_dict()==x.to_dict()
def test_noisy_reproducible():
 x=generate_instance(5,3); assert generate_noisy_addresses(x.customers,8)==generate_noisy_addresses(x.customers,8)
def test_distance_matrix(): assert distance_matrix([(0,0),(3,4)])==[[0.0,5.0],[5.0,0.0]]
def test_statistics(): assert summarize([1,2,3])['mean']==2
def test_validators():
 assert validate_points([(1,2)])==[(1.0,2.0)]; assert validate_intervals([(1,2)])==[(1,2)]; validate_square_matrix([[0,1],[1,0]])
 with pytest.raises(ValueError):validate_square_matrix([[0,1]])
def test_metrics(): assert is_valid_tour([0,1,2,0],3); assert approximation_ratio(12,10)==1.2
