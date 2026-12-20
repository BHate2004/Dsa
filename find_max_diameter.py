from tree import Binary_tree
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
diam=0
def find_dimater(rott_node):
    global diam
    if rott_node is None:
        return 0
    left=find_dimater(rott_node.left)
    right=find_dimater(rott_node.right)
    diam=max(diam,(left+right))
    return 1+max(left,right)
(find_dimater(b.top_node))
print(diam)