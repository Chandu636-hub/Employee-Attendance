import csv
from datetime import datetime
FILE="attendance.csv"

def init_file():
    try:
        with open(FILE,"x",newline="") as f:
            writer=csv.writer(f)
            writer.writerow(["EmpID","Name","Date","InTime","OutTime"])
    except FileExistsError:
        pass
    
def log_in(emp_id,name):
    now=datetime.now()
    date=now.strftime("%Y-%M-%D")
    in_time=now.strftime("%H-%M-%S")
    with open(FILE,"a",newline="") as f:
        writer=csv.writer(f)
        writer.writerow([emp_id,name,date,in_time,""])
    print(f"{name} (ID:{emp_id} logged in at {in_time})")
    
def log_out(emp_id):
    rows=[]
    now=datetime.now()
    out_time=now.strftime("%H-%M-%S")
    with open(FILE,"r") as f:
        reader=csv.reader(f)
        rows=list(reader)
    for row in reversed(rows):
        if row[0]==emp_id and row[4]=="":
            row[4]==out_time
            break
    with open(FILE,"w",newline="") as f:
        writer=csv.writer(f)
        writer.writerow(rows)
    print(f"Employee {emp_id} logged out at {out_time}")
    
if __name__=="__main__":
    init_file()
    while True:
        print("Employee Attendance")
        print("1.Login")
        print("2.Logout")
        print("3.Exit")
        choice=input("Enter Your Choice:")
        if choice=="1":
            emp_id=input("Enter Employee ID")
            name=input("Enter Name")
            log_in(emp_id,name)
        elif choice=="2":
            emp_id=input("Enter Employee ID")
            log_out(emp_id)
        elif choice=="3":
            print("Exist")
            break
        else:
            print("Invalid Choice")
    