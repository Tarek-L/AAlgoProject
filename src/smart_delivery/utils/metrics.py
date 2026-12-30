def tour_cost(tour,matrix): return sum(matrix[tour[i]][tour[i+1]] for i in range(len(tour)-1)) if len(tour)>1 else 0.0
def is_valid_tour(tour,n,start=0): return len(tour)==n+1 and tour[0]==start and tour[-1]==start and set(tour[:-1])==set(range(n))
def approximation_ratio(heuristic_cost,optimum_cost):
    if optimum_cost==0:return 1.0 if heuristic_cost==0 else float("inf")
    return heuristic_cost/optimum_cost
