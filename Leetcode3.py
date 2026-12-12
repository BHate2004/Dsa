string='pwwkew'
hash_map={}
left=0
right=0
min=0
mini=0
while right<len(string):
    if string[right] not  in hash_map:
        hash_map[string[right]]=right
        min+=1
        right+=1
    # if duplicate in the right side 
    elif string[right] in hash_map and hash_map[string[right]]>=left:
        if mini<min:
            mini=min
           
        left=hash_map[string[right]]+1
        hash_map[string[right]]=right
        min=right-left+1
        right+=1
    # if duplicate in leftside
    else:
        hash_map[string[right]]=right
        min+=1
        right+=1
if min>mini:
    mini=min
print(mini)





    
print(hash_map)