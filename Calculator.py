def calc(a, b, op):
    if op == '+':
        return a + b
    if op == '-':
        return a - b
    if op == '*':
        return a * b
    if op == '/':
        return a / b

a = float(input())
b = float(input())
op = input()
print(calc(a, b, op))
