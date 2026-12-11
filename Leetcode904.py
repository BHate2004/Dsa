nums=[3,1,2,3,3,4]
def fruitin_basket(nums):
    hash_map=set()
    maximum=0
    for i in range(len(nums)):
        for j in range(i,len(nums)):
            hash_map.add(nums[j])
            if len(hash_map)>2:
                hash_map.clear()
                break
            maximum=max(maximum,j-i+1)
    return maximum
print(fruitin_basket(nums))

