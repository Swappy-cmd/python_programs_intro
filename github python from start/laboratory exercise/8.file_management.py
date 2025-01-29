def write():
    string = input("Enter the paragraph: ")
    file_path = r"C:\Users\swapn\OneDrive\Documents\python plc\github python from start\laboratory_exercise.txt"

    with open(file_path, "w") as file:
        file.write(string)

def read():
    file_path = r"C:\Users\swapn\OneDrive\Documents\python plc\github python from start\laboratory_exercise.txt"

    with open(file_path, "r") as file:
        data = file.read()

    print("-----------------------")
    print("Original Content")
    print("-----------------------")
    print(data)
    
    print("-----------------------")
    print("Modified Content")
    print("-----------------------")
    print(data.title())
    print("-----------------------")

write()
read()
