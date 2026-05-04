student = {}

while True:
    print("------------- Student Manager App --------------")
    print("Choice anyone")
    print("1 - For Add student")
    print("2 - For View All Students")
    print("3 - For Name wise passing logic Viewer")
    print("4 - Exit for Program")

    choice  = input("Enter Which One Your's Choice : ")

    # add Student logic 
    if choice == "1":
        name = input("Enter Student name : ")
        marks = int(input("Enter Student Marks : "))
        student[name] = marks
        print(f"{name} is Succesfully Added 📢")

    # view Student logic
    elif choice == "2":
        if not student:
            print("Student not found!")
        else:
            for name,marks in student.items():
                print(f"{name} : {marks}")

    # Namewise Passing View Logic 
    elif choice == "3":
        name = input("Enter your Student name : ")

        if name in student:
            marks = student[name]

            if marks >= 40:
                print(f"{name} : Passed👌👌")
            else:
                print(f"{name} : Failed! Try Next Time Better. Gook Luck 🥺🥺")

        else:
            print("Student Not Found!")

    # Exit 
    elif choice == "4":
        print("Exited")
        break

    else:
        print("In-valid Input. Enter Valid Choice Only.")