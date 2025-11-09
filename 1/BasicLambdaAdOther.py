# normal function

def square_normal(x):
    return x * x

print("Normal Function Square:", square_normal(5))

# lambda function
# A lambda is a small, anonymous (no name) function in Python.

# It’s used when you need a quick, one-line function.


square_lambda = lambda x: x * x
print("Lambda function square")

# Why Use Lambda?

# When you need a small function just once.

# To use inside map(), filter(), reduce().

# 5️⃣ Lambda with map()
# map() applies a function to each item in a list.
numbers = [1, 2, 3, 4]
squared = list(map(lambda x: x ** 2, numbers))
print(squared)


