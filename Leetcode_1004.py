nums=[1,1,0,0,0,0,1,1,1,1,0,1,1]

def max_consecutive_ones(nums,l,r):
    zeros=0
    maximum=0
    while r<len(nums):
        if nums[r]==0:
            zeros+=1
        if zeros>2:
            if nums[l]==0:
                zeros-=1
            l+=1
        if zeros<=2:
            maximum=max(maximum,r-l+1)
        r=r+1
    return maximum


print(max_consecutive_ones(nums,0,0))
