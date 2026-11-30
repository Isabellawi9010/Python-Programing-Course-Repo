# student_information.py
# Lesson 6 assignment by Leah Williams 11/30/26
def main():
    stud_info = {"Martha": {'id': 30, 'gpa': 3.8, 'credits-completed': 70, 'grades':[70, 90, 97, 97, 100, 97]},
                 "Samuel":{'id': 31, 'gpa': 3.5, 'credits-completed': 90, 'grades':[80, 65, 70, 80, 100, 90]},
                 "Ethan":{'id': 32, 'gpa': 3.9, 'credits-completed': 80, 'grades':[100, 90, 70, 88, 100, 99]},
                 "Marcus":{'id': 33, 'gpa': 3.2, 'credits-completed': 75, 'grades':[77, 80, 78, 85, 100, 89]}}
    
    print("\nHere is a dictionary of student info!:\n" + str(stud_info))

    #list student names
    print("\n\nHere are the following students:")
    for i in stud_info:
        print(i)

    #student info
    print("\n\nAccessing student info: ...")
    print("Name:\tID:\tGPA:\tCredits Completed:\tGrades:")
    for student, info in stud_info.items():
        stud_id = info["id"]
        gpa = info["gpa"]
        credits = info["credits-completed"]
        grades = info["grades"]
        print(f"{student}\t{stud_id}\t{gpa}\t{credits}\t\t\t{grades}")

    #student withdraws and is removed
    print("\nSamuel has withdrawn and his data will be removed...\n")
    stud_info.pop("Samuel")
    print("Remaining students: ")
    print("Name:\tID:\tGPA:\tCredits Completed:\tGrades:")
    for student, info in stud_info.items():
        stud_id = info["id"]
        gpa = info["gpa"]
        credits = info["credits-completed"]
        grades = info["grades"]
        print(f"{student}\t{stud_id}\t{gpa}\t{credits}\t\t\t{grades}")

    print("\n\n") # A little line cleanup...

    #Gpa info
    print("Gathering students' GPAs: ...")
    for student, info in stud_info.items():
        print(student, info.get("gpa"))

    print("\n\n") # A little line cleanup...

    #clear the data!
    print("School year has ended. Removing students from registry!")
    stud_info.clear()
    print(stud_info)
    print("\n")

    print("Completed by, Leah Williams")

if __name__ == "__main__":
    main()