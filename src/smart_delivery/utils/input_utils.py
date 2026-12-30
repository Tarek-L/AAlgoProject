"""Validation and normalization helpers shared by task modules."""
def require_non_negative(value,name):
    if value<0: raise ValueError(f"{name} must be non-negative")
def validate_points(points):
    out=[]
    for i,p in enumerate(points):
        if len(p)!=2: raise ValueError(f"point {i} must contain x and y")
        out.append((float(p[0]),float(p[1])))
    return out
def validate_intervals(intervals):
    out=[]
    for a,b in intervals:
        if a>b: raise ValueError("interval start exceeds finish")
        out.append((a,b))
    return out
def validate_square_matrix(matrix,allow_infinity=True):
    n=len(matrix)
    if any(len(row)!=n for row in matrix): raise ValueError("matrix must be square")
    for row in matrix:
        for x in row:
            if x<0: raise ValueError("matrix entries must be non-negative")
            if not allow_infinity and x==float("inf"): raise ValueError("infinite entry not allowed")
    return matrix
