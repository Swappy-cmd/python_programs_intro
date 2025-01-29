number=[]
n=int(input("enter size of the list:"))
while True:
    if n>0:
        i=int(input("enter the element to insert:"))
        number.append(i)
        n=n-1
    else:
        break
print("list:",number)
while True:
    print("\n==========MENU============")
    print("1.inserting at specific position \n2.remove the values from the list \n3.adding the elements to the list \n4.display the list \n5.exit \n")
    choice=int(input("enter the choice:"))
    if(choice==1):
        position=int(input("enter the position to insert:"))
        item=int(input("enter the item to insert at the given position:"))
        number.insert(position,item)
    elif(choice==2):
        position=int(input("enter the item to insert at the given position:"))
        number.insert(position,item)
    elif(choice==2):
        position=int(input("enter the position to delete an item:"))
        number.pop(position)
    elif(choice==3):
        item= int(input("enter an item an add:"))
        number.append(item)
    elif(choice==4):
        print("\n====List Content======")
        print(number)
    elif(choice==5):
        print("exiting....")
        break