
import stack

celeb=[[0,0,0,0] , 
       [0,0,1,1],  
       [1,0,1,1],
       [0,0,1,0]]
def _find_celeb(l):
    s=stack()
    for i in range(len(l)):
        s.push(i)
    while s.num>=2:
        i=s.pop()
        j=s.pop()
        if l[i][j]==1:
            s.push(j)
        else:
            s.push(i)
    print(s)
    celeb=s.pop()
    for i in range(len(l)):
        if celeb!=i:
            if l[i][celeb]==0 or l[celeb][i]==1:
                print(i)
                return 'None of the celeb'
    return f'celeb is {celeb}'
print(_find_celeb(celeb))


