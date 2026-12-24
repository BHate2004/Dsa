run = [900, 910, 940]
dep = [930, 1000, 1010]

def find_min_platform(run,dep):
    total_no=[]
    
    for i in range(len(run)):
        if len(total_no)==0:
            total_no.append(dep[i])
            continue
        for vals in total_no:
            if run[i]>vals:
                total_no.remove(vals)
        total_no.append(dep[i])
            
        

    return len(total_no)
print(find_min_platform(run,dep))