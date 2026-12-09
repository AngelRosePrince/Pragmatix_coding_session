def climb(n):
    if n>100:
        return n-10
    return climb(climb(n+11))
print(climb(120))