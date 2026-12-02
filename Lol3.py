def check_balance(balance):
    print(f"your current balance :{balance}")
def deposite_money(initial_balance):
    amount = float(input("enter the amount that you want to deposite : "))
    New_balance = initial_balance + amount    
    return New_balance

def withdraw_money(initial_balance):
    amount_1 = float(input("enter the amount that you want to withdraw:"))
    New_balance_1= initial_balance-amount_1
    if amount_1>initial_balance:
        print("insufficient money")
        
        return initial_balance
    else:
        return New_balance_1

initial_balance = 4000
choose_option = 0
while choose_option != 4:
    print("\n===========================")
    print("    WELCOME TO MINIBANK       ")
    print("===========================")
    print(" 1.  Check Balance")
    print(" 2.  Deposit money (Paisa Jama karo)")
    print(" 3. Withdraw money (paisa Nikalo)")
    print(" 4.  Exit ")
    
    print("===========================")
    
    choose_option = int(input("enter the option from (1to4) : "))
    if choose_option ==1:
        check_balance(initial_balance)
    elif choose_option ==2:
                initial_balance = deposite_money(initial_balance)
                check_balance(initial_balance)
    elif choose_option == 3:
           initial_balance = withdraw_money(initial_balance)
           check_balance(initial_balance )
