a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))

if(a > b & a > c):
    print(f"{a} is greater than {b} and {c}")
elif(b > c):
    print(f"{b} is greater than {a} and {c}")