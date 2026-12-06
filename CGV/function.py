def _input_a():
    return int(input("a: "))

def _input_b():
    return int(input("b: "))

def _sum(a, b):
    return a + b

a = _input_a()
b = _input_b()

print(f"Sum is {_sum(a, b)}")