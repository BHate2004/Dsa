from stack import stack,node
nums=[100,4,5,6,7,8,9,10]
ans=[-1]*len(nums)
stack=stack()
for i in range(len(nums)-1,-1,-1):
    while not stack.is_empty() and nums[i]>=stack.head.value:
      stack.pop()
    if not stack.is_empty():
       ans[i]=stack.head.value
    stack.push(nums[i])
print(ans)
    