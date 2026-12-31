hash_map={"bot","pat","pot","poz","coz"}
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
           'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
start='bat'
end='coz'
from queue_ import queue

def word_ladderII(start,end,hash_map,letters):
    results=[]
    q=queue()
    q.enque([start])
    while q.n!=0:
        level_size=q.n
       
        hash_=set()
        for i in range(level_size):
            all_words=q.pop()
            check_words=all_words[-1]
            if check_words==end:
                results.append(all_words)
                continue
            for i in check_words:
                for letter in letters:
                    check=check_words.replace(i,letter)
                    if check==check_words:
                        continue
                    if check in hash_map:
                        q.enque(all_words+[check])
                        hash_.add(check)
        for has_vals in hash_:
            hash_map.remove(has_vals)
        hash_.clear()
    return results
print(word_ladderII(start,end,hash_map,letters))

                        

      


