import csv
import os # python os module to interact with file paths on windows
from datetime import datetime as t #shortened to 't' to save time!



def main():

    def doc_reader(file): # accesses our unit_2_exam.txt file
        code_folder = os.path.dirname(os.path.abspath(__file__)) # finds the folder where this code is saved
        full_path = os.path.join(code_folder, file) # combines folder path and file name into one path
        with open(full_path, "r") as document: #opens file (as the variable 'document') in read only
            return [line.strip().split("|") for line in document] 
        ''' ^                    ^                       ^
        line 8 loops through each line in the doc with .strip() 
        to get rid of \n and whitespace.  Each line is then put 
        into a list and sent back to main, later (on line 18) 
        it gets assigned to a list called 'line_by_line'.

        ** Needs to be outside main() to be accessed correctly. I think?*
        Not sure in honesty, but it gave me problems before I took it out.
        If its working I wont touch it! ;v;
        '''
    
    def write_to_csv(csv_tbn, info):
        if csv_tbn.lower().endswith(".csv") != True:
            csv_tbn += ".csv"
            print("Your name choice did not have an extension, so we added it for you!")
        code_folder = os.path.dirname(os.path.abspath(__file__)) # finds the folder where this code is saved
        full_path = os.path.join(code_folder, csv_tbn) # combines folder path and file name into one path
        print("Saved! CSV File: " + "\033[38;5;208m",csv_tbn + "\033[0m""  Where to find:\n" + '\033[38;5;208m' + full_path + '\033[0m')
        with open(full_path, "w", newline="") as document: #opens file (as the variable 'document') in read only
            writer = csv.writer(document)
            writer.writerow(["Month", "Amount"])
            writer.writerows(info)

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

    def display_current_info(line_by_line, dev_value=1): #value I set for my convienience, user will not interact with
        
        if dev_value == 1:
            print("Month\t\tAmount")
            for month, amount in line_by_line:
                print(f"{month:<15}{amount}")
        if dev_value == 2:
            print("Option #\t\tMonth\tAmount")
            for num, (month, amount) in enumerate(line_by_line, start=1):
                print(f"{num:<5}{month:<10}{amount}")


    lineCleanup(2)
    print("The purpose of this program is XXXXXXXXXXXXXXXX REPLACE LATER XXXXXXXXXXXXXXXXXXXXX")
    print("Start Time: " + t.now().strftime("%m/%d/%y %I:%M:%S %p"))
    lineCleanup(3)

    #starting our program! Accessing the brightspace file...
    line_by_line = doc_reader('unit_2_exam.txt')
    display_current_info(line_by_line, 1)
    
    
     # by adding ':<15', '<' left aligns it and '15' makes sure it's spaced evenly

    #Making and naming our CSV file
    lineCleanup(2)
    csv_tbn = input("What would you like to call your csv file? ")
    write_to_csv(csv_tbn, line_by_line) #csv_tbn means csv to be named
    lineCleanup(2)



    '''choice = input("What would you like to do? Please select one below and hit 'ENTER'"
                           " 1 - Edit an existing value"
                           " 2 - Delete a value"
                           " 3 - Write new data to the CSV and close program"
                           "-1 - Close program without changes")'''
    #options
    def program_options(choice):
        def end_program(choice): # Ends program w/out changes
            if int(choice) == -1:
                print("No edits have been made, closing program. Good bye!")
                return None
        '''Allow users to interact with our program and their created file in numerous ways!
           like edit an existing value, delete, or write new values'''
        edit_selection_to_change = int #Before value to be edited
        edit_afterwards = str #Value to be finalized after an edit
        
        display_current_info(line_by_line, 2)

        
        if int(choice) == 1:
            edit_selection = int(input("Which of the following values would you like to edit?: "))
            end_program(edit_selection)
            
            lineCleanup(2)
            program_options(choice)
            lineCleanup(2)
            edit_afterwards = input("What would you like to replace this value with? Hit 'ENTER' when done.")
            end_program(int(edits_afterwards))
            line_by_line
            


    
    choice = input("What would you like to do? Please select one below and hit 'ENTER'\n"
                       " 1 - Edit an existing value\n"
                       " 2 - Delete a value\n"
                       " 3 - Write new data to the CSV and close program\n"
                       "-1 - Close program without changes\n\n"
                       "Your Selection: ")
    program_options(choice)











if __name__ == "__main__":
    main()
