board = [["X", "X", "X", "X"], 
         ["X", "X", "O", "X"], 
         ["X", "O", "O",'X'], 
         ["O", "O", "X", "X"]]
visited=[[0 for i in range(len(board[0]))] for i in range(len(board))]
all_zeros=[]
def find_edges(board):
    for i in range(0,len(board)):
        for j in range(0,len(board[0])):
            if i!=0 and i!=len(board)-1:
                if j==0 or j==len(board[0])-1:
                    if board[i][j]=='O':
                        all_zeros.append((i,j))
            else:
                if board[i][j]=='O':
                    all_zeros.append((i,j))
find_edges(board)

def dfs(row,cols,board,visited):
    visited[row][cols]=1
    board[row][cols]='Z'
    for p,k in ([-1,0],[1,0],[0,-1],[0,1]):
        i,j=row+p,cols+k
        if  i>=0 and i<len(board) and j>=0 and j<len(board[0]) and visited[i][j]!=1 and board[i][j]!='X':
            dfs(i,j,board,visited)

def check_zeros_boundary(boundaries):
    for i,j in boundaries:
        dfs(i,j,board,visited)
check_zeros_boundary(all_zeros)



def make_all_x(board):
    for i in range(len(board)):
        for j in range(len(board[0])):
            if board[i][j]=='X' or board[i][j]=='O':
                board[i][j]='X'
            else:
                board[i][j]='O'
make_all_x(board)
print(board)
