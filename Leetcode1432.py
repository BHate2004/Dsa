nums=[1,2,3,4,5,6,-1]
def max_point(nums,k):
    if len(nums)==k:
        maximum=sum(nums)
        return maximum
    left_sum=0
    right_sum=0
    maximum=0
    for i in range(k):
        left_sum+=nums[i]
    maximum=left_sum
    right_index=len(nums)-1
    for i in range(k-1,-1,-1):
        left_sum-=nums[i]
        right_sum+=nums[right_index]
        maximum=max(maximum,(left_sum+right_sum))
        right_index-=1
    return maximum
print(max_point(nums,3))
