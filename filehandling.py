# with open("demo.txt","w") as f:
#     f.write("woops! i have deleted the content")


# with open("demo.txt","r") as f:
#     print(f.read(15))

# with open("demo.txt","a") as f:
#     f.write("  kasia hai bhai")

# with open("demo.txt","r") as f:
#     print(f.read())

def check_age(age):
    if age < 0:
        raise ValueError("Negative Age!") # You THROW the ball here

# Main part of the code
try:
    check_age(-5) # You threw the ball...
except ValueError:
    print("Caught it! Moving on...") # ...and the main code CAUGHT it.
    
print("Program continues smoothly.")