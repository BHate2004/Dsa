start=[0,3,1,6,9,11]
end=  [4,5,2,8,10,15]
def find_n_meetings(start,end):
    end_point=-1
    all_points=[]
    for i in range(len(start)):
        if end[i]>end_point and i==0:
            end_point=end[i]
            all_points.extend([start[i],end[i]])
            continue
        if start[i]>end_point:
            end_point=end[i]
            all_points.extend([start[i],end[i]])


    return all_points
print(find_n_meetings(start,end))
