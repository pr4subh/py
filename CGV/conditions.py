for i in range(1, 51):

    if i % 3 == 0 and i % 5 == 0:
        print(f"{i}, FizzBuzz - Multiple of both 3 and 5")

    elif i % 3 == 0:
        print(f"{i}, Fizz - Multiple of 3")

    elif i % 5 == 0:
        print(f"{i}, Buzz - Multiple of 5")

    else:
        print(f"{i}, Not multiple of either 3 or 5")

