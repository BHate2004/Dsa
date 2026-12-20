from tree import Binary_tree
b=Binary_tree()
b._add_node(100)

b._add_node(50)

b._add_node(250)


def check_balance(root_node):
    if root_node is None:
        return 0
    left=check_balance(root_node.left)
    if left==-1:
        return -1
    right=check_balance(root_node.right)
    if right==-1:
        return -1
    if abs(left-right)>1:
        return -1
    return 1+max(right,left)
x=check_balance(b.top_node)
if x==-1:
    print(False)
else:
    print(True)