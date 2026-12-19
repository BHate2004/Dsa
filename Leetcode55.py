nums = [2, 0, 2, 0, 1]
def jump_game(nums):
    max_index=0
    for i in range(len(nums)):
        max_index=max(max_index,i+nums[i])

        if  max_index<=len(nums)-1 and nums[max_index]==0 :
            return False
        
    return True
print(jump_game(nums))
