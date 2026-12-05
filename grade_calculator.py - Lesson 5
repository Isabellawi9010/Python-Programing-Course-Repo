# grade_calculator.py
# By Leah Williams 11/25/26
import random

def main():
    grades = [ ]
    usrInput = 1
    while usrInput != -1: # Allow user to input grades until break code (-1) is entered.
        usrInput = int(input("Please enter a grade or '-1' to quit: "))
        if usrInput != -1:
            grades.append(usrInput) #if user doesn't quit then append their grade like they asked.
    print("---------------------------------------------------")
    print("Grades: " + str(grades))

    print("---------------------------------------------------") # lowest grade rmv
    print("Removing lowest grade!: " + str(min(grades)))
    lwGradePos = grades.index(min(grades)) 
    grades.pop(lwGradePos)
    print(grades)


    print("---------------------------------------------------") #random grade rmv
    randGrade = random.choice(grades)
    print("Removing random grade!: " + str(randGrade))
    grades.remove(randGrade)
    print(grades)

    print("---------------------------------------------------")  # edit grade

    listlength = len(grades) 
    headerLabel = 0
    while headerLabel < listlength:
       
        print("Grade: " + str(grades[headerLabel]) + " Index: " + str(headerLabel))      
        headerLabel += 1
    grade_edit_index = int(input("Time to edit a grade! Which would you like to edit? (Please type a number between 1 and " + str(listlength) + " and hit enter!"))-1
    grade_change_value = int(input("What would you like to change this grade into?"))

    grades[grade_edit_index] = grade_change_value
    print(" Grade changed to: " + str(grades[grade_edit_index]))

    print("---------------------------------------------------")  # Sort values and reverse order
    grades.sort(reverse=True)
    print("Sorting and reversing order!")
    print(grades)

    print("---------------------------------------------------")  # totals and avg
    print("Gathering total and finding average!: ")
    total = sum(grades)
    avg = total / len(grades)
    print(f"Total: {total}")      
    print(f"Average: {avg}")  

    print("Completed by, Leah Williams")

if __name__ == "__main__":
    main()
