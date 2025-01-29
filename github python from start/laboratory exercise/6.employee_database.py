employee=dict()
while True:
    print("========Employee Database=========\n")
    print("1.Create employee \n2.Add new employee \n3.Search employee \n4.Delete employee \n5.Display \n")
    print("==================================")
    choice=int(input("enter the choice:"))
    if choice==1:
        n = int(input("enter the number of employees:"))
        for i in range(n):
            print("------------------------------------")
            print("enter teh employee {0} details".format(i+1))
            print("------------------------------------")
            empid=int(input("enter the employeeid:"))
            
            empdetails=[]
            empname=input("enter the employee name:")
            empdob=input("enter the dob:")
            designation=input("enter the disignation:")

            empdetails.append(empname)
            empdetails.append(empdob)
            empdetails.append(designation)
            employee[empid]=empdetails
            print("------------------------------")
        
    elif choice==2:
        empid=int(input("enter the employeeid:"))

        empdetails=[]
        empname=input("enter the employee name:")
        empdob=input("enter the dob:")
        designation=input("enter the disignation:")

        empdetails.append(empname)
        empdetails.append(empdob)
        empdetails.append(designation)
        employee[empid]=empdetails
        print("-----------------------------")

    elif choice==3:
        eid=int(input("enter the employeeid to display:"))
        print(employee.get(eid))
        print("-------------------------------")

    elif choice==4:
        eid=int(input("enter the employeeid to delete:"))
        print(employee.pop(eid))
        print("--------------------------------")

    elif choice==5:
        status = bool(employee)
        if status == False:
            print("\n no employee details found to print\n")
        else:
            print(employee)
    else:
        print("invalid choice")
        break