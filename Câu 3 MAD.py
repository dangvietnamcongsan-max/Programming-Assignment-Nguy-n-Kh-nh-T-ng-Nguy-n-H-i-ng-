def position(i,j,n):
    knightmoves=[(i+1,j+2),(i-1,j+2),(i+1,j-2),(i-1,j+-2), (i+2,j+1),(i-2,j+1),(i+2,j-1),(i-2,j-1)]
    validmoves=[(x,y) for x,y in knightmoves if 0<=x<n and 0<=y<n]
    return validmoves
print(position(2,3,4))
print(position(1,1,8))