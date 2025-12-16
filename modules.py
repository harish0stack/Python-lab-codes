"""
import math 

print(math.pi)
print(math.sqrt(25))
print(math.pow(2,2))



print(math.ceil(-2.3))
print(math.floor(4.9))


import datetime
now = datetime.datetime.today()
print(now)

today = datetime.date.today()
print(today)

d = datetime.date(2025,12,2)
print(d)
print(d.strftime('%m/%d/%y'))

"""

# import random
# print(random.random())
# print(random.randint(1,10))
# items = ["apple","banana","mango"]
# print(random.choice(items))

# cards = [1,2,3,4,5,6]
# random.shuffle(cards)
# print(cards)
"""
lis = ["hiteksha","harish","harsh","item","oop","kaisa","ho","kidar","gya ho"]

for loop with explicitly mentioning the i counter variable 
i = 0 
for list in lis:
   print(f"no: {i} ,name: {list}")
   i  += 1
"""
#enumerate used 
# for i,friends in enumerate(lis):
#       print(f"no: {i} ,name: {friends}")
 
# colors = ("red", "blue", "green")

# for i, color in enumerate(colors):
#     print(f"{i} -> {color}")
    

import mymodule as mx
"""
mymodule.greet(input())

a = mx.dic["Bandi"]
print(a)

"""
#a = int(input())
#print(mx.square(a))
#print(mx.even(79))
print(mx.square_root(36))
