import time

complaints_email = 'ilsunila@gmail.com'
def lodge_complaints(home):
    print('\033c')
    print('Complaints received!')
    print('Please, reach out to us via this channel for complaints.')
    print(f'Send your complaints to this email: {complaints_email}')
    time.sleep(6)
    return home()
