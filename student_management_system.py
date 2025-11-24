class Student():
    def __init__(self,name,grade,rollno):
        self.name=name
        self.grade=grade
        self.rollno=rollno
Students=[]
while True:
    print("""
        Student Management System
          1. Add Student
          2. View All
          3. Search by Roll No
          4. Class Average
          5. Exit
          """)
    choice=input("Select your action(1-5): ").strip()
    if choice=="5":break
    elif choice=="4":
        tm=0
        if len(Students)==0: 
            print("No students added to class")
            continue
        for s in Students:tm+=s.grade
        print(f"Class Average is {tm/len(Students)}")
    elif choice=="3":
        srin=input("Enter roll no to search: ").strip()
        if len(Students)==0:
            print("No students found in class")
            continue
        stu=None
        for s in Students:
            if s.rollno==srin:
                stu=s
                break
        if stu:print(f"Name: {stu.name}\nGrade: {stu.grade}\nRollno: {stu.rollno}")
        else:print(f"Student with rollno {srin} doesn't exist in system. Check if you entered the correct rollno")
    elif choice=="2":
        if len(Students)==0:
            print("No students found in class")
            continue
        print("Students in class:\n\n")
        for stu in Students:
            print(f"Name: {stu.name}\nGrade: {stu.grade}\nRollno: {stu.rollno}\n-----------------------------")
    elif choice=="1":
        n=input("Enter student name: ").strip()
        g=input("Enter student grade(0-100): ").strip()
        if not g.isdigit() or int(g)>100 or int(g)<0:
            print("Invalid grade input. Try again")
            continue
        r=input("Enter student roll no: ").strip()
        Students.append(Student(n,int(g),r))
    else: print("Invalid input. Select again")
        
    