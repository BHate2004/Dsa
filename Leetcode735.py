from stack import stack
nums=[5, 10, -10]
s=stack()
count=0
for vals in nums:
    if s.is_empty():
        s.push(vals)
        continue
    elif s.head.value>=0 and vals<0:
        if s.head.value<abs(vals):
            while not s.is_empty() and abs(vals)>s.head.value :
                s.pop()
            if s.is_empty():
                s.push(vals)
                continue
            else:
                if abs(vals)==s.head.value:
                    s.pop()
                    continue
        elif s.head.value==abs(vals):
            s.pop()
    else:
        s.push(vals)
    

        
        
            

print(s)


    
