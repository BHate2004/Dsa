nums=[2,3,1,4,1,1,1,2]
# def genearte_all_cases(nums,index,jump=0,minimum=[1000]):
#     if index>=len(nums)-1:
#         minimum[0]=min(minimum[0],jump)

#         return 
#     for i in range(1,(nums[index])+1):
#         genearte_all_cases(nums,i+index,jump+1)
#     return minimum
# print(genearte_all_cases(nums,0))



def generate_better(nums):
    jump=0
    left=0
    right=0
  
    while right<len(nums)-1:
        farthes=0
        for i in range(left,right+1):
            farthes=max(farthes,i+nums[i])
        left=right+1
        right=farthes
        jump+=1
    return jump,left,right
print(generate_better(nums))