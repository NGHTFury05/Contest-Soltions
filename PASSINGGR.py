T=int(input())
for i in range(T):
    n=int(input())
    marks=list(map(int,input().split()))
    x=marks[0]
    pas=0
    for j in range(len(marks)):
        if marks[j]>=x:
            pas+=1
    print(pas)
