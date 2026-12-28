from queue_ import queue
V = 7
edges = [[1,2], [1,4], [2,3], [2,6], [4,5], [6,7]]
visited=[0]*7
def detect_cycle(node,visited):
    q=queue()
    q.enque((1,-1))
    visited[1]=1
    while q.n!=0:
        node,parent=q.pop()
        for adj_node in edges[node]:
            if visited[adj_node]==0:
                q.enque((adj_node,node))
                visited[adj_node]=1
            else:
                if adj_node!=parent:
                    return True
    return False
print(detect_cycle(edges,visited))
            

