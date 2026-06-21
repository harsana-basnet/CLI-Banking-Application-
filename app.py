
from Bankclass import Bank
from storage import all_accounts
from Functions import findAccountByAccountNumber


def BankApp():
    # ── Auth loop ────────────────────────────────────────────────
 print("\n===== Welcome to the Bank Application =====")
 while True:
    print("\n1. Login")
    print("2. Register")
    print("3. Exit")

    auth_choice = input("Enter your choice (1-3): ").strip()

    if auth_choice == "1":
        username = input("Enter username: ").strip()
        password = input("Enter password: ").strip()

        if username in users and users[username] == password:
            logged_in_user = username
            print(f'\nLogin successful! Welcome, {username}.')
            break
        else:
            print('Invalid username or password. Please try again.')

    elif auth_choice == "2":
        username = input("Choose a username: ").strip()

        if username in users:
            print('Username already exists. Please choose a different one.')
            continue

        password = input("Choose a password: ").strip()
        confirm = input("Confirm password: ").strip()

        if password != confirm:
            print('Passwords do not match. Please try again.')
        elif len(password) < 4:
            print('Password must be at least 4 characters.')
        else:
            users[username] = password
            print(f'Account registered successfully! You can now log in, {username}.')

    elif auth_choice == "3":
        print('Thank you. Goodbye!')
        exit()

    else:
        print('Invalid choice. Please enter 1, 2, or 3.')

    while True:
        print("\n===== Welcome to Bank Application. =====")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. show Details")
        print("5. Exit")

        choice = int(input('Enter your choice(1-5):'))

        #Create account.
        if choice == 1:
            y_n = input('Do you really want to create account?(y/n):')
            if y_n =='y':
                name = input('enter your name:')
                balance = float(input('enter your initial balance:'))

                if balance >= 100:
                    b = Bank(name,balance)
                    all_accounts .append(b)
                    print(f'Account created with name {b.account_name} and acc/no,{b.account_number}')
                else:
                    print('please deposit atleast Rs100,initial balance to create account.')
            else:
                print('continue with your transaction.')


        #Deposit amount
        elif choice == 2:

            y_n = input('Do you really want to create account?(y/n):')
            if y_n =='y':
                acc_number = input('Enter your account number:')
                find_acc = findAccountByAccountNumber(acc_number) 
                if find_acc:
                    balance = float(input('enter your amount of balance:'))

                    if balance >= 100:
                        find_acc.deposit(balance)
                    else:
                     print('deposit amount must be greater than 100')
                else:
                    print('Account number doesnt match.no acc found.') 
            else:
                print('continue with your transaction.')
        

        # Withdraw money.
        elif choice == 3:
            y_n = input('Do you really want to create account?(y/n):')
            if y_n =='y':
                acc_number = input('Enter your account number:')
                find_acc = findAccountByAccountNumber(acc_number) 
                if find_acc:
                    balance = float(input('enter your initial balance:'))
                    
                    if balance >= 100:
                        find_acc.withdraw(balance)
                    else:
                     print('withdraw amount must be greater than 100')
                else:
                    print('Account number doesnt match.no acc found.') 
            else:
                print('continue with your transaction.')
        #show details.
        elif choice == 4:
            y_n = input('Do you really want to create account?(y/n):')
            if y_n =='y':
                    acc_number = input('Enter your account number:')
                    find_acc = findAccountByAccountNumber(acc_number) 
                    if find_acc:
                        find_acc.print_details()
                    else:
                        print('Account number doesnt match.no acc found.') 
            else:
                    print('continue with your transaction.')


        #Exit
        elif choice == 5:
            print(f'Thankyou for choosing us.')
            break
        else:
            print('Invalid Input.')


    # name = int(input('enter your name:'))
    # balance = float(input('enter your initial balance:'))
    # b = Bank(name,balance)
    # all_accounts.append(b)
