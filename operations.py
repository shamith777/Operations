import sys
if len(sys.argv) != 3:
    print("Usage: python operations.py <num1> <num2>")
    sys.exit(0)

num1 = int(sys.argv[1])
num2 = int(sys.argv[2])
add = num1 + num2
sub = num1 - num2
mult = num1 * num2
div = num1 / num2

print(f"Addition : {add}")
print(f"Subtraction : {sub}")
print(f"Multiplication : {mult}")
print(f"Division : {div}")
