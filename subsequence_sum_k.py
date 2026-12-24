result=[]
def k_sub(nums,target,index,total=0,subsets=[]):
    if index>=len(nums):
        if total==target:
            result.append(subsets.copy())
        return 
    elif total==target:
        result.append(subsets.copy())
        return 
    else:          
        if total>target:
            return 
    subsets.append(nums[index])
    total+=nums[index]
    k_sub(nums,target,index=index+1,total=total,subsets=subsets)
    subsets.pop()
    total-=nums[index]
    k_sub(nums,target,index=index+1,total=total,subsets=subsets)
k_sub([5,9,4,3,1],9,0)
print(result)