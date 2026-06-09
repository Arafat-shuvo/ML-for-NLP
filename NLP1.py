print("hello world")
print(12+13)
print("arafat",12,13)
print("age:", 23)
print("a","b","c",sep= "--")
print("a","b","c",end= "*\n")
print("a","b","c\n")
myAge=30

a,b,c,d = 1,2,3,4
print(a,b,c,d)


#swap koro

x,y = 1,2
x,y = y,x 
print(x,y)

# Python-এ Primitive এবং Non-Primitive data type বলতে সাধারণত নিচের বিষয়গুলো বোঝানো হয়।

# Primitive Data Types

# এগুলো মৌলিক (basic) ধরনের ডেটা, যেখানে একটি একক মান (value) থাকে।

# int → পূর্ণসংখ্যা
# float → দশমিক সংখ্যা
# bool → True বা False
# str → টেক্সট/স্ট্রিং

# উদাহরণ:

# age = 20        # int
# price = 99.5    # float
# is_student = True  # bool
# name = "Arafat"    # str
# Non-Primitive Data Types

# এগুলো একাধিক মান সংরক্ষণ করতে পারে বা আরও জটিল গঠন (structure) তৈরি করে।

# list
# tuple
# set
# dict

# উদাহরণ:

# numbers = [1, 2, 3]          # list
# point = (10, 20)             # tuple
# colors = {"red", "green"}    # set
# student = {"name": "Arafat", "age": 20}  # dict
# পার্থক্য
# Primitive	Non-Primitive
# সাধারণত একটি মান ধারণ করে	একাধিক মান ধারণ করতে পারে
# আকারে সহজ	আকারে জটিল
# উদাহরণ: int, float, bool, str	উদাহরণ: list, tuple, set, dict

# উদাহরণ:

# x = 10                 # Primitive
# y = [10, 20, 30]       # Non-Primitive

# তবে একটা বিষয় মনে রাখা ভালো: Python-এর অভ্যন্তরীণ বাস্তবায়নে সবকিছুই object। তাই "primitive" বনাম "non-primitive" শ্রেণিবিভাগটি Java/C-এর মতো Python-এর অফিসিয়াল টাইপ সিস্টেমের অংশ নয়; এটি শেখার সুবিধার জন্য ব্যবহৃত একটি সাধারণ ধারণা।

x = 10
print(type(x))

big_value = 1_00_000
print(type(big_value))

binary = 0b1010111
print(type(binary))


binary = 0b1010111
print(type(binary))

octal =0o12
print(octal)


hexa =0xFF
print(hexa)

print(0.2+0.4)

# এটা Python-এর সমস্যা নয়। প্রায় সব প্রোগ্রামিং ভাষায় (Python, JavaScript, Java, C++) floating-point সংখ্যাগুলো কম্পিউটারে binary আকারে সংরক্ষিত হয়।

# 0.2 এবং 0.4-কে binary-তে একদম নিখুঁতভাবে প্রকাশ করা যায় না, তাই খুব সামান্য rounding error থেকে যায়। সেই কারণে ফলাফল:

# 0.6000000000000001
#কেন 0.1 + 0.2 = 0.30000000000000004 হয়।

#  Step 1: 0.1 এবং 0.2 আসলে কীভাবে store হয়

# IEEE 754 floating-point-এ সংখ্যা store হয় এইভাবে:

# value = sign × mantissa × 2^exponent

# কিন্তু সমস্যা হলো:

# 0.1 (decimal)

# binary-তে হয়:

# 0.0001100110011001100110011001100... (infinite repeating)
#  0.2 (decimal)

# binary-তে হয়:

# 0.00110011001100110011001100110011... (infinite repeating)

#  দুইটাই অসীম চলতে থাকে, তাই কম্পিউটার এগুলোকে cut করে approximation রাখে।

#  Step 2: 64-bit limit (double precision)

# Python সাধারণত 64-bit float ব্যবহার করে।

# তাই কম্পিউটার করে:

# 0.1 → closest possible binary approximation
# 0.2 → closest possible binary approximation

# কিন্তু এই দুইটা মানই exact না

#  Step 3: যোগ করার সময় কী হয়

# যখন তুমি লেখো:

# 0.1 + 0.2

# তখন আসলে হয়:

# (0.1 approximate) + (0.2 approximate)

# ফলাফল হয়:

# 0.30000000000000004

# কারণ দুইটা ছোট error একসাথে যোগ হয়ে যায়।

#  Step 4: কেন ঠিক 0.3 না?

# কারণ 0.3-ও binary-তে একই সমস্যা:

# 0.3 = 0.010011001100110011... (repeating)

# তাই কম্পিউটার যে “closest representable number” বানায়, সেটা হয়:

# 0.30000000000000004


from decimal import Decimal 

print(Decimal("0.1")+Decimal("0.4"))

print(type(Decimal("0.1")))

print(round(0.1+0.4+0.9))
print(round(0.1+0.54+0.921,2))

name = "Arafat"

print(name[0])
print(name[3])


first = "hello"
second = "world"

print(first,second)

print(first + second) #concatination
print(first + " " + second)

is_active = True
is_not_active = False

print(type(is_active))

