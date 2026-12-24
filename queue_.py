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
    def deque(self):
        if self.head==None:
            return 'empty queue'
        head=self.head
        self.head=self.head.next
        self.n-=1
        return head.data
