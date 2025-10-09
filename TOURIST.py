# cook your dish here
i=int(input())
for n in range(i):
    a,b,c=tuple(map(int,input().split()))
    Min=float("inf")
    for j in range(a):
        x,y=map(int,input().split())
        distance=abs(x-b)+abs(y-c)
        if distance<Min:
            Min=distance
    print(Min)
        
        
        