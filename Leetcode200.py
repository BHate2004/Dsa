# grid = [[0,1,1,0,1,1], 
#         [0,0,1,0,0,0],
#         [0,0,0,0,0,0], 
#         [1,1,0,1,1,0], 
#         [0,0,0,0,1,0]]
grid = [
    [1, 1, 0, 0, 0],
    [1, 0, 0, 0, 0],
    [0, 0, 1, 1, 0],
    [0, 0, 1, 0, 0]
]
visites=[[0 for i in range(len(grid[0]))] for i in range(len(grid))]
len_row=len(grid)
len_cols=len(grid[0])
def dfs(grid,visites,index: list |tuple,all_vals=None,start=0):
    if all_vals is None:
        all_vals=[]
    i,j=index
    visites[i][j]=1
    all_vals.append((i,j))
    check=[(0,-1),(0,1),(-1,0),(1,0)]
    for row,cols in check:
        x,y=i+row,j+cols
        if x>=0 and y>=0 and x<len_row and y<len_cols and  visites[x][y]!=1 and grid[x][y]==1:
            dfs(grid,visites,[x,y],all_vals,start+1)
    all_tuple_vals=[]
    if start==0:
        i,j=all_vals[0]
        for x,y in all_vals:
            x_,y_=x-i,y-j
            all_tuple_vals.append((x_,y_))
    return tuple(all_tuple_vals )

def check_unique_island(grid,visites):
    all_set=set()
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if visites[i][j]==1:
                continue
            if grid[i][j]==1:
                is_land=dfs(grid,visites,[i,j])
                if is_land not in all_set:
                    all_set.add(is_land)
    return len(all_set )
print(check_unique_island(grid,visites))