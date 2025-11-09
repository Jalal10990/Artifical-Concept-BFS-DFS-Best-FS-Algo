
# PYTHON (SET & TUPPLE)

# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.
fruits = {"apple", "banana", "orange"}
print(fruits)

fruits.add("orange")
# Add multiple items
fruits.update(["mango", "grapes"])
# Remove an item
fruits.remove("banana")  # error if not found
fruits.discard("kiwi")   # no error if not found

numbers = {1,2,3,4}
print(numbers)

letters = set(["a", "b", "c"])
print(letters)

#set operation
A = {1,2,3,4,5}
B = {2,4,6,8,1}

print(A|B)     # Union: 
print(A&B)     # Intersection: 
print(A - B)   # Difference: 
print(A^B)   # Symmetric Difference:

for fruit in fruits:
    print(fruit)
    
    
    names = ["Ali", "Sara", "Ali", "John"]
unique_names = set(names)
print(unique_names)  # {'Ali', 'Sara', 'John'}


#Tupple
students = ("Ali", 20, "A")
print(students)

# Normal tuple
colors = ("red", "green", "blue")
print(colors)
# Tuple without parentheses
numbers = 1, 2, 3
print(numbers)

# Single-item tuple needs a comma
single = ("one",)
print(single)


colors = ("red", "green", "blue")
print(colors[0])
print(colors[-1])



# But you can convert it to a list, modify it, and convert back:
temp = list(colors)
temp[0] = "yellow"
colors = tuple(temp)
print(colors)

# Tuple Unpacking
student = ("Ali", 20, "A")
name, age, grade = student
print(name)  # Ali
print(age)   # 20

nums = (1, 2, 2, 3)
print(nums.count(2))  # 2
print(nums.index(3))  # 3rd index (2)











