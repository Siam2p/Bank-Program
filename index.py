# Python Banking Program

def show_balance(balance):
    print(f"\nYour balance is ${balance:.2f}\n")

def deposit(balance):
    amount = float(input("Enter an amount to be deposited: "))

    if amount<0:
        print("That's not a valid amount\n")
        return 0

    else:
        return amount

def withdraw(balance):
    amount = float(input("Enter you a amount to be withdrawn: "))

    if amount<0:
        print("Amount must bt greater then 0\n")
        return 0
    
    elif amount>balance:
        print("Insufficient funds\n")
        return 0

    
    else:
        return amount

def main():
    balance = 0
    is_running = True

    while is_running:
        print("Banking Program\n1.Show Balnce\n2.Deposit\n3.Withdraw\n4.Exit")
        choice = input("Enter your choice (1-4): ")
        if choice == "1":
            show_balance(balance)

        elif choice == "2":
            balance += deposit(balance)
        elif choice == "3":
                balance -= withdraw(balance)
        elif choice == "4":
            is_running = False
        else:
            print("That is not a valid choice\n")

    print("Think you! have a nice day!")

if __name__=="__main__":
    main()