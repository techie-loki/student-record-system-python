students = []


while True:

    print("1. Add Student")
    print("2. View Student")
    print("3. Search Student")
    print("4. Show Topper")
    print("5. Exit")

    try:
        option = int(input("Enter the option : "))

        if option == 5:
            break

        elif option == 1:

            name = (input("Enter the student name : "))
            mark = int(input("Enter the mark : "))

            students.append((name,mark))


        elif option == 2:

            for i,student in enumerate(students,start=1):
                print(f"{i} : {student}")

        elif option == 3:

            student_name = input("Enter the student name : ")

            for student in students:

                if student_name == student[0]:
                    print(student)

        elif option == 4:

            highest_mark = 0
            topper = " "

            for name,mark in students:

                if mark > highest_mark:

                    highest_mark = mark
                    topper = name

            print(f"{topper} : {highest_mark}")



    except ValueError:
        print("Invalid input! Kindly enter the valid option (01 to 06)")