import time
# import sys
from quit import exit_program
from choices import choice
from enquiries import make_enquiries
from complaints import lodge_complaints
from donate import donation 

def home():
    print('\033c')
    print('Welcome to ILS USSD code:')
    print('1. To register your child, press 1')
    print('2. To make enquiries, press 2')
    print('3. To lodge complains, press 3')
    print('4. To donate, press 4')
    print('0. To quit, press 0')

    value = int(input('Enter your choice: ').strip())
    
    if value not in [0, 1, 2, 3, 4]:
        print('Not a valid option or choice.')
        time.sleep(2)
        return home() 

    if value == 0:
        return exit_program()

    if value == 1:
        print('\033c')
        print('Welcome to ILS, we promise to serve you better.')
        print('Please, pick a course of your choice:')

        course_choices = [
            'Mathematics',
            'Physics',
            'Further Math',
            'Chemistry',
        ]
                          
        for idx, course in enumerate(course_choices, start=1):
            print(f'{idx}. {course}')

        print('9. press 9 to go home')
        print('0. to quit')

        try:
            course_choices = int(input('Enter your course choice: ').strip())
        except ValueError:
            print('Not a valid integer number')
            time.sleep(2)
            return home()
        return choice(course_choices, home)
    
    elif value == 2:
        return make_enquiries(home)

    elif value == 3:
        return lodge_complaints(home)

    elif value == 4:
        return donation(home)
    
home()