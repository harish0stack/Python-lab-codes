# def my_decorator(myfunction):
#     def wrapper():    
#        print("--start--")
#        myfunction()
#        print("---end---")
#     return wrapper


# @my_decorator
# def kuch():
#     print("processing ma hai")


# kuch()
# a = 0

# while a <= 9:
#   print(a*f"{a}")
#   a += 1

import time 

def logger(func):
    def wrapper():
        start_time = time.time()
        func()
        end_time = time.time()
        print(f"[LOG] Exceution time:{end_time-start_time}")  
    return wrapper   

@logger
def process():
    print("[LOG] process data started")
    print("Processing data....")
    time.sleep(2)
    print("[LOG] process_data ended")




@logger
def report():
    print("[LOG] generate_report started")
    print("Generating report....")
    time.sleep(2)
    print("[LOG] generate_report ended")



@logger
def file():
    print("[LOG] upload_file started")
    print("Uploading file....")
    time.sleep(2)
    print("[LOG] upload_file ended")


process()
report()
file()