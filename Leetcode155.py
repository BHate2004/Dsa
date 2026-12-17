
class node:
    def __init__(self,value):
        self.value=value
        self.next=None
        self.min=None


class stack:
    def __init__(self):
        self.head=None
        self.num=0
        self.minimum=None
        self.top=None

    def push(self,value):
        new_node=node(value)
        if self.head==None:
            new_node.min=new_node.value
            self.head=new_node
            self.minimum=self.head.min
            self.top=self.head
            self.num+=1
            return
        _min=min([new_node.value,self.head.min])
        head=self.head
        self.head=new_node
        self.head.min=_min
        self.head.next=head
        self.minimum=_min
        self.top=self.head
        self.num+=1

    def pop(self):
        if self.head==None:
            return 'empty'
        if self.num==1:
            self.head=None
            self.minimum=None
            self.top==None
            self.num-=1
            return
        next_node=self.head.next 
        self.head=next_node
        self.top=self.head
        self.minimum=self.head.min
        self.num-=1

    def get_min(self):
        return self.minimum






# if __name__=='__main__':
#     s=stack()

#     s.push(3)
#     s.push(0)
#     s.push(100)
#     s.push(50)
#     s.push(8)


#     s.pop()
#     s.pop()
#     s.pop()
#     s.pop()


#     print(s.get_min())


