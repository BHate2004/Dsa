from queue_ import queue
from tree import Binary_tree

if __name__=='__main__':
    b=Binary_tree()
    b._add_node(100)

    b._add_node(50)
    b._add_node(40)
    b._add_node(60)
    b._add_node(500)
    b._add_node(10)
    b._add_node(4)
    b._add_node(250)
    b._add_node(550)

def top_view(root_node):
    q=queue()
    q.enque((root_node,0))
    hash_map={}
    while q.n!=0:
        e,line=q.deque()
        if line not in hash_map:
            hash_map[line]=e.data
        if e.left:
            q.enque((e.left,line-1))
        if e.right:
            q.enque((e.right,line+1))
    return (hash_map.values())

print(top_view(b.top_node))