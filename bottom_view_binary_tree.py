from queue_ import queue
from tree import Binary_tree

if __name__=='__main__':
    b=Binary_tree()
    b._add_node(5)

    b._add_node(3)
    b._add_node(6)
    b._add_node(2)
    b._add_node(10)
    b._add_node(9)
    b._add_node(7)
   

def bottom_view(root_node):
    q=queue()
    q.enque((root_node,0))
    hash_map={}
    while q.n!=0:
        e,line=q.deque()
        hash_map[line]=e.data
        if e.left:
            q.enque((e.left,line-1))
        if e.right:
            q.enque((e.right,line+1))
    return (hash_map.values())

print(bottom_view(b.top_node))