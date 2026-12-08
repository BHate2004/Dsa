matrix = [
    [1, 0, 0, 0],
    [1, 1, 0, 1],
    [1, 1, 0, 0],
    [0, 1, 1, 1]
]

visited=[
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
]
result=[]
def rat_in_maze(n,matrix,visited,row,cols,dir=[]):

    if cols==n-1 and row==n-1:
        result.append(dir.copy())
        return 
    if row<0 or cols<0 or cols>n-1 or row>n-1:
        return 
    # move_down
    if row+1<n and matrix[row+1][cols]==1 and visited[row+1][cols]!=1:
        dir.append('d')
        visited[row][cols]=1
        rat_in_maze(n,matrix,visited,row+1,cols,dir=dir)
        visited[row][cols]=0
        dir.pop()

    # move_right
    if cols+1<n and matrix[row][cols+1]==1 and visited[row][cols+1]!=1:
        dir.append('r')
        visited[row][cols]=1
        rat_in_maze(n,matrix,visited,row,cols+1,dir=dir)
        visited[row][cols]=0
        dir.pop()
    # move_left
    if cols-1<n and matrix[row][cols-1]==1 and visited[row][cols-1]!=1:
        dir.append('l')
        visited[row][cols]=1
        rat_in_maze(n,matrix,visited,row,cols-1,dir=dir)
        visited[row][cols]=0
        dir.pop()

    # move up
    if row-1<n and matrix[row-1][cols]==1 and visited[row-1][cols]!=1:
        dir.append('u')
        visited[row][cols]=1
        rat_in_maze(n,matrix,visited,row-1,cols,dir=dir)
        visited[row][cols]=0
        dir.pop()

rat_in_maze(4,matrix,visited,0,0)
print(result)



