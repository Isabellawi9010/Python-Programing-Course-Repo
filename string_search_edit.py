# Lesson 10 Assignment, Leah Williams 12/2/26
def main():
    #Code description
    print("\nThe purpose of this program is to allow a user to edit previously input data if they so choose to.") #REPLACE LATER!
    print("The user will type an original string then a sub string. if the substring is found in the original statement,")
    print("the user will be given a choice to or to not edit. Changes will then be applied.\n\n\n")

    #initializing blank variables for use later V
    usr_original_string = ""
    usr_search_terms = "" 
    keyword_index = 0

    #functions
    def headers(border_type):
        ''' Cleans up the terminal a little with some borders.'''
        if border_type == 3:
            print("=============================================")
        if border_type == 2:
            print("---------------------------------------------")
        if border_type == 1:
            print("\n")
        if border_type == 0:
            print("\n\n")

    def get_usr_text(usr_original_string, usr_search_terms):
        ''' This function gather's data from the user to be searched through and/or edited later'''
        usr_original_string = input("Please type text you'd like to search for keywords in and hit 'ENTER' when done!: ")
        usr_search_terms = input("Please type what you'd like to search for within the previous text entered: ")
        # This is the substring the user is searching for ^
        headers(1)
        return usr_original_string, usr_search_terms
        
    
    def text_check():
        ''' This function checks whether or not the search term actually
        exists in the provided data. Returns starting index if found and an index of -1 if not found.'''
        if usr_search_terms in usr_original_string: # term found
            print('Search term "' + usr_search_terms + '" found!')
            keyword_index = usr_original_string.find(usr_search_terms) #sets starting keyword index using find() func.
            print("The starting index for the searched term is " + str(keyword_index))
        else: # term not found 
            print("Sorry, unable to find " + usr_search_terms + " in " + usr_original_string)
            keyword_index = -1
        headers(1)
        return keyword_index

    def replace(keyword_index):
        ''' This function gives the user an option to edit their original string if 
        the term they searched was found.'''

        edit_choice = "a" #default/placeholder value
        acceptable_values = [ "yes", "y", "no", "n"] #valid responses to edit question
        new_text = "" # To be changed by user later if they decide to edit
        if keyword_index != -1:
            while edit_choice == "a":
                    #if the search term is found/not invalid, ask the user if they want to edit
                    edit_choice = (input("Would you like to replace or edit the term you selected within your original message? "))
                    #checks for valid response to yes or no
                    while edit_choice.lower() not in acceptable_values: #repeaedly asks user until valid response given
                        edit_choice = (input("You have entered an invalid response, please try again.\nWould you like to replace or edit the term you selected within your original message? "))
                    
                    if edit_choice.lower() in ["yes", "y"]:
                        new_text = input("What would you like to replace the search term with? ")
                        end_index = keyword_index + len(usr_search_terms)
                        updated_usr_text = usr_original_string[:keyword_index] + new_text + usr_original_string[end_index:]
                        ''' the updated text is made by taking the starting index of the keyword found in the original text, placing
                        the new text at that spot, then completing the rest of the old string. Essentially cutting out the old
                        word/phrase. '''
                        headers(2)
                        print("Your new message is: \n"+updated_usr_text)
                    if edit_choice.lower() in ["no", "n"]: 
                        print("No replacements have been made")
        headers(0)

    #actually calling the functions :)
    usr_original_string, usr_search_terms = get_usr_text(usr_original_string, usr_search_terms)
    keyword_index = text_check()
    replace(keyword_index)

    headers(3)
    print("Thank you for using my program! - Sincerely, Leah W.")
    print("Completed by, Leah Williams")

if __name__ == "__main__":
    main()