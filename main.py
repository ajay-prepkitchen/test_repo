print("welcome to python")
a = 10
b = 20
c = a + b
print("the sum is", c)
print("the sum of {} and {} is {}".format(a, b, c))
print(f"the sum of {a} and {b} is {c}")
print("the sum of %d and %d is %d" % (a, b, c))
print("the sum of", a, "and", b, "is", c)
print("the sum of", a, "and", b, "is", c, sep="***")
print("the sum of", a, "and", b, "is", c, end="$$$")
print("hello")
name = input("enter your name:")
print("welcome", name)
age = int(input("enter your age:"))
print("your age is", age)
num1 = int(input("enter first number:"))
num2 = int(input("enter second number:"))
sum = num1 + num2
print("the sum is", sum)
diff = num1 - num2
print("the difference is", diff)
prod = num1 * num2
print("the product is", prod)
if num2 != 0:
    quot = num1 / num2
    print("the quotient is", quot)
    floor_quot = num1 // num2
    print("the floor quotient is", floor_quot)
    rem = num1 % num2
    print("the remainder is", rem)
else:
    print("division by zero is not allowed")
power = num1 ** num2
print("the power is", power)