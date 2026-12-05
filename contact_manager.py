# Lesson 8 Assignment. By Leah Williams 12/4/26
import csv
import os # python os module to interact with file paths on windows


def lineCleanup(border_option):
        ''' Border options and white space for simple code cleanup!'''
        border_option = border_option
        if border_option == 0:
            print("\n\n")
        if border_option == 1:
            print("\n")
        if border_option == 2:
            print("--------------------------------------------------------")
        if border_option == 3:
            print("========================================================")


def create_csv(csv_tbn):
        ''' Creates a new, blank, csv file!'''
        if csv_tbn.lower().endswith(".csv") != True:
            csv_tbn += ".csv"
            print("Your name choice did not have an extension, so we added it for you!")
        code_folder = os.path.dirname(os.path.abspath(__file__)) # finds the folder where this code is saved
        full_path = os.path.join(code_folder, csv_tbn) # combines folder path and file name into one path
        print("Saved! CSV File: " + "\033[38;5;208m",csv_tbn + "\033[0m""  Where to find:\n" + '\033[38;5;208m' + full_path + '\033[0m')
        lineCleanup(1)               # ^ Makes the text orange for better clarity!                       # turns text white again ^
        lineCleanup(2)
        with open(full_path, "w", newline="") as document: #opens file (as the variable 'document') in read only
            writer = csv.writer(document)
            writer.writerow(["Name", "Phone", "Email"])
        return full_path

def     program_createline(full_path):
            ''' Option 2, Create a new contact '''
            lineCleanup(2)
            new_name = input("Please enter a name: ")
            new_phone = input("Please enter a phone number (123-456-7890): ")
            new_email = input("Please enter new email: ")

            with open(full_path, "a", newline="") as document: # Writes to the document
                writer = csv.writer(document)
                writer.writerow([new_name, new_phone, new_email])
            
            lineCleanup(2)
            print(f"Added a new contact!: Name:{new_name}, Phone:{new_phone}, Email:{new_email}") # lists the new line added
            lineCleanup(2)



def display_current_info(full_path): 
        ''' Displays the current info'''
        lineCleanup(2)
        print(f"{'Contact #':<12}{'Name':<20}{'Phone':<18}{'Email'}")
        lineCleanup(2)
        with open(full_path, "r", newline="") as document:
                reader = csv.reader(document)
                next(reader, None)
                for num, (name, phone, email) in enumerate(reader, start=1): #prints by each line of contact
                    print(f"{num:<12}{name:<20}{phone:<18}{email}")
        lineCleanup(2)



def program_edit(full_path):
        ''' Option 4, edit an existing value'''
        with open(full_path, "r", newline="") as document:
            contacts = list(csv.reader(document))

        if len(contacts) <= 1:
            print("Nothing to edit, contact list empty") # Go make friends or whatever! (joke)
            return


        display_current_info(full_path) # prints what you currently have

        try:
            edit_selection = int(input("Which contact would you like to edit?: "))
        except ValueError:
            print("Error: Invalid entry. Please enter a valid contact number.")
            return

        if edit_selection < 1 or edit_selection >= len(contacts):
            print("Error: Contact not found!")
            return
        new_phone = input("Enter the new phone number: ")
        new_email = input("Enter the new email: ")
        contacts[edit_selection][1] = new_phone
        contacts[edit_selection][2] = new_email

        with open(full_path, "w", newline="") as document:
            writer = csv.writer(document)
            writer.writerows(contacts)

        lineCleanup(2)
        print("Changes made. Posting current values: " )
        display_current_info(full_path)

def contactman_options():
    choice = ""
    active_file = ""
    while choice != "5":
        choice = input("What would you like to do? Please select one below and hit 'ENTER'\n"
                                     " 1 - Create a new contact file\n"
                                     " 2 - Add a new contact\n"
                                     " 3 - View all your contacts\n"
                                     " 4 - Edit an existing contact\n"
                                     " 5 - Save and Exit\n\n"
                                     "Your Selection: ")
        
        if choice == "1":
            csv_tbn = input("What would you like to call your csv file? ")
            active_file = create_csv(csv_tbn)
        elif choice in ("2", "3", "4") and active_file == "":
            print("Please create a CSV file first using Option 1!")
        elif choice == "2":
            program_createline(active_file)
        elif choice == "3":
            display_current_info(active_file)
        elif choice == "4":
            program_edit(active_file)
        elif choice == "5":
            print("All changes saved! Thanks for using my program. Goodbye!") # This is not a lie. I accidentally saved per option, so this really only outputs a farewell msg
        else:
            print("Invalid entry, please answer 1 through 5.") # catches any invalid inputs

def main():
    print("Hello! Thank you for using the Contact Manager Program")
    lineCleanup(2)
    lineCleanup(1)

    contactman_options()

    print("Completed by, Leah Williams")

if __name__ == "__main__":
    main()   