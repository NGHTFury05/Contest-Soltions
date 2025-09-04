# cook your dish here
T=int(input())
for i in range(T):
    n=int(input())
    Min=float('inf')
    for x in range((n//2)+1):
        bal=n-(2*x)
        if bal%3==0:
            y=bal//3
            price=(4*x)+(5*y)
            Min=min(price,Min)
    print(Min)