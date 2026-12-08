import copy
chess_box=[['*' for i in range(4)] for i in range(4)]
def check_condition(n,chess_box,col,row):
    # check left_side
    cols=col-1
    while cols>=0:
        if chess_box[row][cols]=='q':
            return False
        else:
            cols-=1

    # check upper_diagonal
    u_row=row-1
    u_cols=col-1
    while u_row>=0 and u_cols>=0:
        if chess_box[u_row][u_cols]=='q':
            return False
        else:
            u_row-=1
            u_cols-=1

    # check_lower_diagonal
    new_row=row+1
    new_cols=col-1
    while new_cols>=0 and new_row<=n-1:
        if chess_box[new_row][new_cols]=='q':
            return False
        else:
            new_cols-=1
            new_row+=1
    return True
ret=[]
def n_quuens(chess_box,n,cols=0):
    if cols==n:
        ret.append(copy.deepcopy(chess_box))        
        return 
    for row in range(n):
        if check_condition(n,chess_box,cols,row):
            chess_box[row][cols]='q'
            n_quuens(chess_box,n,cols+1)
            chess_box[row][cols]='*' 

print(n_quuens(chess_box,4,0,))
for board in ret:
    for r in board:
        print(' '.join(r))

        print()
    print('---------')
    print()








