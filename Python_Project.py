balance = 5000
correct_pin = 1234

while True:
    entered_pin = int(input("Enter your 4-digit PIN: "))
    if entered_pin == correct_pin:
        print("PIN verified successfully!")
        break
    else:
        print("Incorrect PIN! Please try again.")

while True:
    option = int(input("\nEnter option: "))
    if option == 1:
        deposit = int(input("Enter amount: "))
        balance += deposit
        print(balance)
    elif option == 2:
        withdraw = int(input("Enter amount: "))
        if balance >= withdraw:
            balance -= withdraw
            print(balance)
        else:
            print("Insufficient balance")
    elif option == 3:
        print(balance)
    elif option == 4:
        print("Exit")
        break
    else:
        print('Invalid choice')
