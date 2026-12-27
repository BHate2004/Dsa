image_=[[1,1,1],[1,1,0],[1,0,1]]
image=image_.copy()
cols_len=len(image[0])
row_len=(len(image))
from queue_ import queue
row=1
cols=1
color=2
def flood_fill(image,row,cols,color):
    q=queue()
    q.enque((row,cols))
    target=image[row][cols]
    if image[cols][row]==color:
        return 'No need to change!'
    while q.n!=0:
        for i in range(q.n):
            new_i,new_j=q.pop()
            
            image[new_i][new_j]=color
            for vals,val in [[-1,0],[1,0],[0,-1],[0,1]]:
                i,j=new_i+vals,new_j+val
                if i<0 or i>=row_len or j<0 or j>=cols_len:
                    continue
                if image[i][j]!=target:
                    continue
                q.enque((i,j))
    return image
print(flood_fill(image,1,1,2)) 




