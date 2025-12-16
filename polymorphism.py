# class Animal:
#     def sound(self):
#         print("animal makes sound")

# class Dog(Animal):
#     def sound(self):
#         print("bow bow")

# class cat(Animal):
#     def sound(self):
#         print("meow meow")

#creating 3 different object(has no data arttubutes) using three different class among which two are child class of the parent class
# s = Animal()
# b = Dog()
# c = cat()

#accessing/passing the created object to the method/function of the class
# s.sound()
# b.sound()
# c.sound()


#compile time polymorphism 
#first way of doing overloading in compiletime polymorphism by assigning some default argument to the paramter 
# class Calculator:
#     def add(self,a,b=3,c=3,f=5):
#         return a+b+c+f

# a = Calculator()
# print(a.add(3))
# print(a.add(4,5,6,6))


#the better way of doing the overloading is to use the *args keyword which accepts "n' no of arguments 
# class Calculator:
#     def add(self,*args):
#       if len(args) == 2:
#         print(args)
#         print("adding two no")
#         return args[0] + args[1] 
#       elif len(args) == 3:
#         print("adding three no")
#         return args[0] + args[1] + args[2]
#       elif len(args) == 4:
#         print("adding four no")
#         return args[0] + args[1] + args[2] + args[3]
#       else :
#         print("error ocurred")
#         return None 


# a = Calculator()
# print(a.add(3))
# print(a.add(4,5))


class vehicle:
    def __init__(self,brand,price):
        self.__bro = brand             #public data sttributes 
        self.__bmw= price             #public data sttributes
#         print(c.bro)
#         print(c.bmw)

# c = Car("mercedes",45000)
# print(c) 
# print(c.bro)
# print(c.bmw)

class car(vehicle):
    def __init__(self,brand,price,fuel):
        super().__init__(brand,price)
        self.fuel = fuel

    def show(sell):
        print("nice car")

v = car("bmw",3456,"petrol")
print(v.__bro)
print(v.__bmw)
print(v.fuel)

