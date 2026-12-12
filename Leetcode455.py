nums=sorted([1,2,3])
cookies=sorted([1,1,2])
# assign=0

# dict_={}
# for i  in range(len(cookies)):
#     if cookies[i] not in dict_:
#         dict_[cookies[i]]=1
#     else:
#         dict_[cookies[i]]+=1

# for i in range(len(nums)):
#     index=0
#     while index<len(nums) and  not cookies[index]>=nums[i]:
#         index+=1
#     if index>len(nums):
#         continue
#     if dict_[cookies[index]]!=0:
#         dict_[cookies[index]]-=1
#         assign+=1
def assign_cookies(nums,cookies):
    assign=0
    left=0
    right=0
    while left<len(nums) and right<len(cookies):
        if cookies[right]>=nums[left]:
            assign+=1
            left+=1
            right+=1
        elif cookies[right]<nums[left]:
            right+=1
    return assign
print(assign_cookies(nums,cookies))