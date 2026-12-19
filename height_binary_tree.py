from tree import  Binary_tree,node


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
max_=[]
def find_height(root_node,height=1,max_len=1):
    if root_node is None:
        max_.append(max_len)
        return
    max_len=max(max_len,height)
    find_height(root_node.left,height+1,max_len)
    find_height(root_node.right,height+1,max_len)

find_height(b.top_node)
print(max(max_))