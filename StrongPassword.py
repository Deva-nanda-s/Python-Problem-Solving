n=int(input("Enter limit"))
pw=input("Enter pw") 
num=l=u=sc=0
special_characters = "!@#$%^&*()-+"
    
for char in pw:
       if char.isdigit() and n==0:
        num=1
       elif char.islower() and l==0:
        l=1
       elif char.isupper() and u ==0:
        u=1
       elif char in special_characters and sc ==0:
        sc=1
total=num+l+u+sc
   
print(max(4-total,6-n))
