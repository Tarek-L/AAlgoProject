"""Graph representation helpers; graph algorithms belong in task modules."""
import math
def euclidean_distance(a,b): return math.hypot(a[0]-b[0],a[1]-b[1])
def distance_matrix(points):
    pts=list(points); n=len(pts); m=[[0.0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1,n): m[i][j]=m[j][i]=euclidean_distance(pts[i],pts[j])
    return m
def adjacency_matrix(node_ids,edges,directed=True):
    idx={x:i for i,x in enumerate(node_ids)}; n=len(idx); m=[[float("inf")]*n for _ in range(n)]
    for i in range(n):m[i][i]=0.0
    for e in edges:
        if e.source not in idx or e.target not in idx: raise ValueError("unknown edge endpoint")
        i,j=idx[e.source],idx[e.target]; m[i][j]=min(m[i][j],e.mean_time)
        if not directed:m[j][i]=min(m[j][i],e.mean_time)
    return m
