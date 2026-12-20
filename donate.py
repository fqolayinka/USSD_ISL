import time


account_number = '12345678901'

def donation(home):
    print('\033c')
    print('Thank you for your willingness to donate to ILS Unilag chapter.')
    print(f'You can donate to the account number displaying on your screen: {account_number}')
    time.sleep(5)
    return home()

