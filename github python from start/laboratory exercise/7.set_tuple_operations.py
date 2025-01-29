setdata=set()
tupledata=tuple()
while 1:
    choice=input("enter your choice \nS : set operation\nT : tuple Operations\nN: Terminate\n")
    if choice=="s":
        while 1:
            print("choose the set operation \n1:add/insert \n2:remove/delete \n3:update/append \n4:display/view \n0:exit")
            operations=int(input())
            if operations==1:
                data=input("enter the elements to add:")
                setdata.add(data)
                print(setdata)
            elif operations ==2:
                data=input("enter the element to delete:")
                setdata.discard(data)
                print(setdata)
            elif operations ==3:
                data=input("enter the elements to update:")
                setdata.update(data)
                print(setdata)
            elif operations==0:
                break
            else:
                print("invalid choice")
    elif choice =="t":
        while 1:
            print("choose the set operation \n1:add/insert \n2:delete tuple \n3:display/view \n0:exit\n")
            operations=int(input())
            if operations == 1:
                data=input("enter the elements to add:")
                tupledata+=(data)
            elif operations==2:
                del tupledata #tupdata
                print("tuple deleted")
            elif operations==3:
                print(tupledata)
            elif operations==0:
                break
            else:
                print("invalid choice")
    elif choice=="n":
        break