T=int(input())
for _ in range(T):
    n=int(input())
    cost=0
    if n==1:
        cost=200
    else:
        cost=n*100
    print(cost)
        
        