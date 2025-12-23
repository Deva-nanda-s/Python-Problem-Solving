def print_formatted(number):
    l=len(bin(number)[2:])
    for i in range(1,number+1):
        decimal=str(i).rjust(l)
        octal=oct(i)[2:].rjust(l)
        hexadecimal=hex(i)[2:].upper().rjust(l)
        binary=bin(i)[2:].rjust(l)
        print(f"{decimal} {octal} {hexadecimal} {binary}")
if __name__ == '__main__':
    n = int(input())
    print_formatted(n)