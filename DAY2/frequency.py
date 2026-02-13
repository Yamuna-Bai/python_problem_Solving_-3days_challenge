n = list(map(int,input().split()))
k = int(input())
freq={}
 
for i in n:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1 
for j in freq:
    if freq[j]>=k:
        print(j,"is repeated",freq[j],"times")
          
         
