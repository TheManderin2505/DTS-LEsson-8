usr1 = input("Please enter A word : ")
u = len(usr1)

l1 = []
l2 = []
l3 = []
for i,ch in enumerate(usr1):
    l1.append(ch)
    l3.append(ch)
    
u1 = u // 2
x = ''


while l1:
    x += l1.pop()

for i,ch in enumerate(x):
    l2.append(ch)

if l3 == l2:
    print("this word is spelled the same both ways around")
else: 
    print("this word is not spelled the same both ways around")
