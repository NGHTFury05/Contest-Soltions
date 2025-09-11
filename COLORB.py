
a,b=list(map(int,input().split()))
G=min(a,b)
Red=a-G
blue=b-G
total=Red*1 + blue*2 + G*5
print(total)

    