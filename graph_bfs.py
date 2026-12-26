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
    [2, 8],
    [1, 3, 4],
    [2],
    [2, 5],
    [4, 6],
    [5, 7],
    [6, 8],
    [1, 7, 9],
    [8]
]
def graph_bfs(root,adjacency_list):
    visited_node=[[0] for i in range(len(adjacency_list))]

    result=[]
    q=queue()
    q.enque(root)
    visited_node[root]=1
    while q.n!=0:
        e=q.pop()
        result.append(e)
        for nodes in adjacency_list[e]:
            if visited_node[nodes]!=1:
                q.enque(nodes)
                visited_node[nodes]=1
    return result   

print(graph_bfs(1,adjacency_list))


