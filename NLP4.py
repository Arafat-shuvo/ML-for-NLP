#For loop

for i in range(5):
    print(i)

for i in range(1,5):   #4 porjonto print hbe
    print(i)    

name = "arafat"
for i in name:
    print(i)


fruits = ["apple", "Banana", "Maango"]
for i in fruits:
    print(i)    

for x in range(0, -5, -1):
    print(x)


# list type caasting

x = range(100)
print(x)
print(list(x))


# A for loop in Python is used to repeat a block of code for each item in a sequence (such as a list, string, or range).

# Basic Syntax
# for item in sequence:
#     # code to execute
# Example 1: Loop through a list


fruits = ["apple", "banana", "orange"]

for fruit in fruits:
    print(fruit)


# Example 2: Using range()


for i in range(5):
    print(i)


# Example 3: Start and end values
for i in range(1, 6):
    print(i)


# Example 4: Specify a step
for i in range(0, 10, 2):
    print(i)


# Example 5: Loop through a string
for letter in "Python":
    print(letter)


#A while loop repeats a block of code as long as a condition is True. 
# while condition:
    # code to repeat

count = 1
while count<=10:
    print(count)
    count=count+1