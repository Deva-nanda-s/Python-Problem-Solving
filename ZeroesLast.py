l = list(map(int, input("Enter list: ").split(',')))
pos = 0
for i in range(len(l)):
    if l[i] != 0:
        l[pos] = l[i]
        pos += 1
for i in range(pos, len(l)):
    l[i] = 0
print("Output:", l)

# Enter list: 1,0,0,3,0,4,1
# Output: [1, 3, 4, 1, 0, 0, 0]
