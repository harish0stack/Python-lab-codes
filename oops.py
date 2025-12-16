# class student:
#     name = input("name:")
#     bandi = input("no:")

#     def display(self):
#         print(f"name :{self.name}")
#         print(f"roll no; {self.bandi}",)

# s= student()
# s.display()

# class student:
#     name = ""
#     rollno = 23

#     def display(self):
#         self.name = input("enter name:")
#         self.rollno = input("rollno :")

#         print(f"name :{self.name}")
#         print(f"roll no; {self.rollno}",)

# s= student()
# s.display()

#defining our own exception class using the inheritence concept the of oops 

# class InsufficientBalanceError(Exception):
#     def _init_(self):
#         super()._init_(  
# f"Insufficient Funds!!!"
#         )



# class ATMaccount():

#     location = "USA"
#     def __init__(self,balance,accountno):
#         self.balance = balance
#         self.accountno = accountno
    
#     def withdraw(self,amount):
#         if amount > self.balance:
#             raise InsufficientBalanceError()

# class Dog:
#     def __init__(self,name,breed):
#         self.name = name
#         self.breed = breed
#         print(f"name:{self.name}")
#         print(f"breed:{self.breed}")

# s = Dog("john","kutta")



# class student:
#     def __init__(self,name,rollno):
#         self.name = name
#         self.rollno = rollno
#         print(f"name :{self.name}")
#         print(f"rollno:{self.rollno}")
#         print(self)
#         self.result()
    
#     def result(self):
#         s = int(input("enter the score of english:"))
#         d = int(input("enter the score of maths:"))
#         e = int(input("enter the score of science:"))
#         print("___RESULT____")
#         print(f"Total marks:{s+d+e}")
#         print(f"average:{s+d+e/3}")
#         print(f"percent:{s+d+e/300*100}")


# f = student("harish","27")




class Employee:
    def __init__(bsdk,emp_id,name):
        bsdk.emp_id = emp_id
        bsdk.name = name 
        print(f"{bsdk.name}")
        print(f"{bsdk.emp_id}")


s = Employee(56,"harsh")
print(s)



