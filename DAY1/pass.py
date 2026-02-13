n = input()
if len(n)!=4 or  not n.isdigit():
    print("Lost")
else:
    high = True
    low = True
    for i in range(3):
        if n[i]>=n[i+1]:
            high = False 
        if n[i]<=n[i+1]:
            low = False  
    if high:
        print("Fancy NUmber")
    elif low:
        print("Fancy number")
    else:
        print("Not a Fancy number")        
            
