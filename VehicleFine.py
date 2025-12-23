n=int(input("Enter the  number of vehicles:"))
a=list(map(int,input("Enter last digit of reg numbers:").split(",")))
d=int(input("Enter particular date:"))
x=int(input("Enter fine:"))
c=0

if d%2==0:
    for i in a:
        if i % 2 !=0:
            c=c+x
         
else:
    for i in a:
        if i % 2 ==0:
            c=c+x
           
print("Fine:",c)





        
            



# 5.Making Anagrams

