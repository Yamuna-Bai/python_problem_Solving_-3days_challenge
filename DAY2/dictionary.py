p = eval(input("Enter the dictionary"))
choice = input("Sort by (key/price):")
if choice.lower()=="price":
    sort_low=dict(sorted(p.items(),key=lambda x : x[1]))
    print("sorted price:",sort_low)
elif choice.lower()=="key":
    sort_low=dict(sorted(p.items()))
    print("sorted price:",sort_low) 
else:
    print("Invalid")       