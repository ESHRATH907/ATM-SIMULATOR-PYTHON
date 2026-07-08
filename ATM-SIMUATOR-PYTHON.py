# Simple ATM Simulation using Python
print("=" * 35)
print("      SIMPLE ATM SYSTEM")
print("=" * 35)
print("     WELCOME!")
pin = "989900@451AZrdf"
balance = 10000000

user_pin = input("Please Enter PIN :")
#PIN Authentication
if user_pin == pin:
    while True:
        print(f"{'-' * 25} Mini Statement {'-' * 25}")
        print(f"1.Check Balance \n2.Deposit \n3.Withdraw \n4.Credit \n5.Exit")
        menu_choice = input("Here are our recommended Services \nPlease Enter your choice : ")
        choice = menu_choice.lower()
        try:
            if choice == "1" or choice == "check balance": #Check Money
                print(f"Your Current Balance is :{balance}")
            elif choice == "2" or choice == "deposit":  #Deposit Money
                deposit_amount = int(input("Enter the amount you want to Deposit: "))
                if deposit_amount <= 0:
                    print("Invalid deposit amount")
                else:
                    balance += deposit_amount
                    print(f"Deposited Successfully \nThankyou!")
                    print(f"Current Balance: {balance}")
            elif choice == "3" or choice == "withdraw": #Withdraw Money
                withdraw_amount = int(input("Enter the Amount you want to Withdraw : "))
                if withdraw_amount <= 0:
                    print("Invalid withdrawal amount")
                elif withdraw_amount > balance:
                    print("Insufficient Balance")
                else:
                    balance -= withdraw_amount
                    print(f"Successfully Withdraw Completed \nRemaining Balance: {balance}")
            elif choice == "4" or choice == "credit": #Credit/Transfer Money
                credit_receiver_name = input("Enter the Receiver Name you wants to Credit the amount : ")
                # receiver_account_number = int(input("Enter the Receiver Account Number : "))
                credit_amount = int(input("Enter the Amount you wants to Credit : "))
                if credit_amount <= 0:
                    print("Invalid credit amount")
                elif credit_amount <= balance:
                    balance -= credit_amount
                    print(f"Successfully credited ₹{credit_amount} to {credit_receiver_name}")
                    print(f"Remaining balance : {balance}")
                else:
                    print("Insufficient Balance")
            elif choice == "5" or choice == "exit":
                print("Thank you for using our ATM.")
                break
            else:
                print("Invalid Choice")
        except ValueError:
            print("Please enter numbers where required.")
else:
    print("Incorrect PIN")
    