a=[(100,20),(60,10),(100,50),(200,50)]

def find_max(a,w):
    total_weight=w
    total_vals=0
    a.sort(reverse=True,key=lambda a: a[0]/a[1])
    for values in a:
        if total_weight!=0:
            if values[1]<=total_weight:
                total_vals+=values[0]
                total_weight-=values[1]
            else:
                total_vals+=(values[1]/values[0])*total_weight
                total_weight=0
    return total_vals,total_weight
print(find_max(a,90))


