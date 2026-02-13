n = eval(input("enter list of tuples:"))
k = int(input())
product = 1 
for i in n:
    if k<len(n):
        product*=i[k]
    else:
        print("No")
        break 
    print(product)        

