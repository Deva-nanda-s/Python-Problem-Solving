# n=int(input("Enter a value"))
# i=1
# while i <= n:
#     j=1
#     while j<=n:
#         print("a",end=" ")
#         j+=1
#     print()
#     i+=1

# n=int(input("Enter a value"))
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print("a",end=" ")
#     print()

n = int(input("Enter a value: "))
num = 1
for i in range(1, n+1):
    row = []
    for j in range(i):
        row.append(num)
        num += 1

    if i % 2 == 0:
        row.reverse()

    print(*row)


            


