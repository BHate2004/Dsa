
from tree import Binary_tree,node

if __name__=='__main__':
    b=Binary_tree()


    b.top_node=node(-10)
    b.top_node.left=node(9)
    b.top_node.right=node(20)
    b.top_node.right.right=node(7)
    b.top_node.right.left=node(15)

max_path=-5000000000000000000
def maxt_path_sum(rott_node):
    global max_path
    if rott_node is None:
        return 0

    left=maxt_path_sum(rott_node.left)
    if left<0:
        return 0
    right=maxt_path_sum(rott_node.right)
    if right<0:
        return 0
    max_path=max(max_path,left+right+rott_node.data)       
    return rott_node.data+max(left,right) 
maxt_path_sum(b.top_node)
print(max_path)