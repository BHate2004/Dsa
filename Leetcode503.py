from stack import stack
s=stack()

nums=[7,2,5,6,4,3,8]
ans=[-1]*len(nums)
for index in range((2*len(nums))-1,-1,-1):
    while not s.is_empty() and s.head.value<=nums[index%len(nums)]:
        s.pop()
    if index<len(nums):
        if not s.is_empty():
            ans[index%len(nums)]=s.head.value
    s.push(nums[index%len(nums)])

print(ans)
        
