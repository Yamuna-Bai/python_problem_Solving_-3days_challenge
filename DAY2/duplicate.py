list_ids = input("enter the set:").split()
initial_set = set(list_ids)
dupilicate = set()
for product in list_ids:
    if list_ids.count(product)>1:
        dupilicate.add(product)
result_set = initial_set-dupilicate
print(result_set)        
            