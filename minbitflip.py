def  minbitflip(start,goal):
    ans=start^goal
    count=0
    for i in range(0,32):
        if ans & (ans<<i)!=0:
            count+=1
    return count
print(minbitflip(10,7))