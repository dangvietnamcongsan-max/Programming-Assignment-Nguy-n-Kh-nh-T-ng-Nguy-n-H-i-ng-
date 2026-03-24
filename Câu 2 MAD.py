#1
def product(M, N):
    res = [[0, 0], [0, 0]]
    for i in range(2):
        for j in range(2):
            res[i][j] = M[i][0] * N[0][j] + M[i][1] * N[1][j]
    return res

#2
def compute_An_Bn(n):
    A = [[1, 3], [2, -1]]
    B = [[2, 1], [1, 4]]
    
    An = [[1, 0], [0, 1]] 
    Bn = [[0, 0], [0, 0]] 
    
    def subtract(M, N):
        return [[M[i][j] - N[i][j] for j in range(2)] for i in range(2)]
        
    def scale_subtract(M, N, scalar):
        return [[M[i][j] - scalar * N[i][j] for j in range(2)] for i in range(2)]

    for _ in range(n):
        An_A = product(An, A)
        Bn_B = product(Bn, B)
        Bn_A = product(Bn, A)
        An_B = product(An, B)
        

        next_An = scale_subtract(An_A, Bn_B, 7)
        next_Bn = subtract(Bn_A, An_B)
        
        An, Bn = next_An, next_Bn
        
    return An, Bn
if __name__ == "__main__":
    print("Result")
    

    M = [[1, 2], [3, 4]]
    N = [[5, 6], [7, 8]]
    print("1. the product of matrix M and N:")
    P = product(M, N)
    for row in P:
        print(row)
        
    n = 3 
    An, Bn = compute_An_Bn(n)
    
    print(f"\n2. output with n = {n}:")
    print("Matrix An:")
    for row in An:
        print(row)
        
    print("Matrix Bn:")
    for row in Bn:
        print(row)