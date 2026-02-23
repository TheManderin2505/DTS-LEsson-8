usr1 = input("Please enter A word : ")
u = len(usr1)

l1 = []


for i,ch in enumerate(usr1):
    l1.append(ch)
    
x = ''
while l1: 
    x += l1.pop()
print(x)


print(l1)
