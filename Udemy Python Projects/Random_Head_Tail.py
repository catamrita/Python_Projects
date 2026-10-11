import random

l= random.uniform(1,10 )
m= random.randint(1,10 )
print(m)
if m%2==0:
    print("Head", m)
else:
    print("Tail", m)
print(l)
if int(l)%2==0:
    print("Head", int(l))
else:
    print("Tail", int(l))
