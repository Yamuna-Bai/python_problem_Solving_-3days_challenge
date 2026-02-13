n = input()
n1 = len(n)//2
rev = n[:n1]
r1 = rev[::-1]
print(r1)
rav = n[n1:]
r2 = rav[::-1]
result=r1+r2
print(result)