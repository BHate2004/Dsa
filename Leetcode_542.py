from queue_ import queue
adjacency_matrix = [
    [1, 1, 1],
    [1, 0, 1],
    [0, 1, 0]]
new_ad=adjacency_matrix.copy()

visited=[[0 for i in range(len(adjacency_matrix[0]))] for i in range(len(adjacency_matrix))]
res=[]
def find_zero(matrix):
    global res
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j]==0:
                res.append([i,j])
                visited[i][j]=1
find_zero(adjacency_matrix)


def find_min_distance(adjacency_matrix,visited,new_ad):
    q=queue()
    for i in res:
        q.enque((i,0))
    while q.n!=0:
        (rows,cols),dis=q.pop()
        new_ad[rows][cols]=dis
        for i_,j_ in ([-1,0],[1,0],[0,-1],[0,1]):
            row,col=rows+i_,cols+j_
            if  row<len(adjacency_matrix) and row>=0 and col>=0 and col<len(adjacency_matrix) and visited[row][col]!=1 and adjacency_matrix[row][col]!=0:
                q.enque(([row,col],dis+1))
                visited[row][col]=1
            else:
                continue
    return new_ad



print(find_min_distance(adjacency_matrix,visited,new_ad))