class node:
    def __init__(self,data):
        self.data=data
        self.next=None
class queue:
    def __init__(self):
        self.tail=None
        self.head=None
        self.n=0
    def enque(self,data):
        new_node=node(data)
        if self.head==None:
            self.head=new_node
            self.n+=1
            return
        curr=self.head
        while curr.next!=None:
            curr=curr.next
        curr.next=new_node
        self.n+=1
    def pop(self):
        if self.head==None:
            return 'empty queue'
        head=self.head
        self.head=self.head.next
        self.n-=1
        return head.data

adjacency_list = [
    [],
    [2, 4],
    [1, 3, 6],
    [2],
    [1, 5, 7],
    [4, 8],
    [2],
    [4, 8],
    [5, 7]
]
visited_node=[0 for i in range(len(adjacency_list))]
result=[]
def extract_result(root):
    def graph_dfs(root,adjacency_list):
        global visited_node,result
        visited_node[root]=1
        for nodes in adjacency_list[root]:
            if visited_node[nodes]!=1:
                graph_dfs(nodes,adjacency_list)
                result.append(nodes)
    graph_dfs(root,adjacency_list)
    result.append(root)
    return result

print(extract_result(1))
    

