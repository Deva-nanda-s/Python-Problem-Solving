n=int(input("Enter value to analyze"))
c=0
for i in list(str((n))):
    if int(i)!=0 and n%int(i)==0:
        c+=1
print(c)

