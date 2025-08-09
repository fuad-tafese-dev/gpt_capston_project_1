# main.py

import banking

def display_menu():
    """Displays the menu options."""
    print("\nBanking System Menu:")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. View Balance")
    print("5. Exit")

def main():
    """Main function to run the banking system."""
    while True:
        display_menu()
        choice = input("Choose an option (1-5): ")

        if choice == '1':
            account_name = input("Enter account name: ")
            try:
                initial_deposit = float(input("Enter initial deposit: "))
                banking.create_account(account_name, initial_deposit)
            except ValueError:
                print("Please enter a valid amount.")

        elif choice == '2':
            account_name = input("Enter account name: ")
            try:
                amount = float(input("Enter deposit amount: "))
                banking.deposit(account_name, amount)
            except ValueError:
                print("Please enter a valid amount.")

        elif choice == '3':
            account_name = input("Enter account name: ")
            try:
                amount = float(input("Enter withdrawal amount: "))
                banking.withdraw(account_name, amount)
            except ValueError:
                print("Please enter a valid amount.")

        elif choice == '4':
            account_name = input("Enter account name: ")
            banking.view_balance(account_name)

        elif choice == '5':
            print("Exiting Banking System. Goodbye!")
            break

        else:
            print("Invalid option. Please choose a number between 1 and 5.")

if __name__ == "__main__":
    main()
