edges = [
    [1],       # 0 -> 1
    [0, 2],    # 1 -> 0, 2
    [1, 3],    # 2 -> 1, 3
    [2]        # 3 -> 2
]
visited=[0]*len(edges)
def check_Bipirate(node,edge,visited,parent=-1,color=None):
    if color==None:
        new=[None]*len(edge)
        color=new
        color[node]='r'
    visited[node]=1
   
    for all_vals in edge[node]:
        if visited[all_vals]==0 :
            if color[node]=='r':
                color[all_vals]='g'
                a=check_Bipirate(all_vals,edge,visited,node,color)
                if a==False:
                    return False
            else:
                color[all_vals]='r'
                a=check_Bipirate(all_vals,edge,visited,node,color)
                if a==False:
                    return False
        else:
            if all_vals!=parent:
                if color[all_vals]==color[node]:
                    return False
    return True
print(check_Bipirate(0,edges,visited))