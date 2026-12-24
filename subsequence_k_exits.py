# result=[]
# def check_sub_sum(nums,target,index,total=0,subsets=[]):
#     if total==target:
#         result.append (subsets.copy())
#         return True
#     elif index>=len(nums):
#         return False
    
#     else:
#         if total>target:
#             return False
#     subsets.append(nums[index])
#     total+=nums[index]
#     check=check_sub_sum(nums,target,index=index+1,total=total,subsets=subsets)
#     if check==True:
#         return True
#     subsets.pop()
#     total-=nums[index]
#     np=check_sub_sum(nums,target,index=index+1,total=total,subsets=subsets)
#     return np
# print(check_sub_sum([4, 3, 1, 9], 10, 0))   # False, but [1, 9] works

result=[]
def check_sub_sum(nums,target,index,total=0,subsets=[]):
    if total==target:
        result.append (subsets.copy())
        return True
    elif index>=len(nums):
        return False
    
    else:
        if total>target:
            return False
    subsets.append(nums[index])
    total_=total+nums[index]
    check=check_sub_sum(nums,target,index=index+1,total=total_,subsets=subsets)
    if check==True:
        return True
    subsets.pop()
    total_=total-nums[index]
    np=check_sub_sum(nums,target,index=index+1,total=total_,subsets=subsets)
    return np
print(check_sub_sum([4, 3, 1, 9], 10, 0))   # False, but [1, 9] works

