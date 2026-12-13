coins=[1,2,3,5,10,20,50,100,200,500,2000]
def fin_min_coins(coins,target):
    left_vals=target
    vals=[]
    for i in range(len(coins)-1,-1,-1):
        while coins[i]<=left_vals:
            vals.append(coins[i])
            left_vals-=coins[i]
    return vals
print(fin_min_coins(coins,43))
    

    
    
    
   
    
