import math
t=int(input())
for i in range (t): 
    n=int(input())
    a=map(int,input().split())
    b=sum(a)
    s=math.isqrt(b) 
    if s*s==b: 
        print ("YES")
    else: 
        print ("NO")
     
        
