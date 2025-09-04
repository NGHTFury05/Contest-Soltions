def dice(x,y):
        goal=50-x
        for n in range(y,y+6):
            for m in range(y,y+6):
                if n+m==goal:
                    print("Yes")
                    return
        print("No")
        return
T=int(input())
for i in range(T):
    a=input().split()
    x,y=int(a[0]),int(a[1])
    dice(x,y)
            