# SIMPLE BANKING SYSTEM

balance = 5000

# Function to check balance
def check_balance():
    print("Your current balance is:", balance)


# Function to deposit money
def deposit_money():
    global balance

    amount = float(input("Enter deposit amount: "))

    if amount > 0:
        balance = balance + amount
        print("Amount deposited successfully!")
        print("Updated balance:", balance)
    else:
        print("Invalid amount! Please enter a positive amount.")


# Function to withdraw money
def withdraw_money():
    global balance

    amount = float(input("Enter withdrawal amount: "))

    if amount <= 0:
        print("Invalid amount! Please enter a positive amount.")

    elif amount <= balance:
        balance = balance - amount
        print("Withdrawal successful!")
        print("Remaining balance:", balance)

    else:
        print("Insufficient balance!")


# Main program
while True:

    print("\n===== SIMPLE BANKING SYSTEM =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        check_balance()

    elif choice == "2":
        deposit_money()

    elif choice == "3":
        withdraw_money()

    elif choice == "4":
        print("Thank you for using our banking system!")
        print("Have a nice day!")
        break

    else:
        print("Invalid choice! Please select 1, 2, 3, or 4.")