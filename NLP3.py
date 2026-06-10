# **Identity Operator (আইডেন্টিটি অপারেটর)** হলো এমন অপারেটর যা পরীক্ষা করে দুটি ভেরিয়েবল **একই অবজেক্টকে নির্দেশ করছে কিনা**।

# Python-এ দুটি Identity Operator আছে:

# * `is` → দুটি ভেরিয়েবল একই অবজেক্টকে নির্দেশ করলে `True` দেয়।
# * `is not` → দুটি ভেরিয়েবল ভিন্ন অবজেক্টকে নির্দেশ করলে `True` দেয়।

# উদাহরণ:

#python
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b)      # True
print(a is c)      # False
print(a == c)      # True


# **ব্যাখ্যা:**

# * `a is b` → `True`, কারণ `a` এবং `b` একই অবজেক্টকে নির্দেশ করছে।
# * `a is c` → `False`, কারণ `a` ও `c` আলাদা অবজেক্ট, যদিও তাদের মান একই।
# * `a == c` → `True`, কারণ তাদের মান (value) সমান।

# **সংক্ষেপে:**

# * `==` → মান (value) তুলনা করে।
# * `is` → অবজেক্টের পরিচয় (identity) তুলনা করে।





a = [1,2,3]
b = [1,2,3]
c = a

print(a == b)
print(a is b)

print(type(a))
print(type(b))
print(id(a))
print(id(b))

print(a is c)
print(a==c and a is c)



result = None

if result is None:
    print("no result")

if result == None:
    print("No result")


x = 256
y = 256

print(x is y)

x = 299
y = 299

print(x is y)


# আপনি যদি array/list-এর ক্ষেত্রে is ব্যবহার করেন, তাহলে False আসার কারণ হলো দুটি আলাদা list/array একই মান ধারণ করলেও তারা সাধারণত আলাদা অবজেক্ট।

# উদাহরণ:

a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)  # True
print(a is b)  # False

# এখানে:

# a == b → True, কারণ দুই list-এর মান একই।
# a is b → False, কারণ a এবং b মেমরিতে দুটি ভিন্ন object।

#Membership Operator
# Python-এ Membership Operator ব্যবহার করা হয় কোনো উপাদান (element) একটি sequence-এর (যেমন list, tuple, string, set) মধ্যে আছে কিনা তা পরীক্ষা করার জন্য।

# দুটি Membership Operator আছে:

# in → উপাদানটি থাকলে True দেয়।
# not in → উপাদানটি না থাকলে True দেয়।

name = "AAbdullaah"
print('A' in name)
