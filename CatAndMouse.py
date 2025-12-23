import math
q=int(input("Enter q:"))
for _ in range(q):
    xyz=input("Enter values").split(' ')
    x=int(xyz[0])
    y=int(xyz[1])
    z=int(xyz[2])
    if abs(z-y) > abs(z-x):
        print("Cat a")
    elif abs(z-y)< abs(z-x):
        print("Cat b")
    else:
        print("Mouse c")