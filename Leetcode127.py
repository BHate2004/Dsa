hash_map={"hot","dot","dog","lot","log","cog"}
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
           'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
start='hit'
end='cog'
from queue_ import queue

def word_ladder(start,hash_map,letter):
    q=queue()
    q.enque((start,1))
    
    while q.n!=0:
        words,level=q.pop()
        if words=='cog':

            return level
        for i in words:

            for letter in letters:
                check_=words
                check=check_.replace(i,letter)
                if check in hash_map:
                    q.enque((check,level+1))
                    hash_map.remove(check)
    return 0

print(word_ladder(start,hash_map,letters))

