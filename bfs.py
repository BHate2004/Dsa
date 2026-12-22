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


def bfs_(root_node):
    q=queue()
    q.enque(root_node)
    result=[]
    while q.n!=0:
        e=q.deque()
        result.append(e.data)
        if e.left:
            q.enque(e.left)
        if e.right:
            q.enque(e.right)
    return result
print(bfs_(b.top_node))