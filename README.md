# Bank Account System

This is a small Python banking program I built as a capstone-style practice project. It runs in the terminal with a menu where I can create an account, log in, check my balance, deposit, withdraw, view my transaction history, or log out.

The account logic lives in `banking.py` — a `BankAccount` class plus functions for creating accounts, logging in, and handling each menu action. Accounts are kept in a dictionary in memory, so they reset when the program closes. Adding file storage so accounts persist is something I would like to do next.

## How to run it

You need Python:

```
python main.py
```

Fuad Tafese — github.com/fuad-tafese-dev
