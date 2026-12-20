import time
from quit import exit_program


# This function called choice helps you pick any course of your choice from home

def choice(course_choices, home):
    if course_choices == 1:
        print('\033c')
        print('Congratulations, you have succesfully enrolled for Mathematics...')
        time.sleep(2)
        return home()
    
    elif course_choices == 2:
         print('\033c')
         print('Congratulations, you have succesfully enrolled for Physics...')
         time.sleep(2)
         return home()

    elif course_choices == 3:
        print('\033c')
        print('Congratulations, you have succesfully enrolled for Further Math...')
        time.sleep(2)
        return home()

    elif course_choices == 4:
        print('\033c')
        print('Congratulation, you have succefully enrolled for Chemistry...')
        time.sleep(2)
        return home()

    elif course_choices == 9:
        return home()

    elif course_choices == 0:
      return exit_program()

    else: 
        print('\033c')
        print('Not a valid option...')
        time.sleep(2)
        return home()

        


        
