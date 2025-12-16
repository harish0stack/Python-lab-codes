
class Employee:
    def __init__(tell,name,emp_id):
        tell.emp_id = emp_id
        tell.name = name 
    

    def show_details(tell):
        print(f"Name :{tell.name}")
        print(f"Employee id:{tell.emp_id}")

    
class manager(Employee):
    def __init__(self,name,emp_id,teamsize):
        super().__init__(name,emp_id)
        self.teamsize = teamsize
    
class developer(Employee):
    def __init__(tell,name,emp_id,programming_lang):
        super().__init__(name,emp_id)
        tell.programming_lang = programming_lang
    
    def show_developer_info(self):
        super().show_details()
        print(f"Programming lang : {self.programming_lang}")

class intern(Employee):
    
    def show_intern_info(self):
        print("Role: Intern")
        print("name",self.name)
        print("empid :" ,self.emp_id)
        # print(f"duration (months):{self.duration}")





s = developer("harsh",56,"python")
s.show_intern_info()

# f = intern("harsh",56,3)
# f.show_intern_info()


# print('''Choose your employee type:
#          1. Manager
#          2. developer
#          3. intern''')

# choice = int(input("enter the your choice(1-3):"))

# name = input("enter the name :")
# empid = int(input("employee id: "))

# if choice == 1:
#     teamsize = int(input("enter the size:"))
#     emp = manager(name,empid,teamsize)
# elif choice== 2:
#     lan = input("enter the lag;")
#     emp = developer(name,empid,lan)
# elif choice == 3:
#     dur = int(input("enter the no of months:"))
#     emp = intern(name,empid,dur)
# else:
#     print("invalid choice")
#     emp = None

# print("\n Employee details:")
# emp.show_details()

# if choice ==1 :
#     print("team size:",emp.teamsize)
# elif choice==2:
#     print("Programming language",emp.programming_lang)
# elif choice ==3:
#     print("Duration (months):",emp.duration)
    