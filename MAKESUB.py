# cook your dish here
n=int(input())
for i in range(n):
    n=int(input())
    s=input()
    z_count=0
    a=0
    first=-1
    while a<n:
        if s[a]=='1':
            first=a
            break
        a+=1
    if first==-1:
        print(0)
        continue
    j=n-1
    last=-1
    while j>=0:
        if s[j]=='1':
            last=j 
            break
        j-=1
    ans=0
    for i in range(first+1,last):
        if s[i]=='0':
            ans+=1
    print(ans)
            
            
        
        
        
        
        
    
    