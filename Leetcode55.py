nums=[2,3,0,1,4]
def jump_game(nums):
    max_index=0
    for i in range(len(nums)):
        if i>max_index:
            return False
        max_index=max(max_index,i+nums[i])
    return True
print(jump_game(nums))
