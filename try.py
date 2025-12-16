
"""
try:
  print(x)
except:
 print("error")
else:
  print("an error occurred")
finally:
  print("done bhai")



import mymodule as mx

a = mx.dic["Bandi"]
print(a)




try:

    num = int(input("Enter a number: "))
    result = 10 / num
    print(f"The result is {result}")

except ZeroDivisionError:
    # THE SAFETY NET (Specific for math errors)
    print("Oops! You cannot divide by zero.")

except ValueError:
    # THE SAFETY NET (Specific for text input errors)
    print("Hey! You didn't enter a number.")

print("End of program")


try:
   f = None("demo.txt","w")
   try:
    f.write("hi kaisa hai")
   except:
    print("something went wrong when writing to the file")
   finally:
    f.close()
except:
  print("something went wrong when opening the file")

"""

#exception using raise 
#x = -3

# if x < 0:
#     raise Exception("sorry, no numbers below zero")
"""
x = "harish"

if not type(x) is int:
    raise TypeError("Only integers are allowed")

"""

f = open("/Users/harishkumavat/Desktop/demo/xyz.txt")
print(f.read())