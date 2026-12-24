def find_sum(n):
    if n==0:
        return 0
    return n%10+find_sum(n//10)
print(find_sum(1))