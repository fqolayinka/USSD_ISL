import time

email = "fqolayinka@gmail.com"
phone_number = "08087195813"
facebook = 'Quadri olayinka'

def make_enquiries(home):
    print('\033c')
    print('To make an enquiry, reach out to us via these medium:')
    print(f'Email: {email}')
    print(f'Phone: {phone_number}')
    print(f'Username: {facebook}')
    time.sleep(5)
    return home()
    