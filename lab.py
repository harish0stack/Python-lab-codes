"""
age = int(input(print("your age: ")))

if age>=18 :
    print("your an adult")
elif age>=13:
    print("your are an teenager")
else:
    print("your are a child ")


#for loop 
for i in range (4):
    print(i)

#while loop
count = 0
while count < 5:
    print(f"no is {count}")
    count += 1

#for loop variation 
for i in range(7):
    if i >= 3:
       continue
    print(i)


for num in range (2,6):
    print("num:", num)
    print(f"num; {num}")

for odd in range (1,5,2):
    print(f"odd no : {odd}")

def greet(name):
    print(f"good morning: {name}")
greet("harish")

def add(a,d):
    return a + d

relt = add(3,5)
print(relt)

y = 45
def call():
    print(y)

call()
print(y)

x = 6
def fun():
    x = 8
    return x
fun()
print(x)

nam = " python"
print(len(nam))

lis = [4,-7,-9,3,6]
print(sum(lis))
print(max(lis))
print(min(lis))
print(sorted(lis))
"""
""
"""
a = input("Enter the name:")
b = input("Enter the roll no:")
c = eval(input("Enter Maths marks:"))
d = eval(input("Enter Science marks:"))
h = eval(input("Enter English marks:"))



print("-----Student Report Card------")
print(f"Name : {a}")
print(f"Roll NO :{b}")
print(f"Total :{c+d+h}")
print(f"Average:{c+d+h/3}")

if c>35 and d>35 and h>35:
    print("Pass")
else:
    print("Fail")

if c >35:
    if d>35:
        if h>35:
         print("PASS")
        else:
         print("Fail")
    else:
       print("Fail")             
else:
    g = print("FAIL")
"""
from ast import literal_eval


a = literal_eval(input("value:"))

print(bool(a))