def party(days,attendece):
    valid_days=['MON','TUE','WED','THU','FRI','SAT','SUN']
    if days not in valid_days:
        print("Invalid ")
    if days in ['MON','TUE','WED','THU']:
        
        if 700<=attendece<=1000:
            print("SUCCEESFUL")
        else:
            print("UNSUCCESSFUL")
    if days in['FRI','SAT','SUN']:
        if attendece>=1500:
            print("SUCCES")
        else:
            print("UNSUCCESS")
days = input("enter the days:").strip().upper()
attendece=int(input("enter the attendence:"))
result=party(days,attendece)
print(result)
        
            
 

    