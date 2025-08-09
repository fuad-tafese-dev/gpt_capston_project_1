# banking.py

# Dictionary to store account information
accounts = {}

def create_account(account_name, initial_deposit):
    """Creates a new account with an initial deposit."""
    if account_name in accounts:
        print(f"Account with the name '{account_name}' already exists.")
    elif initial_deposit < 0:
        print("Initial deposit cannot be negative.")
    else:
        accounts[account_name] = initial_deposit
        print(f"Account '{account_name}' created successfully with a balance of ${initial_deposit:.2f}.")

def deposit(account_name, amount):
    """Deposits money into the account."""
    if account_name not in accounts:
        print(f"Account '{account_name}' does not exist.")
    elif amount <= 0:
        print("Deposit amount must be positive.")
    else:
        accounts[account_name] += amount
        print(f"Deposited ${amount:.2f} to '{account_name}'. New balance: ${accounts[account_name]:.2f}.")

def withdraw(account_name, amount):
    """Withdraws money from the account."""
    if account_name not in accounts:
        print(f"Account '{account_name}' does not exist.")
    elif amount <= 0:
        print("Withdrawal amount must be positive.")
    elif amount > accounts[account_name]:
        print(f"Insufficient balance. Current balance: ${accounts[account_name]:.2f}.")
    else:
        accounts[account_name] -= amount
        print(f"Withdrew ${amount:.2f} from '{account_name}'. New balance: ${accounts[account_name]:.2f}.")

def view_balance(account_name):
    """Displays the account balance."""
    if account_name not in accounts:
        print(f"Account '{account_name}' does not exist.")
    else:
        print(f"Account '{account_name}' balance: ${accounts[account_name]:.2f}.")
