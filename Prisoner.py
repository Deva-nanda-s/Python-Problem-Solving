def saveThePrisoner(n, m, s):
    result = (s + m - 1) % n
    return result if result != 0 else n
t = int(input("Enter t"))  # number of test cases

for _ in range(t):
    n, m, s = map(int, input("Enter:").split())
    print(saveThePrisoner(n, m, s))
