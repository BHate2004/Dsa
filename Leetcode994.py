box_=[[2,1,1] ,[1,1,1], [1,1,2]]
box=box_.copy()
tracking=box.copy()
def _find_1st_rotten(box):
    for row in range(len(box[0])):
        for cols in range(len(box[1])):
            if box[row][cols]==2:
                return row,cols
row_len=len(box[0])
cols_len=len(box[1])
start_row,start_cols=_find_1st_rotten(box)
minu=0
def time_to_rotten(row,cols,tracing_box,min_):
    global minu
    if row>row_len-1 or cols>cols_len-1:
        return
    if row<=row_len-1 and  cols<=cols_len-1:
        minu=max(min_,minu)
    # move right
    if cols+1<len(box[1]) and tracing_box[row][cols+1]==1:
        tracing_box[row][cols+1]=2
        time_to_rotten(row,cols+1,tracing_box,min_+1)

    # move_left
    if cols-1>=0 and tracing_box[row][cols-1]==1:
        tracing_box[row][cols-1]=2
        time_to_rotten(row,cols-1,tracing_box,min_+1,)
    # move up
    if row-1>=0 and tracing_box[row-1][cols]==1:
        tracing_box[row-1][cols]=2
        time_to_rotten(row-1,cols,tracing_box,min_+1)
    # move down
    if row+1<len(box[0]) and tracing_box[row+1][cols]==1:
        tracing_box[row+1][cols]=2
        time_to_rotten(row+1,cols,tracing_box,min_+1)

def check_all_checked(row,cols,box):
    if row==row_len:
        return True
    if cols==cols_len:
        return check_all_checked(row+1,cols,box)
    if box[row][cols]==1:
        return False
    return check_all_checked(row+1,cols,box)

def check_all():
    time_to_rotten(start_row,start_cols,box,0)
    check=check_all_checked(0,0,box)
    if check==False:
        return -1
    else:
        return box,minu
print(check_all())





        
    
    
    
    


        
