# Bank Account System

This is a small Python banking system I built as a capstone-style practice project. It runs in the terminal with a menu: create an account, log in, check balance, deposit, withdraw, transfer money to another account, and view transaction history.

Accounts are stored in a local `accounts.json` file, so they persist between runs. The code is split into modules — `banking.py` for the account logic, `storage.py` for loading and saving the JSON, and `utils.py` for input helpers. Each account also keeps a list of its transactions with timestamps.

One honest note: passwords are stored as plain text in the JSON file. This is a learning project, not a real banking system.

## How to run it

You need Python:

```
python main.py
```

Fuad Tafese — github.com/fuad-tafese-dev
