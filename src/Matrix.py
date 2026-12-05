# adding 3*3 mtrices
def add_matrices(a, b):
    print("... Matrices Addition .... ")
    
    if not a or not b:
        raise ValueError("Matrices must not be empty")
    if len(a) != len(b) or any(len(r1) != len(r2) for r1, r2 in zip(a, b)):
        raise ValueError("Matrices must have the same dimensions")
    return [[x + y for x, y in zip(r1, r2)] for r1, r2 in zip(a, b)]