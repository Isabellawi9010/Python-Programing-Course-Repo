# Unit 2 Exam By Leah Williams 11/30/26
import random

def main():
    
    print("The purpose of this code is XXXXXXXXXXXXXXX")
    employee_data = []
    existing_names= []
    existing_ids = []

    data_amt_given = int(input("How many new employees would you like to register?:(Please provide a number and hit 'ENTER')"))
    
    def make_employee(employee_list, names, ids):
        """ Streamlines adding info to the employee_data dictionary"""
        match = bool
        emp_name = input("Please type the name of the employee you'd like to register and hit 'ENTER'")
        emp_id = random.randint(1, 500)
        if emp_id in existing_ids:
            match = True
        while match == True:
            emp_id = random.randint(1, 500)
            if emp_id not in existing_ids:
                    match = False
        return employee_data, existing_names, existing_ids


    '''for i in range(data_amt_given):
        make_employee()
'''








if __name__ == "__main__":
    main()