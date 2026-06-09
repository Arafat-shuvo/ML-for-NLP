print(bool(0))
print(bool(" ")) #True (একটি space character আছে, তাই string খালি নয়)
print(bool(""))      # False
print(bool(" "))     # True
print(bool("a"))     # True
print(bool("123"))   # True
print(bool([]))
print(bool(None))

# #None type :  None হলো Python-এর একটি বিশেষ value, যা বোঝায় "কোনো value নেই" বা "not assigned / nothing"।
# #এখানে শুরুতে resuult-এর কোনো অর্থপূর্ণ value নেই, তাই None ব্যবহার করা হয়েছে। # পরে user input নিলে

result = None

print(type(result)) 



# # id Function: a এবং b-এর id একই আসছে কারণ Python অনেক ছোট integer object reuse (intern/cache) করে।
# # এখানে 13 value-এর জন্য Python সাধারণত একটি object তৈরি করে, তারপর a এবং b দুটোই সেই একই object-কে reference করে।

a = 13
b = 13
print(type(a))
print(type(b))

print(id(a))
print(id(b))

# #large Nuumber er jonno: == → value একই কি না; is → memory-তে একই object কি না

x = int("1000")
y = int("1000")

print(x == y)  # True
print(x is y)  # False (সাধারণত)

# #Type Caasting : 
# # Python-এ Type Casting দুই ধরনের:

# #1. Implicit Type Casting (Automatic): Python নিজে থেকেই type convert করে।
# #2. Explicit Type Casting (Manual): Programmer নিজে type convert করে।



# #example of Implicit Type Casting (Automatic)

x = 20
y=19.4

result = x+y

print(type(result))

# #example of Explicit Type Casting (Manual)

a = "10"

b = int(a)

print(b)         #এখানে "10" string ছিল, আমরা int() ব্যবহার করে integer বানিয়েছি।
print(type(b))

x=5

print(str(x))

# # input ->>>>> console theke
# # input() সবসময় String Return করে
# # Number Input নিতে হলে Type Casting করতে হবে

age = input("Enter your age: ")

print("your age is", age)

num1 = input()
num2 = input()

print(num1 + num2) #String Return করে


num1 = int(input( ))
num2 = int(input( ))

print(num1 + num2)

name = "Arafat Hossain"
age= 30
print("My naame is" ,name, "and my age is", age)


#concatenate (যোগ করে string বানানো)

name = "Arafat Hossain"
age = 30

print("My name is " + name + " and my age is " + str(age)) 


# এখানে age কে str() করতে হবে, না হলে error দেবে।টা error দেবে, কারণ:
# "My name is " → string
# name → string
# " and my age is " → string
# age → integer  (string না)


#f-string

print(f"My name is {name} and my age is {age}")

#চল তাহলে তিনটা string formatting method একসাথে পরিষ্কার করে বুঝি 👇

# 1. % formatting (পুরনো method)
# name = "Arafat"
# age = 30

# print("My name is %s and my age is %d" % (name, age))
# এখানে:
# %s → string
# %d → integer

#  এটা old style, এখন কম use করা হয়।

# 2. format() method
# name = "Arafat"
# age = 30

# print("My name is {} and my age is {}".format(name, age))

#  আরও flexible:

# print("My name is {0} and my age is {1}".format(name, age))
# 3. f-string (BEST modern way)
# name = "Arafat"
# age = 30

# print(f"My name is {name} and my age is {age}")


#operators : Python-এ operators হলো এমন symbols যেগুলো দিয়ে আমরা calculation, comparison, logic ইত্যাদি করি।

#মোট 7 ধরনের operators আছে: Short memory trick:

# "A C L A I M B"

# Arithmetic
# Comparison
# Logical
# Assignment
# Identity
# Membership
# Bitwise




# Arithmetic operaator: Binary Operator মানে কী?

#  যেসব operator দুইটা operand (value) নিয়ে কাজ করে, তাদের বলে Binary operator।. Unary operator vs Binary operator
#  Unary operator (১টা value লাগে)
# a = 5
# print(-a)

# এখানে শুধু a আছে, তাই এটা unary
# Unary = 1 value
# Binary = 2 values

a=10
b=4
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)  #  // মানে floor division → দশমিক বাদ দিয়ে নিচের পূর্ণসংখ্যা নেয়। 3.9 এর নিচের integer হলো 3 তাই result = 3.0 (float আকারে আসে)
print(a%b)   # Remainder (ভাগশেষ)
print(a**b)  # print(a**b) মানে হলো Python-এ power / exponentiation (ঘাত) করা। power (a^b)



#Comparison Operaator: এগুলো ব্যবহার করা হয় দুইটা value compare (তুলনা) করার জন্য। Comparison operators শুধু True বা False দেয়।
#  ==   equal (সমান কিনা)
# !=   not equal (অসমান কিনা)
# >    greater than (বড়)
# <    less than (ছোট)
# >=   greater or equal (বড় বা সমান)
# <=   less or equal (ছোট বা সমান)


# = (Assignment operator) এটা ব্যবহার করা হয় value assign (দেওয়া) করার জন্য
# == (Comparison operator) এটা ব্যবহার করা হয় compare (তুলনা) করার জন্য

x= 20 
y=15

print(x==y)
print(x!=y)
print(x>y)
print(x<y)
print(x<=y)
print(x>=y)

print(18 <= x <= 20)
print("arafat" == "arafat")
print("arafat" >= "arafat")  # same string == same string True,  "a" >= "a"	True,  "a" > "b"	False


#Logical operator: এগুলো ব্যবহার করা হয় একাধিক condition একসাথে check করার জন্য। Python-এ 3টা logical operator আছে
# Operator	কাজ
#and	সব True হতে হবে
#or	যেকোনো 1 True হলেই হবে
#not	True ↔ False উল্টে দেয় 

a = 10

print(a > 5 and a < 20)

a = 10

print(a > 20 or a < 20)

a = 10

print(not(a > 5))

is_active = True
has_id = False

print(is_active and has_id)
print(is_active or has_id)
print(not has_id)

x = [1,2]
y = [1,2]

print(x is y)  #x is y False কারণ x আর y দুইটা আলাদা memory object, যদিও value same।

x = 10

print(isinstance(x, int))





# Assignment operators variable update করার shortcut way

#Operator	Meaning
# =	    assign
# +=	add and assign
# -=	subtract and assign
# *=	multiply and assign
# /=	divide and assign
# //=	floor divide and assign
# %=	remainder assign
# **=	power assign

