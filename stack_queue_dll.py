from doubly_link_list import double_linklist,_node
# implement stack

class stack:
    def __init__(self):
        self.dll=double_linklist()
    def push(self,value):
        self.dll.append(value)
    
    def pop(self):
        if self.dll.n==0:
            return 'empty stack'
        self.dll.delete_tail()

    def peek(self):
        if self.dll.head==None:
            return 'empty stack'
        return self.dll.tail.value
    def __str__(self):
        result=''
        curr=self.dll.head
        while curr!=None:
            result+=str(curr.value)+'-->'
            curr=curr.next
        return result+str(None)
s=stack()
s.push(40)
s.push(50)
s.push(60)
s.push(70)
s.pop()
print(s.peek())
print(s)




