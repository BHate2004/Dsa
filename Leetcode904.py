nums=[3,1,2,3,3,4]
def fruit_in_basket(nums,r,l):
    maximum=0
    hash_map={}
    while r<len(nums):
        if nums[r] not in hash_map:
            hash_map[nums[r]]=1
            
        else:
            hash_map[nums[r]] =hash_map[nums[r]]+1

        while len(hash_map)>2:
            hash_map[nums[l]]=hash_map[nums[l]]-1
            if hash_map[nums[l]]==0:
                hash_map.pop(nums[l])
            l+=1
        maximum=max(maximum,r-l+1)
        r+=1
    return maximum

print(fruit_in_basket(nums,0,0))

